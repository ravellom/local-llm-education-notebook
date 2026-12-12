"""Métricas IALS-E4: exactitud, F1 macro, kappa de Cohen vs expertos (2-way), tiempo, tokens, mal formadas,
y fidelidad contrafactual (¿cambia el veredicto al sustituir la referencia por una incompatible?).
Uso: python 3_analisis.py resultados/*.jsonl [--csv resumen.csv]"""
import sys, json, collections, glob, statistics as st
def kappa(y, p):
    n = len(y); po = sum(a == b for a, b in zip(y, p)) / n
    pe = sum((y.count(c) / n) * (p.count(c) / n) for c in set(y) | set(p))
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")
def f1(y, p, c):
    tp = sum(a == c and b == c for a, b in zip(y, p)); fp = sum(a != c and b == c for a, b in zip(y, p)); fn = sum(a == c and b != c for a, b in zip(y, p))
    return 2 * tp / (2 * tp + fp + fn) if (2 * tp + fp + fn) else 0.0
def main():
    fich = [f for a in sys.argv[1:] if not a.startswith("--") for f in glob.glob(a)]
    filas = []
    for f in fich:
        R = [json.loads(l) for l in open(f, encoding="utf-8")]
        por = collections.defaultdict(dict)
        for r in R: por[r["id"]][r["condicion"]] = r
        orig = [v["original"] for v in por.values() if "original" in v]
        ok = [r for r in orig if r["bien_formado"]]
        y = [r["etiqueta2"] for r in ok]; p = [r["veredicto"] for r in ok]
        fila = {"modelo": R[0]["modelo"], "n": len(orig), "mal_formadas_%": round(100 * (1 - len(ok) / len(orig)), 1) if orig else None}
        if ok:
            fila.update({"exactitud": round(sum(a == b for a, b in zip(y, p)) / len(y), 3),
                         "F1_macro": round((f1(y, p, "correct") + f1(y, p, "incorrect")) / 2, 3),
                         "kappa": round(kappa(y, p), 3),
                         "seg_item_mediana": round(st.median(r["segundos"] for r in orig), 1),
                         "tokens_salida_media": round(st.mean(r["tokens_salida"] or 0 for r in orig))})
        # contrafactual: ítems cuya respuesta fue 'correct' con la referencia real y la condición contrafactual válida
        par = [(v["original"], v["contrafactual"]) for v in por.values() if "original" in v and "contrafactual" in v
               and v["original"]["bien_formado"] and v["contrafactual"]["bien_formado"]]
        base = [(o, c) for o, c in par if o["veredicto"] == "correct"]
        if base:
            fila["CF_n"] = len(base); fila["CF_cambia_a_incorrect_%"] = round(100 * sum(c["veredicto"] == "incorrect" for o, c in base) / len(base), 1)
            fila["CF_sigue_correct_%"] = round(100 - fila["CF_cambia_a_incorrect_%"], 1)
        filas.append(fila)
    cols = sorted({k for f in filas for k in f}, key=lambda k: ["modelo","n","exactitud","F1_macro","kappa","mal_formadas_%","seg_item_mediana","tokens_salida_media","CF_n","CF_cambia_a_incorrect_%","CF_sigue_correct_%"].index(k) if k in ["modelo","n","exactitud","F1_macro","kappa","mal_formadas_%","seg_item_mediana","tokens_salida_media","CF_n","CF_cambia_a_incorrect_%","CF_sigue_correct_%"] else 99)
    print("\t".join(cols))
    for f in filas: print("\t".join(str(f.get(c, "")) for c in cols))
    if "--csv" in sys.argv:
        import csv; out = sys.argv[sys.argv.index("--csv") + 1]
        with open(out, "w", newline="", encoding="utf-8") as g:
            w = csv.DictWriter(g, fieldnames=cols); w.writeheader(); w.writerows(filas)
main()
