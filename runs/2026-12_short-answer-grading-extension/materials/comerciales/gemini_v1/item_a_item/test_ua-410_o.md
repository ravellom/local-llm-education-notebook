Instrucción de sistema:

> Eres un corrector de ciencias de primaria/secundaria. Decides si la respuesta del estudiante es correcta comparándola con la respuesta de referencia. Responde SOLO con un objeto JSON.

---

Pregunta: The drawing above shows a plaza in the afternoon. Label the west side of the drawing with a W. Label the north side of the drawing with an N. How did you know which direction was west?
Respuesta de referencia: In the afternoon, shadows point east because the Sun is in the west. So the west side is opposite of the shadows.
Respuesta del estudiante: Because I remember a compass rose and west is on the left side.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante es correcta y completa respecto a la referencia; "incorrect" en cualquier otro caso (parcial, contradictoria, irrelevante o fuera de tema).
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.