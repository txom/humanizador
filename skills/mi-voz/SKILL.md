---
name: mi-voz
description: "Úsala cuando alguien quiera que la IA escriba como él, pida guardar su voz, su tono o su estilo, el de su marca o el de un cliente, o diga «que suene a mí» o «aprende cómo escribo»."
license: MIT
metadata:
  version: "2.0.0"
---

# Mi voz

Lee cómo escribe una persona y lo guarda en un archivo corto. Las otras cuatro skills (`humanizador`, `correos`, `historias`, `paginas-de-venta`) lo leen antes de escribir. Solo hay que hacerlo una vez.

## Paso 1. Mira qué tienes

- **Hay textos suyos.** Ve al paso 2. Con tres ya se ve algo y con diez se ve bien. Los mejores son los que escribió deprisa y sin IA, como correos a clientes, mensajes largos o notas.
- **No hay textos.** Haz la entrevista del paso 3.
- **Ya hay un archivo de voz.** Léelo y cambia solo lo que te pidan.

Pregunta si alguno lo escribió con IA o lo corrigió otra persona. Ese no cuenta. Si todos los textos son del mismo tipo, por ejemplo correos formales, dilo en el archivo. Esa persona escribirá de otra forma en LinkedIn.

## Paso 2. Lee los textos

Apunta lo que se repite en varios. Lo que sale una sola vez puede ser casualidad.

| Mira | Apunta |
|---|---|
| Frases | Cuánto miden, si mezcla largas y cortas, si empieza por "y" o por "pero" |
| Saludo y despedida | Las palabras exactas |
| Trato | Tú, usted, vos o ustedes. Con quién usa cada uno |
| Palabras suyas | Las que repite, con dos o tres ejemplos literales |
| Palabras que evita | Solo si lo dice la persona. Que no salga una palabra no demuestra que la evite |
| Signos | Emojis, exclamaciones, paréntesis, puntos suspensivos, minúsculas al empezar |
| Humor | Cuánto gasta. Si se ríe de sí mismo o de lo que pasa |
| Cómo llega al asunto | De frente o con un rodeo antes |
| Cómo dice algo incómodo | Pide perdón, lo suelta o lo suaviza |

Escribe cada rasgo de forma que se pueda copiar. "Cercano y profesional" vale para medio país. "Saluda con «Buenas» y el nombre, y pide las cosas con una pregunta" vale para esta persona.

Las erratas no son voz. No las guardes.

## Paso 3. Si no hay textos, pregunta

Dos preguntas cada vez y que se contesten sin pensar mucho. Cinco o seis bastan.

- ¿Cómo saludas a un cliente que ya conoces? ¿Y cómo te despides?
- ¿Tuteas a todo el mundo?
- ¿Usas emojis? ¿Cuáles?
- ¿Qué palabra te da grima cuando la lees en un texto?
- ¿Qué personas te gusta mucho cómo comunican?
- Un cliente te pregunta cuándo le mandas lo suyo y vas tarde. ¿Qué le escribes?

La última es la que más enseña, porque la respuesta ya es un texto suyo.

Si nombra a alguien que le gusta, quédate con uno o dos rasgos de esa persona, como las frases cortas o el humor seco. No copies sus coletillas. Si no conoces a esa persona, pregunta qué le gusta de ella.

## Paso 4. Escribe el archivo

Que quepa en una pantalla. Deja fuera los apartados de los que no sabes nada.

```markdown
# Voz de [nombre o marca]

Sale de: [tres correos a clientes y dos posts / entrevista]

- Frases:
- Saluda:
- Se despide:
- Trato:
- Palabras suyas:
- No usa nunca:
- Signos y emojis:
- Humor:
- Llega al asunto:
- Dice lo incómodo:

## Cambia según dónde

- Correo:
- Redes:

## Así suena

[Dos o tres frases suyas, copiadas tal cual y sin datos de nadie]
```

**Guarda la forma y deja fuera el contenido.** Nada de anécdotas, clientes, cifras ni opiniones. Si están en el archivo, acaban saliendo en todos los textos. Lo que haya que contar se pide cada vez.

Quita nombres, teléfonos, correos y cualquier dato privado, también de las frases de muestra.

## Paso 5. Guárdalo donde lo encuentren

| Para quién es | Dónde |
|---|---|
| La persona, para todo lo que escriba | `~/.agents/mi-voz.md` |
| Una marca o un cliente, solo en este proyecto | `.agents/mi-voz.md` en la carpeta del proyecto |

Si están los dos, manda el del proyecto. Si ya hay uno, enseña qué va a cambiar antes de sobrescribirlo. Si la carpeta del proyecto se publica, avisa de que el archivo se publicará con ella.

**En ChatGPT, Gemini, Copilot o cualquier chat sin archivos,** entrégalo como un bloque de texto de menos de 1.500 caracteres para copiar. La persona puede guardarlo en las instrucciones personalizadas, en un proyecto o en una nota y pegarlo cuando haga falta.

## Paso 6. Pruébalo

Escribe un mensaje de tres líneas con esa voz sobre algo sin importancia. Pregunta una sola cosa. "¿Lo mandarías tal cual o qué cambiarías?" Lo que cambie va al archivo.

## Cuidado con esto

- **Exagerar.** Si dice "venga" una vez cada cinco correos, no sale en todas las frases.
- **Copiar los defectos.** Una frase que no se entiende se arregla aunque sea suya. Primero que se entienda y después la voz.
- **La voz de otro.** Sirve para escribir a un cliente que te lo ha encargado. No la uses para hacerte pasar por alguien que no lo sabe.
