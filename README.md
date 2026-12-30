# Humanizador de IA

**Humaniza textos de ChatGPT, Claude, Gemini y Copilot en español. Gratis y sin registro.**

Le das un texto que suena a robot y te lo devuelve como lo diría una persona, con los mismos datos. También te ayuda a escribir correos, posts y webs desde cero.

**¿Usas ChatGPT?** Son tres pasos y no hay que instalar nada.

1. Abre [este prompt](chatgpt.md) y pulsa el icono de copiar del recuadro.
2. Pégalo en un chat nuevo.
3. Pega tu texto debajo.

Sirve igual en Gemini, Copilot y Claude. Si usas Claude Code, Codex o Cursor, [instálalo con una línea](#instalar-el-humanizador).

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

## ¿Qué necesitas?

Hay cinco skills. Una skill es un archivo con instrucciones que la IA lee antes de hacer un trabajo.

| Quieres | Escribe algo así | Skill |
|---|---|---|
| Que un texto no suene a IA | "Humaniza esto" | [humanizador](skills/humanizador/SKILL.md) |
| Que suene a ti | "Aprende cómo escribo con estos tres correos" | [mi-voz](skills/mi-voz/SKILL.md) |
| Cobrar una factura, contestar una queja o decir que no | "Escríbele a Carlos, me debe la factura 218" | [correos](skills/correos/SKILL.md) |
| Un post, una newsletter o un vídeo que enganche | "Haz un post con lo que me pasó ayer" | [historias](skills/historias/SKILL.md) |
| Vender algo en una web, una ficha o una propuesta | "Revisa la portada de mi web" | [paginas-de-venta](skills/paginas-de-venta/SKILL.md) |

Si no sabes por cuál empezar, usa `humanizador`. Cuando lo hayas probado, dedica cinco minutos a `mi-voz`. Guarda cómo escribes en un archivo y las otras cuatro lo leen, así no tienes que explicárselo cada vez.

## Por qué usar este humanizador de IA

- **Lo primero es que se entienda.** Frases de una idea, palabras de la calle y lo importante arriba.
- **Está pensado en español.** El gerundio de adorno ("reflejando nuestro compromiso") o el "me pongo en contacto con usted" no salen en las listas traducidas del inglés.
- **No inventa.** Si falta un dato escribe `[FALTA DATO]` y te avisa. Tampoco pide perdón ni promete nada en tu nombre.
- **Vigila los datos.** Lleva un [revisor](#comprobar-que-no-se-ha-perdido-ningún-dato) que avisa si se ha perdido una fecha o si un "podría" se ha convertido en una promesa.
- **Sabe estarse quieto.** Un texto que ya suena a persona vuelve igual. Tampoco te llena un correo de "ojo", "pues" y "o sea" para parecer natural.

¿Quieres aprender a verlo tú? Aquí tienes las [30 señales de que un texto suena a IA](30-senales.md), cada una con su ejemplo.

## Instalar el humanizador

### ChatGPT, Gemini y Copilot

No se instala. [Copia el prompt](chatgpt.md) y pégalo en un chat nuevo. En esa página explico también cómo dejarlo guardado para no pegarlo cada vez.

Si tu empresa tiene ChatGPT Business o Enterprise, puede que tengas el apartado Skills. Descarga un ZIP de los de abajo, entra en Plugins, Skills, Add y elige "Upload from your computer".

### Claude

1. Descarga el ZIP que necesites.
   - [humanizador.zip](https://github.com/txom/humanizador/releases/latest/download/humanizador.zip)
   - [mi-voz.zip](https://github.com/txom/humanizador/releases/latest/download/mi-voz.zip)
   - [correos.zip](https://github.com/txom/humanizador/releases/latest/download/correos.zip)
   - [historias.zip](https://github.com/txom/humanizador/releases/latest/download/historias.zip)
   - [paginas-de-venta.zip](https://github.com/txom/humanizador/releases/latest/download/paginas-de-venta.zip)
2. En Claude, abre [tus skills](https://claude.ai/customize/skills/yours) y súbelo. Tiene que estar activada la ejecución de código.
3. Pega un texto y escribe "humaniza esto".

El botón verde de GitHub descarga el proyecto entero en otro formato. Usa los ZIP de esta lista.

### Claude Code, Codex, Cursor y Gemini CLI

Con esta línea eliges qué skills quieres y en qué programa.

```bash
npx skills add txom/humanizador
```

Para instalar solo una, di cuál.

```bash
npx skills add txom/humanizador --skill humanizador
```

Si ya lo tenías instalado, repite la línea para actualizarlo.

## Más cosas que puedes pedirle

- "Humaniza esto y enséñame los cambios."
- "Revisa este texto sin tocarlo."
- "Está soso, haz que enganche." Te preguntará lo que solo sabes tú.
- "Carlos sigue sin contestar al presupuesto. Escríbele otra vez."
- "Dame cuatro ganchos distintos para esta historia."
- "Convierte este post en un guion de vídeo."
- "Humaniza la prosa de `borrador.md`."

Lee siempre el resultado antes de mandarlo. Es tu nombre el que va debajo.

## Cómo escribe textos que enganchan

La skill [historias](skills/historias/SKILL.md) empieza por el gancho, que es la primera frase. Hace una de estas cuatro cosas.

| Gancho | Ejemplo |
|---|---|
| Morbo | "Tengo el coche hecho un asco y una cita en 15 minutos." |
| Identificación | "No sé cómo decirle esto a mi jefe." |
| Información interesante | Un dato real que afecta a casi cualquiera, con su fuente |
| Resultado con hueco | "80.000 seguidores. Gracias a copiar a otro." |

Después cuenta qué quiere el protagonista, qué intenta y le sale mal, qué hace distinto y cómo acaba. Los hechos los pones tú. Si falta una parte, te la pregunta.

## Comprobar que no se ha perdido ningún dato

Si tienes Python, este revisor compara tu original con la versión nueva. No hay que instalar nada más.

```bash
python3 skills/humanizador/scripts/revisar.py nuevo.txt --compara original.txt
```

Con una versión que se ha comido el plazo y el número de pedido, contesta esto.

```text
FALTA  cifras  |  12
FALTA  cifras  |  13
FALTA  cifras  |  4471
MIRA   duda  |  el original dice «estimado» y la versión nueva lo dice menos veces

0 fuertes, 0 débiles, 3 datos que no cuadran, 1 matices por mirar
```

Sabe que "1.250,00 €" y "1250 €" son lo mismo. También que "15 de marzo" es "15/3". No sabe quién escribió un texto ni si está bien escrito.

## Preguntas frecuentes sobre humanizar textos de IA

### ¿Qué es un humanizador de IA?

Una herramienta que coge un texto escrito con IA y le quita lo que suena a máquina. Este te lo devuelve en un español normal, sin cambiar los datos.

### ¿Hay un prompt para humanizar texto?

Sí, [es este](chatgpt.md). La skill completa hace lo mismo con más ejemplos y más excepciones.

### ¿Sirve para pasar un detector de IA?

No está hecho para eso y no lo promete. Los detectores fallan en los dos sentidos y cambian cada poco. Este humanizador busca que el texto se entienda y suene a quien lo manda. Si tienes que entregar un trabajo en clase, sigue las normas de tu centro sobre el uso de IA.

### ¿Es gratis este humanizador?

Sí. Tiene licencia MIT, así que puedes usarlo, cambiarlo y meterlo en tu trabajo. Solo necesitas la IA que ya tengas.

### ¿Puedo humanizar un texto de ChatGPT en el propio ChatGPT?

Sí. Da igual qué IA lo escribió y cuál lo corrige. También funciona con textos escritos a mano que han quedado tiesos.

### ¿Funciona con el español de Latinoamérica?

Sí. Respeta el país de quien escribe y no cambia "ustedes", "vos" ni el vocabulario de cada sitio. La mayoría de los ejemplos son de España, así que las correcciones de otros países vienen muy bien.

### ¿A dónde va mi texto?

A la IA que estés usando y a nadie más. Las skills son archivos de texto y el revisor corre en tu ordenador.

### ¿Hay un humanizador de IA online?

Sí. El [humanizador de IA de Tractomula](https://tractomula.com/humanizador-de-ia/) funciona en el navegador. Quita lo mecánico sin instalar nada ni registrarte. Para reescribir frases enteras va mejor el prompt o la skill.

## Ayuda a mejorarlo

¿Ha dejado una frase que canta a IA, o ha tocado una que estaba bien? [Abre un issue](https://github.com/txom/humanizador/issues) con el antes y el después. Quita antes los nombres y los datos privados. Si prefieres no hacerlo en público, escribe a [hola@tractomula.com](mailto:hola@tractomula.com).

Si cambias una skill, pasa antes estas [pruebas](pruebas.md).

## Quién lo hace

Soy [Txomin](https://tractomula.com/txomin/) y escribo en [Tractomula](https://tractomula.com/) sobre cómo usar la IA sin sonar a IA. También doy un [taller para equipos](https://tractomula.com/empresas/) que quieren contar lo que venden y que se entienda a la primera.

- **Web.** [tractomula.com](https://tractomula.com/)
- **Correo.** [hola@tractomula.com](mailto:hola@tractomula.com)
- **Más herramientas gratis.** [tractomula.com/herramientas](https://tractomula.com/herramientas/)

Los ganchos y el orden de las historias salen de entrevistas públicas a Álvaro Gijón, actor y profesor de teatro. El resto de la parte de escribir, de libros de narrativa y de leer más de cien correos de gente que vive de que la lean. La idea de ordenar los patrones por fuerza y enseñar el antes y el después viene de [Humanizer](https://github.com/blader/humanizer), que hace esto mismo en inglés. La lista de [señales de escritura con IA](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) de Wikipedia es otra buena lectura.

[Licencia MIT](LICENSE)
