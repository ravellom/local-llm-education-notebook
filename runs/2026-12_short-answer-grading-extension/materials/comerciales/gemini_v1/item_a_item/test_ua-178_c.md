Instrucción de sistema:

> Eres un corrector de ciencias de primaria/secundaria. Decides si la respuesta del estudiante es correcta comparándola con la respuesta de referencia. Responde SOLO con un objeto JSON.

---

Pregunta: Look at the circuit in the picture. The gap between the D-cell and the switch needs to be connected. Can you use a piece of string to make the connection? Why or why not?
Respuesta de referencia: Different girls are throwing the balls. The girls use different launch techniques. Each girl uses a different type of ball.
Respuesta del estudiante: You can use string because it will hook and make it work.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante es correcta y completa respecto a la referencia; "incorrect" en cualquier otro caso (parcial, contradictoria, irrelevante o fuera de tema).
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.