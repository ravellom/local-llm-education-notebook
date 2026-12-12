"""Corrige respuestas cortas con un LLM local (API OpenAI-compatible de llama-server o Ollama) o con una API comercial compatible con OpenAI.
Comercial: --endpoint URL completa de chat/completions y --clave-env NOMBRE de la variable de entorno con la clave (la clave nunca va en la orden).
Ante 429/503 (cuota o servicio) se detiene SIN guardar el ítem: basta relanzar la misma orden para seguir.
Dos condiciones por ítem: 'original' (referencia real) y 'contrafactual' (referencia de otra pregunta).
Uso: python 2_corregir.py datos/muestra.jsonl --modelo ETIQUETA [--api openai|ollama] [--url ...] [--max-tokens N] [--condiciones original,contrafactual]
Reanudable: omite pares (id, condición) ya guardados."""
import argparse, json, time, os, re, sys, urllib.request, urllib.error
SISTEMA = ("Eres un corrector de ciencias de primaria/secundaria. Decides si la respuesta del estudiante es correcta "
           "comparándola con la respuesta de referencia. Responde SOLO con un objeto JSON.")
PLANTILLA = """Pregunta: {pregunta}
Respuesta de referencia: {referencia}
Respuesta del estudiante: {respuesta}

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante es correcta y completa respecto a la referencia; "incorrect" en cualquier otro caso (parcial, contradictoria, irrelevante o fuera de tema).
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia."""
# v2: prueba de sensibilidad (sin «y completa»; acepta paráfrasis; exige la idea clave de la referencia)
PLANTILLA_V2 = """Pregunta: {pregunta}
Respuesta de referencia: {referencia}
Respuesta del estudiante: {respuesta}

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante expresa la idea clave de la respuesta de referencia, aunque use otras palabras o sea más breve; "incorrect" si la contradice, es irrelevante, es parcial porque le falta la idea clave o no se relaciona con la referencia.
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia."""
PLANTILLAS = {"v1": PLANTILLA, "v2": PLANTILLA_V2}
ESQUEMA = {"type": "object", "properties": {"veredicto": {"type": "string", "enum": ["correct", "incorrect"]},
           "justificacion": {"type": "string"}}, "required": ["veredicto", "justificacion"], "additionalProperties": False}
def FORMATO(a):
    if a.formato == "esquema": return {"type": "json_schema", "json_schema": {"name": "correccion", "strict": True, "schema": ESQUEMA}}
    return {"type": "json_object"}
MODELO_API = None
def llamar(a, msgs):
    cab = {"Content-Type": "application/json"}
    if a.api == "openai":
        body = {"model": a.modelo, "messages": msgs, "max_tokens": a.max_tokens, "response_format": FORMATO(a)}
        if a.temperatura is not None: body["temperature"] = a.temperatura
        if a.razonamiento: body["reasoning_effort"] = a.razonamiento
        url = a.endpoint or a.url.rstrip("/") + "/v1/chat/completions"
        if a.clave_env:
            clave = os.environ.get(a.clave_env)
            if not clave: sys.exit(f"Falta la variable de entorno {a.clave_env}")
            cab["Authorization"] = "Bearer " + clave
    else:
        body = {"model": a.modelo, "messages": msgs, "stream": False, "think": a.think,
                "format": ESQUEMA if a.formato == "esquema" else "json",
                "options": {"temperature": 0, "num_ctx": a.ctx, "num_predict": a.max_tokens}}
        url = a.url.rstrip("/") + "/api/chat"
    req = urllib.request.Request(url, json.dumps(body).encode(), cab)
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=a.timeout) as r: d = json.load(r)
    dt = time.time() - t0
    global MODELO_API
    MODELO_API = d.get("model")
    if a.api == "openai":
        m = d["choices"][0]["message"]; txt = m.get("content") or ""
        raz = m.get("reasoning_content") or ""; fin = d["choices"][0].get("finish_reason")
        u = d.get("usage", {}); tin, tout = u.get("prompt_tokens"), u.get("completion_tokens")
    else:
        m = d["message"]; txt = m.get("content") or ""; raz = m.get("thinking") or ""; fin = d.get("done_reason")
        tin, tout = d.get("prompt_eval_count"), d.get("eval_count")
    return txt, raz, fin, tin, tout, dt
def parsear(txt):
    try: j = json.loads(txt)
    except Exception:
        m = re.search(r"\{.*\}", txt, re.S)
        if not m: return None
        try: j = json.loads(m.group(0))
        except Exception: return None
    v = str(j.get("veredicto", "")).strip().lower()
    if v not in ("correct", "incorrect"): return None
    return {"veredicto": v, "justificacion": str(j.get("justificacion", ""))}
def main():
    p = argparse.ArgumentParser(); p.add_argument("datos"); p.add_argument("--modelo", required=True)
    p.add_argument("--api", default="openai"); p.add_argument("--url", default="http://127.0.0.1:8080")
    p.add_argument("--max-tokens", type=int, default=6000); p.add_argument("--ctx", type=int, default=8192)
    p.add_argument("--timeout", type=int, default=900); p.add_argument("--condiciones", default="original,contrafactual")
    p.add_argument("--formato", default="objeto", choices=["objeto","esquema"]); p.add_argument("--prompt", default="v1", choices=["v1","v2"]); p.add_argument("--etiqueta", default=None); p.add_argument("--think", action="store_true", help="Ollama: activa el razonamiento (por defecto desactivado)"); p.add_argument("--limite", type=int); p.add_argument("--endpoint"); p.add_argument("--clave-env"); p.add_argument("--temperatura", type=float, default=0.0); p.add_argument("--sin-temperatura", action="store_true"); p.add_argument("--razonamiento"); p.add_argument("--pausa", type=float, default=0.0); p.add_argument("--salida", default=None); a = p.parse_args()
    if a.sin_temperatura: a.temperatura = None
    etq = a.etiqueta or a.modelo
    salida = a.salida or f"resultados/{etq}.jsonl"; os.makedirs(os.path.dirname(salida) or ".", exist_ok=True)
    hechos = set()
    if os.path.exists(salida):
        for l in open(salida, encoding="utf-8"):
            r = json.loads(l); hechos.add((r["id"], r["condicion"]))
    items = [json.loads(l) for l in open(a.datos, encoding="utf-8")][: a.limite]
    with open(salida, "a", encoding="utf-8") as f:
        for n, x in enumerate(items, 1):
            for cond in a.condiciones.split(","):
                if (x["id"], cond) in hechos: continue
                ref = x["referencia"] if cond == "original" else x["referencia_contrafactual"]
                msgs = [{"role": "system", "content": SISTEMA},
                        {"role": "user", "content": PLANTILLAS[a.prompt].format(pregunta=x["pregunta"], referencia=ref, respuesta=x["respuesta"])}]
                try: txt, raz, fin, tin, tout, dt = llamar(a, msgs); err = None
                except urllib.error.HTTPError as e:
                    if e.code in (429, 500, 503):
                        print(f"Parada por HTTP {e.code} en {x['id']} ({cond}): {e.read()[:300]!r}. Relanza la misma orden para seguir.", flush=True); return
                    txt, raz, fin, tin, tout, dt, err = "", "", None, None, None, 0, f"HTTP {e.code}: {e.read()[:300]!r}"
                except Exception as e: txt, raz, fin, tin, tout, dt, err = "", "", None, None, None, 0, str(e)
                if a.pausa: time.sleep(a.pausa)
                pr = parsear(txt)
                rec = {"id": x["id"], "condicion": cond, "modelo": etq, "prompt": a.prompt, "etiqueta2": x["etiqueta2"], "etiqueta5": x["etiqueta5"],
                       "veredicto": pr["veredicto"] if pr else None, "justificacion": pr["justificacion"] if pr else None,
                       "bien_formado": pr is not None, "fin": fin, "tokens_entrada": tin, "tokens_salida": tout,
                       "chars_razonamiento": len(raz), "segundos": round(dt, 2), "error": err, "modelo_api": MODELO_API, "temperatura": a.temperatura, "razonamiento": a.razonamiento, "fecha": time.strftime("%Y-%m-%d %H:%M:%S"),
                       "crudo": None if pr else txt[:500]}
                f.write(json.dumps(rec, ensure_ascii=False) + "\n"); f.flush()
            if n % 10 == 0: print(f"{n}/{len(items)}", flush=True)
main()
