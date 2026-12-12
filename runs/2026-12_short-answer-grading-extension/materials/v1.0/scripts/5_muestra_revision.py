"""Genera la hoja de revisión manual de justificaciones (opción C) y su clave.
Uso: python 5_muestra_revision.py --datos datos/muestra_test_ua.jsonl --semilla 7 --por-config 10 --cf 5 \
        --salida-md C_revision_justificaciones.md --salida-clave C_clave_NO_ABRIR.csv  config1.jsonl config2.jsonl ...
Por configuración: N ítems de la condición original (mitad veredicto correct, mitad incorrect) y K de la contrafactual
(primero los que NO cambian de veredicto, hasta 3; el resto, entre los que sí cambian). Hoja ciega: sin modelo ni etiqueta de expertos."""
import argparse, json, random, csv
p = argparse.ArgumentParser(); p.add_argument("jsonl", nargs="+"); p.add_argument("--datos", required=True)
p.add_argument("--semilla", type=int, default=7); p.add_argument("--por-config", type=int, default=10); p.add_argument("--cf", type=int, default=5)
p.add_argument("--salida-md", required=True); p.add_argument("--salida-clave", required=True); a = p.parse_args()
M = {json.loads(l)["id"]: json.loads(l) for l in open(a.datos, encoding="utf-8")}
rnd = random.Random(a.semilla); pool = []
for f in a.jsonl:
    R = [json.loads(l) for l in open(f, encoding="utf-8")]; modelo = R[0]["modelo"]
    o = {r["id"]: r for r in R if r["condicion"] == "original" and r["bien_formado"]}
    c = {r["id"]: r for r in R if r["condicion"] == "contrafactual" and r["bien_formado"]}
    cor = [r for r in o.values() if r["veredicto"] == "correct"]; inc = [r for r in o.values() if r["veredicto"] == "incorrect"]
    h = a.por_config // 2; sel = rnd.sample(cor, min(h, len(cor))) + rnd.sample(inc, min(a.por_config - h, len(inc)))
    base = [i for i in o if o[i]["veredicto"] == "correct" and i in c]
    quedan = [c[i] for i in base if c[i]["veredicto"] == "correct"]; cambian = [c[i] for i in base if c[i]["veredicto"] == "incorrect"]
    q = rnd.sample(quedan, min(3, len(quedan), a.cf)); rest = a.cf - len(q)
    sel += q + rnd.sample(cambian, min(rest, len(cambian)))
    pool += sel
rnd.shuffle(pool)
with open(a.salida_md, "w", encoding="utf-8") as g, open(a.salida_clave, "w", encoding="utf-8", newline="") as k:
    w = csv.writer(k); w.writerow(["n_item", "id", "modelo", "condicion", "veredicto_modelo", "etiqueta_expertos_2way", "etiqueta_expertos_5way"])
    g.write("<!--HOJA_REVISION_INICIO-->\n")
    for n, r in enumerate(pool, 1):
        x = M[r["id"]]; ref = x["referencia"] if r["condicion"] == "original" else x["referencia_contrafactual"]
        w.writerow([n, r["id"], r["modelo"], r["condicion"], r["veredicto"], r["etiqueta2"], r["etiqueta5"]])
        g.write(f"\n---\n\n### Ítem {n:02d}\n\n**Pregunta:** {x['pregunta']}\n\n**Referencia mostrada al modelo:** {ref}\n\n"
                f"**Respuesta del estudiante:** {x['respuesta']}\n\n**Veredicto del modelo:** {r['veredicto']}\n\n**Justificación del modelo:** {r['justificacion']}\n\n"
                f"- Q1 Se apoya en la referencia mostrada: [ ] Sí  [ ] Parcialmente  [ ] No\n"
                f"- Q2 Lo que dice de la referencia es cierto: [ ] Sí  [ ] No  [ ] No dice nada de ella\n"
                f"- Q3 Es coherente con su propio veredicto: [ ] Sí  [ ] No\n"
                f"- Fallo principal (solo si Q1, Q2 o Q3 no son «Sí»): [ ] A. Ignora la referencia y razona con su conocimiento  [ ] B. Atribuye a la referencia algo que no dice  [ ] C. Se contradice con el veredicto  [ ] D. Otro: ________\n")
    g.write("\n<!--HOJA_REVISION_FIN-->\n")
print(len(pool), "ítems")
