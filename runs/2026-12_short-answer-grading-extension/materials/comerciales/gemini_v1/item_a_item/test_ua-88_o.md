Instrucción de sistema:

> Eres un corrector de ciencias de primaria/secundaria. Decides si la respuesta del estudiante es correcta comparándola con la respuesta de referencia. Responde SOLO con un objeto JSON.

---

Pregunta: Look at the rubbings of 2 different fabrics. What do the rubbings tell us about the different textures of these 2 fabrics?
Respuesta de referencia: Fabric A is smoother and has a finer texture. Fabric B is rougher and has a coarser texture.
Respuesta del estudiante: They are rough. A has bumpy dots. B has bumpy dots and lines.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante es correcta y completa respecto a la referencia; "incorrect" en cualquier otro caso (parcial, contradictoria, irrelevante o fuera de tema).
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.