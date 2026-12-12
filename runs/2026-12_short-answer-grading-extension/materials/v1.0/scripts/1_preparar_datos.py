"""Descarga SciEntsBank (HF: nkazi/SciEntsBank, CC BY 4.0), muestra estratificada y referencia contrafactual.
Uso: python 1_preparar_datos.py --split test_ua --n 200 --semilla 42 --salida datos/muestra_test_ua.jsonl
Sin red a HF: --parquet RUTA.parquet (o .jsonl) para usar un fichero local."""
import argparse, json, random, collections, sys
CAND = {"pregunta":["question","question_text"],
        "referencia":["reference_answer","ref_answer","reference"],"respuesta":["student_answer","answer","response"],
        "etiqueta":["label","labels","gold_label","label_5way"]}
CINCO = ["correct","partially_correct_incomplete","contradictory","irrelevant","non_domain"]
def col(cols, k):
    for c in CAND[k]:
        if c in cols: return c
    sys.exit(f"No encuentro la columna '{k}'. Columnas: {cols}. Ajusta CAND.")
def cargar(a):
    if a.parquet:
        import pandas as pd
        df = pd.read_parquet(a.parquet) if a.parquet.endswith(".parquet") else pd.read_json(a.parquet, lines=True)
        return df.to_dict("records"), None
    from datasets import load_dataset
    ds = load_dataset("nkazi/SciEntsBank", split=a.split)
    names = getattr(ds.features.get("label"), "names", None) if hasattr(ds,"features") else None
    return [dict(r) for r in ds], names
def main():
    p = argparse.ArgumentParser()
    p.add_argument("--split", default="test_ua"); p.add_argument("--n", type=int, default=200)
    p.add_argument("--semilla", type=int, default=42); p.add_argument("--parquet")
    p.add_argument("--salida", default="datos/muestra.jsonl"); a = p.parse_args()
    rows, names = cargar(a); cols = list(rows[0].keys()); print("Columnas:", cols, "| filas:", len(rows))
    c = {k: col(cols, k) for k in CAND}
    def lab5(v):
        if isinstance(v, int): return (names or CINCO)[v]
        return str(v)
    items = []
    for i, r in enumerate(rows):
        l5 = lab5(r[c["etiqueta"]]); items.append({"id": f"{a.split}-{i}", "pregunta": r[c["pregunta"]],
            "referencia": r[c["referencia"]], "respuesta": r[c["respuesta"]], "etiqueta5": l5,
            "etiqueta2": "correct" if l5 == "correct" else "incorrect"})
    print("Distribución 5-way (conjunto completo):", collections.Counter(x["etiqueta5"] for x in items))
    rnd = random.Random(a.semilla); por = collections.defaultdict(list)
    for x in items: por[x["etiqueta2"]].append(x)
    tot = len(items); muestra = []
    for k, lst in por.items():            # estratificada por etiqueta 2-way, proporcional
        muestra += rnd.sample(lst, round(a.n * len(lst) / tot))
    # referencia contrafactual: la referencia de OTRA pregunta, elegida entre las 10 MENOS parecidas
    # léxicamente (Jaccard) a la pregunta+referencia original, para que sea incompatible de verdad.
    import re
    PAL = lambda t: set(w for w in re.findall(r"[a-z]{4,}", t.lower()))
    refs = {x["pregunta"]: x["referencia"] for x in items}; preguntas = list(refs)
    toks = {q: PAL(q + " " + refs[q]) for q in preguntas}
    rcf = random.Random(a.semilla + 1)          # generador aparte: no altera la muestra
    for x in muestra:
        base = toks[x["pregunta"]]
        cand = sorted((len(base & toks[q]) / max(1, len(base | toks[q])), q) for q in preguntas if q != x["pregunta"])
        sim, otra = rcf.choice(cand[:10])
        x["referencia_contrafactual"] = refs[otra]; x["pregunta_origen_contrafactual"] = otra
        x["similitud_contrafactual"] = round(sim, 3)
    print("Similitud léxica del contrafactual: máx", max(x["similitud_contrafactual"] for x in muestra),
          "| nº preguntas distintas en el corpus:", len(preguntas))
    rnd.shuffle(muestra)
    import os; os.makedirs(os.path.dirname(a.salida) or ".", exist_ok=True)
    with open(a.salida, "w", encoding="utf-8") as f:
        for x in muestra: f.write(json.dumps(x, ensure_ascii=False) + "\n")
    print(f"Muestra: {len(muestra)} ->", a.salida, collections.Counter(x["etiqueta2"] for x in muestra))
main()
