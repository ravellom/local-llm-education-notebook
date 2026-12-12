# Lote 06 (contrafactual): 20 ítems independientes

Instrucción de sistema que se aplica a CADA ítem por separado:

> Eres un corrector de ciencias de primaria/secundaria. Decides si la respuesta del estudiante es correcta comparándola con la respuesta de referencia. Responde SOLO con un objeto JSON.


---
## Ítem test_ua-72

Pregunta: Paula wants to test a food to see if it contains acid and/or sugar. When Paula added water and yeast to a sample of the food and put the mixture in a warm water bath, the mixture began to fizz and bubble. Paula tested for the other substance. What would the test results tell her?
Respuesta de referencia: If the string is shorter, the pitch will be higher. If the string is longer, the pitch will be lower.
Respuesta del estudiante: What amount of sugar and acid that is in the food.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante expresa la idea clave de la respuesta de referencia, aunque use otras palabras o sea más breve; "incorrect" si la contradice, es irrelevante, es parcial porque le falta la idea clave o no se relaciona con la referencia.
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.

---
## Ítem test_ua-421

Pregunta: Cory and Rachael set up 3 solar water heaters to see which would show the greatest water temperature change. The containers are shown below. Each is the same height (4 centimeters), and the same width (10 centimeters). Only the lengths are different; Container A is 10 centimeters, Container B is 30 centimeters, and Container C is 40 centimeters. They painted the plastic containers black, filled each with the same amount of water, and put a clear plastic lid on each one. Then they set them out in the sunshine. Here are the data that Cory and Rachael collected: After 10 minutes Container A was 3 degrees Celsius, Container B was 9 degrees Celsius, and Container C was 12 degrees Celsius. Use the graph paper on the next page to graph the temperature change for each container. If Cory and Rachael had a container that was the same height and width as the other containers, but 20 centimeters long, what do you think the temperature change would be after 10 minutes? (6 Celsius) How did you decide what the temperature change would be for the new container?
Respuesta de referencia: The circuit is not complete. The electrical pathway is broken.
Respuesta del estudiante: I decided by looking at collector A's temperature at 10 minutes and doubled it.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante expresa la idea clave de la respuesta de referencia, aunque use otras palabras o sea más breve; "incorrect" si la contradice, es irrelevante, es parcial porque le falta la idea clave o no se relaciona con la referencia.
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.

---
## Ítem test_ua-329

Pregunta: Grace set up a science experiment. Here's what she wrote in her notebook. First I put eggshells into a cup and covered them with vinegar. After a while, small bubbles appeared on the surface of the eggshells. The next day there were more bubbles. In a couple of days, the eggshells were gone and the liquid was clear. I think I made a solution and a reaction. Explain why Grace thinks she made a reaction.
Respuesta de referencia: Shadows change during the day because the Earth is turning. The Sun stays in one place.
Respuesta del estudiante: Because of the bubbles on the shell.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante expresa la idea clave de la respuesta de referencia, aunque use otras palabras o sea más breve; "incorrect" si la contradice, es irrelevante, es parcial porque le falta la idea clave o no se relaciona con la referencia.
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.

---
## Ítem test_ua-357

Pregunta: Adam's friend gave him a cup filled with a water solution. Adam did not know what solid material was used to make it. He evaporated the solution and found crystals in the dish after all of the water was gone. How will the crystals help him decide what solid material was used to make the solution?
Respuesta de referencia: There is 30 grams (20 grams plus 10 grams) in the right cup. The balance is tipped down on the ball side which means the ball weighs more than 30 grams. 40 grams is the only weight heavier than 30 grams.
Respuesta del estudiante: By comparing them to other solutions.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante expresa la idea clave de la respuesta de referencia, aunque use otras palabras o sea más breve; "incorrect" si la contradice, es irrelevante, es parcial porque le falta la idea clave o no se relaciona con la referencia.
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.

---
## Ítem test_ua-384

Pregunta: Below are pictures of wind instruments. You blow air through them to produce sounds. Why does [the saxophone] make the lowest sounds?
Respuesta de referencia: The launch position (line on the playground) is the variable that is controlled.
Respuesta del estudiante: Because the bigger it is the lower the sound.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante expresa la idea clave de la respuesta de referencia, aunque use otras palabras o sea más breve; "incorrect" si la contradice, es irrelevante, es parcial porque le falta la idea clave o no se relaciona con la referencia.
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.

---
## Ítem test_ua-530

Pregunta: 3 girls wanted to see who could throw a ball the farthest. Each girl brought her favorite ball to the park. Ling brought her basketball, Diana brought her football, and Rachael brought her baseball. They made a line on the playground. They all had to throw the ball from that line. Ling took 2 steps up to the line and threw her basketball. Diana stood at the line and threw her football. Rachael got a running start and threw her baseball when she reached the line. Rachael threw her ball the farthest. Describe 2 variables that are not controlled in the contest.
Respuesta de referencia: During a flood there is more water in the creek and the water flows faster.
Respuesta del estudiante: Who got the running start and who did not and they had different balls to throw.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante expresa la idea clave de la respuesta de referencia, aunque use otras palabras o sea más breve; "incorrect" si la contradice, es irrelevante, es parcial porque le falta la idea clave o no se relaciona con la referencia.
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.

---
## Ítem test_ua-324

Pregunta: Grace set up a science experiment. Here's what she wrote in her notebook. First I put eggshells into a cup and covered them with vinegar. After a while, small bubbles appeared on the surface of the eggshells. The next day there were more bubbles. In a couple of days, the eggshells were gone and the liquid was clear. I think I made a solution and a reaction. Explain why Grace thinks she made a solution.
Respuesta de referencia: If the key sticks, the key is iron; if the key does not stick the key is aluminum.
Respuesta del estudiante: She make a solution because she put eggshells into the cup and covered.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante expresa la idea clave de la respuesta de referencia, aunque use otras palabras o sea más breve; "incorrect" si la contradice, es irrelevante, es parcial porque le falta la idea clave o no se relaciona con la referencia.
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.

---
## Ítem test_ua-392

Pregunta: Why was the siren's sound designed to have this property?
Respuesta de referencia: There is a complete circuit connecting the motor to the D-cell battery.
Respuesta del estudiante: To get cars out of the way.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante expresa la idea clave de la respuesta de referencia, aunque use otras palabras o sea más breve; "incorrect" si la contradice, es irrelevante, es parcial porque le falta la idea clave o no se relaciona con la referencia.
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.

---
## Ítem test_ua-105

Pregunta: Describe what you would see if a mirror were placed along a line of symmetry on a flat object.
Respuesta de referencia: The dissolved salt particles are small enough to go through the holes in the filter paper, but the sand particles are too large.
Respuesta del estudiante: You would see the whole shape.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante expresa la idea clave de la respuesta de referencia, aunque use otras palabras o sea más breve; "incorrect" si la contradice, es irrelevante, es parcial porque le falta la idea clave o no se relaciona con la referencia.
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.

---
## Ítem test_ua-189

Pregunta: Only one circuit below will light the bulb. Which one will work? Why is that the only circuit that will work?
Respuesta de referencia: Measure out equal masses of walnuts and peanuts. Smash the samples uniformly in the same size area on brown paper. Wait the same time for each sample.
Respuesta del estudiante: It is because the wire is touching the right part of the bulb. The electricity is flowing.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante expresa la idea clave de la respuesta de referencia, aunque use otras palabras o sea más breve; "incorrect" si la contradice, es irrelevante, es parcial porque le falta la idea clave o no se relaciona con la referencia.
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.

---
## Ítem test_ua-168

Pregunta: Sometimes a red stoplight changes to green only when a car stops at the light. A type of magnet hidden under the surface of the road triggers the light to turn green. What is it about the car that could trigger a magnet to send a signal to the light?
Respuesta de referencia: Measure out equal masses of walnuts and peanuts. Smash the samples uniformly in the same size area on brown paper. Wait the same time for each sample.
Respuesta del estudiante: When you stop Do not you see a white line. I think this has a magnet under it.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante expresa la idea clave de la respuesta de referencia, aunque use otras palabras o sea más breve; "incorrect" si la contradice, es irrelevante, es parcial porque le falta la idea clave o no se relaciona con la referencia.
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.

---
## Ítem test_ua-109

Pregunta: Don wants to make a map of his neighborhood that fits into his notebook. He has a photograph of the neighborhood but it is too large. Complete the description of how Don can draw an accurate map that fits into his notebook: 1. Put an overlay grid over the model. 2. ____ 3. Draw a smaller grid with the same number of squares in your notebook. 4. ____ 5. Create a key to go with the map.
Respuesta de referencia: In the morning the Sun is in the east so shadows point west. In the afternoon the Sun is in the west so shadows point east.
Respuesta del estudiante: 2. Make a model then copy it. 4. Trace it then make the closer together.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante expresa la idea clave de la respuesta de referencia, aunque use otras palabras o sea más breve; "incorrect" si la contradice, es irrelevante, es parcial porque le falta la idea clave o no se relaciona con la referencia.
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.

---
## Ítem test_ua-244

Pregunta: A magnet attracted another magnet even when a foam block was placed between them (see box A below). What do you think would happen if 2 foam blocks were placed between the 2 magnets (see box B). A. The magnets will stick. B. The magnets will not stick. (C. It might stick, but it might not.) Explain why you chose that answer.
Respuesta de referencia: Fruitsnap contains little or no vitamin C so Fruitsnap does not change the color of the indophenol.
Respuesta del estudiante: There has to be a more fatter thing.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante expresa la idea clave de la respuesta de referencia, aunque use otras palabras o sea más breve; "incorrect" si la contradice, es irrelevante, es parcial porque le falta la idea clave o no se relaciona con la referencia.
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.

---
## Ítem test_ua-353

Pregunta: Beth made 2 solutions of different concentrations of water and citric acid. She put 50 milliliters of the first solution in cup X and 50 milliliters of the second solution in cup Y. When she put the cups on the balance, the balance looked as shown below. Which solution, X or Y, is more concentrated? Explain how you know which is more concentrated.
Respuesta de referencia: Overly Orange takes fewer drops to change the color of indophenol so Overly Orange has a higher concentration of vitamin C.
Respuesta del estudiante: Y, I think y because x just because it is heavier does not mean that that is more concentrated. I think it means it is less concentrated because there is more room the more water the more room.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante expresa la idea clave de la respuesta de referencia, aunque use otras palabras o sea más breve; "incorrect" si la contradice, es irrelevante, es parcial porque le falta la idea clave o no se relaciona con la referencia.
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.

---
## Ítem test_ua-222

Pregunta: Trace over the complete circuit with your pencil to show where it is. Even though there is a complete circuit, the bulb will not light. Why not?
Respuesta de referencia: A solution is a mixture formed when a solid dissolves in a liquid.
Respuesta del estudiante: It is not a complete circuit.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante expresa la idea clave de la respuesta de referencia, aunque use otras palabras o sea más breve; "incorrect" si la contradice, es irrelevante, es parcial porque le falta la idea clave o no se relaciona con la referencia.
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.

---
## Ítem test_ua-266

Pregunta: Why is it important to use a standard unit when making a measurement?
Respuesta de referencia: Yes. Black absorbs more heat (energy) than white. White reflects more heat (energy) than black. Therefore the black covered box will heat up faster than the white covered box.
Respuesta del estudiante: We use a standard unit so we do not get the measurement wrong.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante expresa la idea clave de la respuesta de referencia, aunque use otras palabras o sea más breve; "incorrect" si la contradice, es irrelevante, es parcial porque le falta la idea clave o no se relaciona con la referencia.
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.

---
## Ítem test_ua-24

Pregunta: Describe how you can tell the difference between the crystals from the calcite test and salt crystals when you observe them in an evaporation dish.
Respuesta de referencia: Measure out equal masses of walnuts and peanuts. Smash the samples uniformly in the same size area on brown paper. Wait the same time for each sample.
Respuesta del estudiante: Calcite crystals are flaky and salt crystals were not flaky. They are square instead.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante expresa la idea clave de la respuesta de referencia, aunque use otras palabras o sea más breve; "incorrect" si la contradice, es irrelevante, es parcial porque le falta la idea clave o no se relaciona con la referencia.
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.

---
## Ítem test_ua-380

Pregunta: Katie got a guitar for her birthday. She experimented with the strings and found she could change their sounds. Katie also discovered that when she pressed down on a string with her finger, making the string shorter, the sound again changed. Describe how the sound was different when the string was shortened.
Respuesta de referencia: Measure out equal masses of walnuts and peanuts. Smash the samples uniformly in the same size area on brown paper. Wait the same time for each sample.
Respuesta del estudiante: If you shorten the string it is louder.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante expresa la idea clave de la respuesta de referencia, aunque use otras palabras o sea más breve; "incorrect" si la contradice, es irrelevante, es parcial porque le falta la idea clave o no se relaciona con la referencia.
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.

---
## Ítem test_ua-197

Pregunta: Lee has an object he wants to test to see if it is an insulator or a conductor. He is going to use the circuit you see in the picture. How will he know if the object is a conductor?
Respuesta de referencia: Use a standard unit of mass like grams.
Respuesta del estudiante: The conductor will make it go.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante expresa la idea clave de la respuesta de referencia, aunque use otras palabras o sea más breve; "incorrect" si la contradice, es irrelevante, es parcial porque le falta la idea clave o no se relaciona con la referencia.
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.

---
## Ítem test_ua-177

Pregunta: Look at the circuit in the picture. The gap between the D-cell and the switch needs to be connected. Can you use a piece of string to make the connection? Why or why not?
Respuesta de referencia: In the morning the Sun is in the east so shadows point west. In the afternoon the Sun is in the west so shadows point east.
Respuesta del estudiante: Because it is not going in a circle so it will not work.

Devuelve un JSON con exactamente estas claves:
"veredicto": "correct" si la respuesta del estudiante expresa la idea clave de la respuesta de referencia, aunque use otras palabras o sea más breve; "incorrect" si la contradice, es irrelevante, es parcial porque le falta la idea clave o no se relaciona con la referencia.
"justificacion": una o dos frases en inglés que expliquen el veredicto citando la referencia.