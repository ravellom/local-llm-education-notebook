"""Análisis de las rondas con modelos comerciales vía Antigravity frente a los locales (prompt v1/v2)."""
import json,glob,re,tarfile,random,sys,statistics as st
from math import comb
B='v1.2_modelos_comerciales/'
D={};orden=[]
for l in open(B+'datos/muestra_test_ua.jsonl',encoding='utf-8'):
    x=json.loads(l);D[x['id']]=x;orden.append(x['id'])
y=[D[i]['etiqueta2'] for i in orden]
def lotes(carpeta,extra=None):
    G={}
    if extra:
        for f in glob.glob(extra):
            m=re.search(r'res_(test_ua-\d+)_([oc])\.json',f);t=open(f,encoding='utf-8').read();t=t[t.find('{'):t.rfind('}')+1];G[(m[1],m[2])]=json.loads(t)['veredicto']
    for f in glob.glob(B+carpeta+'/res_lote_*.jsonl'):
        c=f[-7]
        for l in open(f,encoding='utf-8'):
            if l.strip(): r=json.loads(l);G.setdefault((r['id'],c),r['veredicto'])
    return G
def met(p):
    n=len(y);acc=sum(a==b for a,b in zip(y,p))/n
    tp=sum(a=='correct'==b for a,b in zip(y,p));tn=sum(a=='incorrect'==b for a,b in zip(y,p))
    fp=sum(a=='incorrect' and b=='correct' for a,b in zip(y,p));fn=sum(a=='correct' and b=='incorrect' for a,b in zip(y,p))
    pe=((tp+fn)/n)*((tp+fp)/n)+((tn+fp)/n)*((tn+fn)/n)
    r=random.Random(1);v=[]
    for _ in range(2000):
        ix=[r.randrange(n) for _ in range(n)];v.append(sum(y[i]==p[i] for i in ix)/n)
    v.sort()
    return dict(acc=acc,ic=(v[50],v[1949]),sens=tp/(tp+fn),espec=tn/(tn+fp),f1=(2*tp/(2*tp+fp+fn)+2*tn/(2*tn+fp+fn))/2,kappa=(acc-pe)/(1-pe),fp=fp,fn=fn)
def mc(b,c):
    n=b+c;return 1.0 if n==0 else min(1,2*sum(comb(n,i) for i in range(min(b,c)+1))/2**n)
R={'Gemini 4 Carbon v1':lotes('ronda_antigravity_v1',B+'exploratorio_antigravity/item_a_item/res_*.json'),
   'Gemini 4 Carbon v2':lotes('ronda_antigravity_v2'),
   'Claude Opus 5.5 v1':lotes('ronda_antigravity_opus_v1')}
L={}
for t in ['job-14871','job-14876','job-14879','job-15104']:
    with tarfile.open('resultados_cluster/'+t+'.tgz') as T:
        for m in T.getmembers():
            if m.name.endswith('.jsonl') and '/resultados/' in m.name:
                rr=[json.loads(l) for l in T.extractfile(m).read().decode().splitlines() if l.strip()]
                L[m.name.split('/')[-1][:-6]]={(r['id'],'o' if r['condicion']=='original' else 'c'):r['veredicto'] for r in rr}
for f in glob.glob(B+'resultados_pc/*.jsonl'):
    rr=[json.loads(l) for l in open(f,encoding='utf-8') if l.strip()]
    if not rr: continue
    L['PC '+f.split('/')[-1][:-6]]={(r['id'],'o' if r['condicion']=='original' else 'c'):r['veredicto'] for r in rr}
    print(f.split('/')[-1],'líneas',len(rr),'mal formadas',sum(not r['bien_formado'] for r in rr),'errores',sum(bool(r['error']) for r in rr),'seg mediana',st.median(r['segundos'] for r in rr),'tokens salida mediana',st.median(r['tokens_salida'] or 0 for r in rr))
todo={**R,**L}
for nm,G in todo.items():
    no=sum((i,'o') in G for i in orden);nc=sum((i,'c') in G for i in orden)
    if no<200: print(nm,'incompleto',no);continue
    p=[G[(i,'o')] for i in orden];m=met(p)
    cor=[i for i in orden if G[(i,'o')]=='correct' and (i,'c') in G]
    fl=sum(G[(i,'c')]=='incorrect' for i in cor)
    par=sum(G[(i,'o')]=='correct' for i in orden if D[i]['etiqueta5']=='partially_correct_incomplete')
    print(f"{nm:38s} acc={m['acc']:.3f} [{m['ic'][0]:.3f}-{m['ic'][1]:.3f}] sens={m['sens']:.3f} esp={m['espec']:.3f} F1={m['f1']:.3f} k={m['kappa']:.3f} FP={m['fp']} FN={m['fn']} parciales={par}/43 CF={fl}/{len(cor)} (cf disp {nc})")
base0=[todo['inkling-2-mini-ud-iq3_xxs-razona'][(i,'o')] for i in orden]
base=base0
for nm in list(R)+[k for k in L if k.startswith('PC ')]:
    G=todo[nm]
    if sum((i,'o') in G for i in orden)<200: continue
    p=[G[(i,'o')] for i in orden]
    b=sum(p[j]==y[j] and base[j]!=y[j] for j in range(200));c=sum(p[j]!=y[j] and base[j]==y[j] for j in range(200))
    print(f'McNemar {nm} vs Inkling IQ3: b={b} c={c} p={mc(b,c):.3f}; acuerdo {sum(p[j]==base[j] for j in range(200))}/200')
