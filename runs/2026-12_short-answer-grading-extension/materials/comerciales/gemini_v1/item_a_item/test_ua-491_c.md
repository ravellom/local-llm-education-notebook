Instrucción de sistema:

> Eres un corrector de ciencias de primaria/secundaria. Decides si la respuesta del estudiante es correcta comparándola con la respuesta de referencia. Responde SOLO con un objeto JSON.

---

Pregunta: One function of the bess beetle's elytra (the hard, black wing set) is protection. What is another function of the elytra?
Respuesta de referencia: Measure out equal masses of walnuts and peanuts. Smash the samples uniformly in the same size area on brown paper. Wait the same time for each sample.
Respuesta del estudiante: The beetle can rub its elytra making noises in order to communicate.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante es correcta y completa respecto a la referencia; "incorrect" en cualquier otro caso (parcial, contradictoria, irrelevante o fuera de tema).
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.