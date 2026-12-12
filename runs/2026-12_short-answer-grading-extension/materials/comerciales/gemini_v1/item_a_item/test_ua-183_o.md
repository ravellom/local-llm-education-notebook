Instrucción de sistema:

> Eres un corrector de ciencias de primaria/secundaria. Decides si la respuesta del estudiante es correcta comparándola con la respuesta de referencia. Responde SOLO con un objeto JSON.

---

Pregunta: Look at the circuit in the picture. The gap between the D-cell and the switch needs to be connected. Can you use a piece of aluminum foil to make the connection? Why or why not?
Respuesta de referencia: Yes, aluminum foil is a metal and all metals conduct. The aluminum foil would complete the circuit.
Respuesta del estudiante: No, because it cannot attract electricity or get power.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante es correcta y completa respecto a la referencia; "incorrect" en cualquier otro caso (parcial, contradictoria, irrelevante o fuera de tema).
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.