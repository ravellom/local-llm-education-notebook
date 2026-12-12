"""IALS-E4: análisis detallado. Matriz de confusión, sensibilidad/especificidad, IC95% por bootstrap (exactitud, kappa),
McNemar exacto entre modelos (pareado, condición original), desglose por etiqueta 5-way, salidas mal formadas y
casos contrafactuales que no cambian. Uso: python 4_analisis_detallado.py resultados/*.jsonl [--ver-cf] [--datos datos/muestra_test_ua.jsonl]  (solo stdlib)"""
import sys, json, glob, random, collections, math
def kappa(y, p):
    n = len(y); po = sum(a == b for a, b in zip(y, p)) / n
    pe = sum((y.count(c) / n) * (p.count(c) / n) for c in set(y) | set(p))
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")
def boot(y, p, f, B=2000, seed=1):
    r = random.Random(seed); n = len(y); v = []
    for _ in range(B):
        i = [r.randrange(n) for _ in range(n)]; v.append(f([y[k] for k in i], [p[k] for k in i]))
    v.sort(); return v[int(.025 * B)], v[int(.975 * B)]
def mcnemar(a, b):                       # a,b: listas de aciertos (bool) pareadas
    n01 = sum((not x) and y for x, y in zip(a, b)); n10 = sum(x and (not y) for x, y in zip(a, b)); n = n01 + n10
    if n == 0: return n10, n01, 1.0
    k = min(n01, n10); p = 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return n10, n01, min(1.0, p)
def main():
    args = sys.argv[1:]; M = {}
    if "--datos" in args:
        k = args.index("--datos"); M = {json.loads(l)["id"]: json.loads(l) for l in open(args[k + 1], encoding="utf-8")}; del args[k:k + 2]
    fich = [f for a in args if not a.startswith("--") for f in sorted(glob.glob(a))]
    D = {}
    for f in fich:
        R = [json.loads(l) for l in open(f, encoding="utf-8")]; D[R[0]["modelo"]] = R
    ok = {}
    for m, R in D.items():
        orig = {r["id"]: r for r in R if r["condicion"] == "original"}
        mal = [(r["id"], r["condicion"], r["fin"]) for r in R if not r["bien_formado"]]
        print(f"\n=== {m} | ítems originales: {len(orig)} | mal formadas (ambas condiciones): {len(mal)} {mal if mal else ''}")
        v = [r for r in orig.values() if r["bien_formado"]]
        y = [r["etiqueta2"] for r in v]; p = [r["veredicto"] for r in v]
        tp = sum(a == "correct" and b == "correct" for a, b in zip(y, p)); fn = sum(a == "correct" and b == "incorrect" for a, b in zip(y, p))
        fp = sum(a == "incorrect" and b == "correct" for a, b in zip(y, p)); tn = sum(a == "incorrect" and b == "incorrect" for a, b in zip(y, p))
        acc = lambda y, p: sum(a == b for a, b in zip(y, p)) / len(y)
        lo, hi = boot(y, p, acc); klo, khi = boot(y, p, kappa)
        print(f"exactitud {acc(y,p):.3f} [IC95 {lo:.3f}-{hi:.3f}] | kappa {kappa(y,p):.3f} [IC95 {klo:.3f}-{khi:.3f}]")
        print(f"matriz (filas=expertos): correct->correct {tp}, correct->incorrect {fn} | incorrect->correct {fp}, incorrect->incorrect {tn}")
        print(f"sensibilidad(correct) {tp/max(1,tp+fn):.3f} | especificidad(incorrect) {tn/max(1,tn+fp):.3f} | veredictos 'correct' dados: {tp+fp} (expertos: {tp+fn})")
        por5 = collections.defaultdict(lambda: [0, 0])
        for r in v: por5[r["etiqueta5"]][0] += 1; por5[r["etiqueta5"]][1] += (r["veredicto"] == r["etiqueta2"])
        print("acierto por etiqueta 5-way:", {k: f"{b}/{a}" for k, (a, b) in sorted(por5.items())})
        ok[m] = {r["id"]: (r["veredicto"] == r["etiqueta2"]) for r in v}
        cf = {r["id"]: r for r in R if r["condicion"] == "contrafactual"}
        base = [i for i, r in orig.items() if r["bien_formado"] and r["veredicto"] == "correct" and i in cf and cf[i]["bien_formado"]]
        quedan = [i for i in base if cf[i]["veredicto"] == "correct"]
        print(f"contrafactual: {len(base)} ítems 'correct' en original; siguen 'correct': {len(quedan)} -> {quedan}")
        if "--ver-cf" in sys.argv:
            for i in quedan: print("  ", i, "| etiqueta5:", orig[i]["etiqueta5"], "| resp:", M.get(i, {}).get("respuesta", "?"), "| ref. CF:", M.get(i, {}).get("referencia_contrafactual", "?")[:120], "| just. CF:", cf[i]["justificacion"][:260])
    ms = list(ok)
    if len(ms) > 1:
        print("\n=== McNemar exacto (pareado, original): A acierta y B falla / B acierta y A falla / p")
        for i in range(len(ms)):
            for j in range(i + 1, len(ms)):
                ids = sorted(set(ok[ms[i]]) & set(ok[ms[j]]))
                n10, n01, pv = mcnemar([ok[ms[i]][k] for k in ids], [ok[ms[j]][k] for k in ids])
                print(f"{ms[i]} vs {ms[j]}: {n10} / {n01} / p={pv:.3f}")
main()
