# Humanizador de IA

**Humaniza textos de ChatGPT, Claude, Gemini y Copilot en español. Gratis y sin registro.**

Le das un texto que suena a robot y te lo devuelve como lo diría una persona, con los mismos datos. Sirve para correos, posts, webs, artículos e informes. Si el texto está soso, también te ayuda a que apetezca leerlo.

**¿Usas ChatGPT?** Copia [este archivo](SKILL.md), pégalo en un chat nuevo y pon tu texto debajo. [Aquí están los pasos](#humanizar-un-texto-con-chatgpt).

**¿Usas la terminal?** Se instala con una línea.

```bash
npx skills add txom/humanizador-de-ia
```

Lo hace [Tractomula](https://tractomula.com/), donde enseñamos a escribir con IA sin sonar a IA. ¿Dudas? Escribe a [hola@tractomula.com](mailto:hola@tractomula.com).

## Ejemplo de un texto de IA humanizado

**Antes**

> Espero que este mensaje le encuentre bien. Me pongo en contacto con usted para informarle de que, lamentablemente, su pedido 4471 ha experimentado un retraso. No se trata solo de una incidencia logística, sino de una situación que estamos gestionando con la máxima prioridad.
>
> El nuevo plazo de entrega estimado es el jueves 14, siempre que la aduana libere el contenedor antes del martes. Asimismo, le ofrecemos la posibilidad de cancelar sin coste hasta el miércoles 13 a las 12:00.

**Después**

> Lamentamos decirle que su pedido 4471 se retrasa. Calculamos que llegará el jueves 14, siempre que la aduana libere el contenedor antes del martes. Le estamos dando la máxima prioridad.
>
> Si prefiere cancelarlo, puede hacerlo sin coste hasta el miércoles 13 a las 12:00.

Dice lo mismo con bastantes menos palabras. El pedido, la fecha, la condición de la aduana, el plazo y el usted siguen ahí.

## Por qué usar este humanizador de IA

- **Lo primero es que se entienda.** Frases de una idea, palabras de la calle y lo importante arriba. Si el lector tiene que releer, se va.
- **Está pensado en español.** El gerundio de adorno ("reflejando nuestro compromiso"), el "me pongo en contacto con usted" o el "a nivel de" no salen en las listas traducidas del inglés.
- **No inventa.** Si falta un dato escribe `[FALTA DATO]` y te avisa. Tampoco pide perdón ni promete nada en tu nombre.
- **Comprueba los datos.** Lleva un revisor que compara tu original con la versión nueva y avisa si se ha perdido una fecha o ha aparecido una cifra.
- **Respeta tu forma de hablar.** Le pasas dos o tres textos tuyos y copia el tono. Si escribes "ustedes" o "vos", así se queda.
- **Sabe estarse quieto.** Un texto que ya suena a persona vuelve igual. Tampoco te llena un correo de "ojo", "pues" y "o sea" para parecer natural.
- **También sirve para escribir.** Una [guía aparte](references/escribir.md) explica cómo contar una historia, cómo vender de frente y qué pide cada formato, del correo de cobro al guion de vídeo.

## Cómo humanizar un texto de IA gratis

### Humanizar un texto con ChatGPT

La forma rápida, sin instalar nada.

1. Abre [SKILL.md](SKILL.md) y copia todo.
2. Pégalo en un chat nuevo.
3. Escribe "humaniza esto" y pega tu texto debajo.

Si vas a escribir textos nuevos, pega también [escribir.md](references/escribir.md).

Para no pegarlo cada vez, mira si tu cuenta tiene el apartado Skills. [Descarga el ZIP](https://github.com/txom/humanizador-de-ia/archive/refs/heads/main.zip), pulsa añadir y súbelo desde tu ordenador. OpenAI lo explica en su [página de ayuda](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

Si te haces un GPT propio, sube los dos archivos como conocimiento. En el cuadro de instrucciones no caben.

### Humanizar un texto con Gemini, Copilot y otros chats

Igual que en ChatGPT. Copia [SKILL.md](SKILL.md), pégalo en un chat nuevo y pon tu texto debajo.

### Humanizar un texto con Claude

1. [Descarga el ZIP](https://github.com/txom/humanizador-de-ia/archive/refs/heads/main.zip).
2. Abre los ajustes, busca el apartado de skills y súbelo.
3. Pega un texto y escribe "humaniza esto".

### Claude Code

```bash
npx skills add txom/humanizador-de-ia --global --agent claude-code
```

Sin Node también se puede.

```bash
git clone https://github.com/txom/humanizador-de-ia.git ~/.claude/skills/humanizador
```

### Codex, Cursor, Gemini CLI y los demás

```bash
npx skills add txom/humanizador-de-ia --global --agent '*'
```

## Qué puedes pedirle

| Quieres | Escribe |
|---|---|
| Humanizar un texto | "Humaniza esto" y el texto |
| Que suene a ti | "Humaniza esto con mi voz", dos o tres textos tuyos y el borrador |
| Ver qué ha cambiado | "Humaniza esto y enséñame los cambios" |
| Que enganche | "Está soso, haz que enganche". Te preguntará lo que solo sabes tú |
| Un texto nuevo | "Escríbeme un correo para..." y lo que haya que contar |
| Solo una opinión | "Revisa este texto sin tocarlo" |
| Corregir un archivo | "Humaniza la prosa de `borrador.md`" |

Lee siempre el resultado antes de mandarlo. Es tu nombre el que va debajo.

## Cómo escribe textos que enganchan

Si le pides un post, una newsletter o un guion, sigue este orden.

1. **Gancho.** La primera frase, que hace una de estas cuatro cosas.
   - Morbo. "Tengo el coche hecho un asco y una cita en 15 minutos."
   - Identificación. "No sé cómo decirle esto a mi jefe."
   - Información interesante. Un dato real que afecta a casi cualquiera, con su fuente.
   - Resultado con hueco. "80.000 seguidores. Gracias a copiar a otro."
2. **Contexto breve.** Una o dos frases.
3. **Problema.** Qué quiere el protagonista y qué se lo impide.
4. **Primera acción.** La que haría casi todo el mundo. Falla.
5. **Segunda acción.** Sube la tensión.
6. **Decisión distinta.** Lo que casi nadie hace.
7. **Desenlace.** Resuelve lo que prometió el gancho.
8. **Aprendizaje, si lo hay.** Una frase llana.
9. **Cierre, si hace falta.** Quién eres y en qué ayudas, una petición o una broma.

La historia la pones tú. Si falta una parte, te la pregunta.

## Cómo saber si un texto suena a IA, 30 señales

Los primeros son los que más delatan. La explicación, los ejemplos y las excepciones están en [SKILL.md](SKILL.md).

| | Patrón | Suena así |
|---|---|---|
| 1 | El contraste de mentira | "No es un taller, es una experiencia" |
| 2 | La moraleja | "Y eso lo cambia todo" |
| 3 | El redoble de tambor | "¿El resultado?" "Lo que nadie te cuenta" |
| 4 | Frases sueltas para dar drama | "Sola. Sin ahorros. Sin plan B" |
| 5 | Pregunta que se contesta sola | "¿Por qué ocurre? Porque..." |
| 6 | Adivinar al lector | "Seguro que te ha pasado" |
| 7 | Sinceridad anunciada | "Voy a ser honesto contigo" |
| 8 | La anécdota de plantilla | "Ayer un cliente me dejó sin palabras" |
| 9 | Ponerle nombre a todo | "Yo lo llamo el efecto espejo" |
| 10 | Arranque de redacción escolar | "En el mundo actual" |
| 11 | Gerundio de adorno | "Reflejando nuestro compromiso" |
| 12 | Importancia inflada | "Marca un antes y un después" |
| 13 | Lengua de folleto | "Soluciones integrales a tu medida" |
| 14 | Tríos porque sí | "Claro, cercano y eficaz" |
| 15 | Autoridad sin nombre | "Los expertos coinciden" |
| 16 | Dudas apiladas | "Podría potencialmente" |
| 17 | No mojarse | "Todo depende de cada caso" |
| 18 | Decir lo mismo dos veces | "En definitiva" |
| 19 | Conectores de manual | "Cabe destacar que" |
| 20 | Vocabulario inflado | "Llevar a cabo la implementación" |
| 21 | Inglés disfrazado | "Al final del día" "En base a" |
| 22 | Énfasis de sobra | "Realmente" "Sin duda" |
| 23 | Sinónimos en rueda | "La empresa, la compañía, la firma" |
| 24 | Nadie ha sido | "Se ha producido un error" |
| 25 | Rayas, dos puntos y punto y coma | Uno en cada frase |
| 26 | Negritas, emojis y listas de decoración | Un cohete en cada título |
| 27 | Todo del mismo tamaño | Párrafos gemelos |
| 28 | Lo que dijo el asistente | "¡Claro! Aquí tienes" |
| 29 | Cortesía en conserva | "Quedo a su entera disposición" |
| 30 | El disfraz de persona | "Ojo, que esto mola, eh" |

### Palabras que la IA repite mucho en español

Hastewire comparó 300 artículos escritos con IA y 300 páginas humanas sobre los mismos temas.

| Aparece en | Artículos de IA | Páginas humanas |
|---|---|---|
| "No solo" | 55 % | 9 % |
| "Clave", "fundamental" o "esencial" | 71 % | 7 % |
| "En resumen", "en conclusión" o "en definitiva" | 38 % | 1 % |

El [estudio](https://hastewire.com/es/research/words-that-give-ai-away) es de una empresa que vende un detector, así que léelo con esa cautela. Una palabra suelta no prueba quién escribió un texto.

## Comprobar que no se ha perdido ningún dato

Es un solo archivo de Python y no hay que instalar nada más.

```bash
python3 scripts/revisar.py nuevo.txt --compara original.txt
```

Con una versión que se ha comido el plazo y el número de pedido, contesta esto.

```text
FALTA  cifras  |  12:00
FALTA  cifras  |  13
FALTA  cifras  |  4471

0 fuertes, 0 débiles, 3 datos que no cuadran
```

Encuentra fórmulas y datos cambiados. No sabe quién escribió un texto ni si está bien escrito.

## Preguntas frecuentes sobre humanizar textos de IA

### ¿Qué es un humanizador de IA?

Una herramienta que coge un texto escrito con IA y le quita lo que suena a máquina. Este te lo devuelve en un español normal, sin cambiar los datos.

### ¿Hay un prompt para humanizar texto?

Sí, es este mismo archivo. Copia [SKILL.md](SKILL.md), pégalo en tu chat y pon tu texto debajo. Es más largo que un prompt normal porque lleva las 30 señales con su antes y su después.

### ¿Sirve para pasar un detector de IA?

No está hecho para eso y no lo promete. Los detectores fallan en los dos sentidos y cambian cada poco. Esta skill busca que el texto se entienda y suene a quien lo manda. Si tienes que entregar un trabajo en clase, sigue las normas de tu centro sobre el uso de IA.

### ¿Es gratis este humanizador?

Sí. Tiene licencia MIT, así que puedes usarlo, cambiarlo y meterlo en tu trabajo. Solo necesitas la IA que ya tengas.

### ¿Puedo humanizar un texto de ChatGPT en el propio ChatGPT?

Sí. Da igual qué IA lo escribió y cuál lo corrige. También funciona con textos escritos a mano que han quedado tiesos.

### ¿Funciona con el español de Latinoamérica?

Sí. Respeta el país de quien escribe y no cambia "ustedes", "vos" ni el vocabulario de cada sitio. La mayoría de los ejemplos son de España, así que las correcciones de otros países vienen muy bien.

### ¿A dónde va mi texto?

A la IA que estés usando y a nadie más. La skill es un archivo de texto y el revisor corre en tu ordenador.

### ¿Hay un humanizador de IA online?

Sí. El [humanizador de IA de Tractomula](https://tractomula.com/humanizador-de-ia/) funciona en el navegador. Quita lo mecánico sin instalar nada ni registrarte. Para reescribir frases enteras va mejor la skill.

## Ayuda a mejorar el humanizador

¿Ha dejado una frase que canta a IA, o ha tocado una que estaba bien? [Abre un issue](https://github.com/txom/humanizador-de-ia/issues) con el antes y el después. Quita antes los nombres y los datos privados. Si prefieres no hacerlo en público, escribe a [hola@tractomula.com](mailto:hola@tractomula.com).

## Quién lo hace

Soy [Txomin](https://tractomula.com/txomin/) y escribo en [Tractomula](https://tractomula.com/) sobre cómo usar la IA sin sonar a IA. También doy un [taller para equipos](https://tractomula.com/empresas/) que quieren contar lo que venden y que se entienda a la primera.

- **Web.** [tractomula.com](https://tractomula.com/)
- **Correo.** [hola@tractomula.com](mailto:hola@tractomula.com)
- **Más herramientas gratis.** [tractomula.com/herramientas](https://tractomula.com/herramientas/)

Los ganchos y el orden de las historias salen de entrevistas públicas a Álvaro Gijón, actor y profesor de teatro. El resto de la parte de escribir, de libros de narrativa y de leer más de cien correos de gente que vive de que la lean. La idea de ordenar los patrones por fuerza y enseñar el antes y el después viene de [Humanizer](https://github.com/blader/humanizer), que hace esto mismo en inglés. La lista de [señales de escritura con IA](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) de Wikipedia es otra buena lectura.

[Licencia MIT](LICENSE)
