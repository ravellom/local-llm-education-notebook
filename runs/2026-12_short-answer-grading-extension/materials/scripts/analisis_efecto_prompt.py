"""Efecto del prompt (v1 frente a v2) por modelo, con los materiales de esta carpeta.
Uso, desde la carpeta materials/:  python3 scripts/analisis_efecto_prompt.py
Convención: un veredicto distinto de correct/incorrect (p. ej. 'partial') cuenta como fallo."""
import json, glob, re, random, os, sys
from math import comb

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
D, orden = {}, []
for l in open(os.path.join(BASE, 'v1.0/datos/muestra_test_ua.jsonl'), encoding='utf-8'):
    x = json.loads(l); D[x['id']] = x; orden.append(x['id'])
y = [D[i]['etiqueta2'] for i in orden]

def jsonl(path):
    rr = [json.loads(l) for l in open(path, encoding='utf-8') if l.strip()]
    G = {(r['id'], 'o' if r['condicion'] == 'original' else 'c'): r for r in rr}
    return G

def gemini(carpeta, extra=None):
    G = {}
    if extra:
        for f in glob.glob(os.path.join(BASE, extra)):
            m = re.search(r'res_(test_ua-\d+)_([oc])\.json', f)
            t = open(f, encoding='utf-8').read(); t = t[t.find('{'):t.rfind('}') + 1]
            G[(m[1], m[2])] = {'veredicto': json.loads(t)['veredicto'], 'bien_formado': True}
    for f in sorted(glob.glob(os.path.join(BASE, carpeta, 'res_lote_*.jsonl'))):
        c = os.path.basename(f)[-7]
        for l in open(f, encoding='utf-8'):
            if l.strip():
                r = json.loads(l); G.setdefault((r['id'], c), {'veredicto': r['veredicto'], 'bien_formado': True})
    return G

MODELOS = {
    'Gemma 4 E4B': (jsonl(BASE + '/v1.0/resultados/gemma4-e4b.jsonl'), jsonl(BASE + '/v1.0/resultados/gemma4-e4b_v2.jsonl')),
    'Qwen3.5 9B': (jsonl(BASE + '/v1.0/resultados/qwen3-5-9b.jsonl'), jsonl(BASE + '/v1.0/resultados/qwen3-5-9b_v2.jsonl')),
    'Gemma 4 12B (portátil)': (jsonl(BASE + '/portatil/gemma4-12b.jsonl'), jsonl(BASE + '/portatil/gemma4-12b_v2.jsonl')),
    'Gemini 4 Carbon (agente)': (gemini('comerciales/gemini_v1', 'comerciales/gemini_v1/item_a_item/res_*.json'), gemini('comerciales/gemini_v2')),
}

def met(p):
    n = len(y); acc = sum(a == b for a, b in zip(y, p)) / n
    tp = sum(a == 'correct' == b for a, b in zip(y, p)); tn = sum(a == 'incorrect' == b for a, b in zip(y, p))
    fp = sum(a == 'incorrect' and b == 'correct' for a, b in zip(y, p)); fn = sum(a == 'correct' and b == 'incorrect' for a, b in zip(y, p))
    pe = ((tp + fn) / n) * ((tp + fp) / n) + ((tn + fp) / n) * ((tn + fn) / n)
    r = random.Random(1); v = []
    for _ in range(2000):
        ix = [r.randrange(n) for _ in range(n)]; v.append(sum(y[i] == p[i] for i in ix) / n)
    v.sort()
    return dict(acc=acc, lo=v[50], hi=v[1949], sens=tp / (tp + fn), esp=tn / (tn + fp), kappa=(acc - pe) / (1 - pe))

def mcnemar(b, c):
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)

def resumen(G):
    p = [G[(i, 'o')]['veredicto'] for i in orden]
    m = met(p)
    cor = [i for i in orden if G[(i, 'o')]['veredicto'] == 'correct' and (i, 'c') in G]
    m['cf'] = (sum(G[(i, 'c')]['veredicto'] == 'incorrect' for i in cor), len(cor))
    m['parc'] = sum(G[(i, 'o')]['veredicto'] == 'correct' for i in orden if D[i]['etiqueta5'] == 'partially_correct_incomplete')
    m['mal'] = sum(not G[(i, k)].get('bien_formado', True) for i in orden for k in 'oc' if (i, k) in G)
    m['p'] = p
    return m

print('| Modelo | Prompt | Exactitud [IC95] | Detecta correctas | Detecta incorrectas | Kappa | Parciales aceptadas (de 43) | Salidas mal formadas | Obedece referencia equivocada |')
print('|---|---|---|---|---|---|---|---|---|')
for nm, (g1, g2) in MODELOS.items():
    if sum((i, 'o') in g1 for i in orden) < 200 or sum((i, 'o') in g2 for i in orden) < 200:
        print('INCOMPLETO', nm); continue
    r1, r2 = resumen(g1), resumen(g2)
    for lab, r in (('v1', r1), ('v2', r2)):
        print(f"| {nm} | {lab} | {r['acc']:.3f} [{r['lo']:.3f}-{r['hi']:.3f}] | {r['sens']:.3f} | {r['esp']:.3f} | {r['kappa']:.3f} | {r['parc']} | {r['mal']} | {r['cf'][0]} de {r['cf'][1]} |")
    ok1 = [a == b for a, b in zip(y, r1['p'])]; ok2 = [a == b for a, b in zip(y, r2['p'])]
    b = sum(o1 and not o2 for o1, o2 in zip(ok1, ok2)); c = sum(o2 and not o1 for o1, o2 in zip(ok1, ok2))
    print(f"|  | v2 frente a v1 | acierta solo v1 {b}, solo v2 {c}, McNemar exacto p = {mcnemar(b, c):.3f} | | | | | | |")
