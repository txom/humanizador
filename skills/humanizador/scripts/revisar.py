#!/usr/bin/env python3
"""Busca en un texto en español patrones que suenan a IA y compara los datos con el original.

  python3 revisar.py texto.txt
  python3 revisar.py nuevo.txt --compara original.txt
  cat texto.txt | python3 revisar.py -
  python3 revisar.py --test

FUERTE se mira siempre. DEBIL solo importa cuando se juntan varios.
MIRA avisa de que el original dudaba, ponía condiciones u obligaba más que la versión nueva.
Sale con 1 si hay algún FUERTE, tres o más DEBIL, algún MIRA o datos que no cuadran.
No mide si un texto lo escribió una IA y no predice lo que dirá un detector.
"""
import re
import sys

FUERTE = [
    ("1 contraste de mentira", r"\bno (?:es|son|era|fue) [^.?!;\n]{1,80}[,;:—–] ?(?:es|son|era|fue|sino)\b"
     r"|\bno (?:solo|sólo|se trata|está en|va de)\b[^.?!\n]{1,120}(?:\bsino\b|[—–,;] ?(?:es|está|también|además)\b)"
     r"|\bno se trata (?:solo |sólo )?de\b"
     r"|\bno (\w+) [^.?!\n]{1,60}\. (?:\1|gané|aprendí|encontré|descubrí)\b"),
    ("2 moraleja", r"lo cambi(?:a|an|ó|aron|ará|arán) todo|ahí está la clave|la clave (?:está|no está) en|de eso se trata|marca la diferencia"),
    ("3 redoble de tambor", r"lo que (?:casi )?nadie te (?:dice|cuenta)|te cuento un secreto|aquí viene lo (?:bueno|interesante|mejor)|la realidad es otra|\bspoiler\b|¿(?:y )?(?:el resultado|lo mejor|la clave|la solución)\?"),
    ("4 frases sueltas", r"\b(sin|cero|más|menos|nada de) [^\W\d]+\. \1 [^\W\d]+"),
    ("5 pregunta de relleno", r"¿y (?:tú|vosotros|ustedes|vos|usted)\b[^?\n]{0,60}\?|¿(?:tú )?qué opin[aáeé]\w*\?|\b(?:te|os|los) leo en (?:los )?comentarios"),
    ("6 adivinar al lector", r"seguro que (?:te|alguna vez|ya)|sé lo que estás pensando|todos hemos (?:estado|pasado|vivido)|¿te (?:suena|ha pasado)"),
    ("7 sinceridad anunciada", r"\b(?:te|os) (?:digo|cuento|confieso) una cosa|\bte lo digo (?:con|yo)\b|voy a ser (?:muy |totalmente )?(?:sincer|honest)[oa]|seamos (?:sincer|honest)[oa]s|mano en el (?:corazón|pecho)|te lo puedo asegurar"),
    ("8 anécdota de plantilla", r"me dejó sin palabras|una (?:frase|pregunta|conversación) que (?:me |lo )?cambió"),
    ("10 arranque escolar", r"en el mundo actual|en la era digital|en un mundo (?:donde|en el que|cada vez)|en un entorno cada vez|desde tiempos inmemoriales"),
    ("11 gerundio de adorno", r", (?:lo que )?(?:garantizando|reflejando|destacando|evidenciando|subrayando|consolidando|potenciando|permitiendo|fomentando|demostrando|reforzando|asegurando|impulsando|subraya|refleja|evidencia)\b"),
    ("12 importancia inflada", r"un antes y un después|(?:juega|desempeña) un papel|un hito\b|paso decisivo"),
    ("13 lengua de folleto", r"soluciones? (?:\w+ )?integral|siguiente nivel|en cada paso|de vanguardia|sumérgete|\bdescubre cómo|a (?:otro|un nuevo) nivel"),
    ("15 autoridad sin nombre", r"(?:los )?expertos (?:coinciden|afirman|recomiendan|señalan)|(?:numerosos|diversos|varios) estudios|está (?:científicamente )?(?:comprobado|demostrado) que"),
    ("16 dudas apiladas", r"podr[íi]an? (?:potencialmente|quizás?|tal vez|posiblemente)|quizás? (?:podr|pued)"),
    ("18 resumen repetido", r"\ben (?:resumen|conclusión|definitiva|síntesis)\b"),
    ("28 resto del chat", r"aquí tienes (?:el|la|una?|tu)\b|espero que (?:te|os|le) (?:sirva|sea útil|ayude)|como modelo de lenguaje|mi última actualización|\[(?:inserta|tu nombre|nombre)[^\]]*\]"),
    ("29 cortesía en conserva", r"(?:mensaje|correo|email) (?:te|le|os|les) encuentre bien|me pongo en contacto con|entera disposición|paciencia y comprensión|cualquier duda o consulta"),
]
DEBIL = [
    ("9 nombre para todo", r"\b(?:yo )?lo llamo (?:el|la|los|las) |me gusta llamarl[oa]"),
    ("17 no mojarse", r"tanto si [^.?!\n]{1,60} como si|por un lado|depende de cada caso"),
    ("19 conector de manual", r"\basimismo\b|cabe (?:destacar|señalar|mencionar)|es importante (?:destacar|señalar|mencionar)|en este sentido|(?:^|\. )además,|por otro lado"),
    ("20 vocabulario inflado", r"\b(?:crucial|fundamental|esencial|robust[oa]s?|innovador(?:a|es|as)?|transformador(?:a|es|as)?|integral(?:es)?|desafíos?|implementa(?:r|da|do|ción)|utilizar|potenciar|profundizar|optimizar)\b|se erige como|llevar a cabo"),
    ("21 inglés disfrazado", r"hacer? sentido|al final del día|en base a|mi nombre es|a nivel de\b"),
    ("22 énfasis de sobra", r"\b(?:realmente|verdaderamente|literalmente|enormemente|auténtic[oa]s?)\b|sin duda|la verdad es que"),
    ("24 nadie ha sido", r"los datos (?:nos )?(?:cuentan|hablan|dicen)|se ha(?:n)? (?:producido|detectado)"),
    ("25 raya larga o punto y coma", r"[—–](?!\d)|;"),
    ("26 emoji o negrita de adorno", r"[\U0001F300-\U0001FAFF\u2600-\u27BF]"),
]

NUM = re.compile(r"\d+(?:[.,:/]\d+)*")
ENLACE = re.compile(r"https?://[^\s)>\]]+|[\w.+-]+@[\w-]+\.[\w.]+")
NOMBRE = re.compile(r"(?<![.?!:¿¡\"\n] )(?<=[a-záéíóúñü,] )[A-ZÁÉÍÓÚÑ][\wáéíóúñü]+")
PALABRA = re.compile(r"\w+")


def prosa(texto):
    """Líneas con su número, sin código, sin citas en bloque y sin lo que va entre comillas."""
    codigo = False
    for n, linea in enumerate(texto.splitlines(), 1):
        if linea.lstrip().startswith("```"):
            codigo = not codigo
            continue
        if codigo or linea.lstrip().startswith(">"):
            continue
        linea = re.sub(r"`[^`]*`|https?://\S+", "", linea)
        yield n, re.sub(r'"[^"]*"|«[^»]*»|“[^”]*”', '""', linea)


def patrones(texto):
    avisos = []
    for n, linea in prosa(texto):
        for nivel, reglas in (("FUERTE", FUERTE), ("DEBIL", DEBIL)):
            for nombre, patron in reglas:
                for m in re.finditer(patron, linea, re.I):
                    avisos.append((n, nivel, nombre, m.group(0).strip()[:70]))
    return avisos


MESES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
LETRAS = dict(zip("dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis diecisiete dieciocho "
                  "diecinueve veinte treinta cuarenta cincuenta sesenta setenta ochenta noventa cien mil".split(),
                  [*range(2, 21), 30, 40, 50, 60, 70, 80, 90, 100, 1000]))
MATICES = {
    "duda": r"\bpodr[íi]a[ns]?\b|\bpuede[ns]?\b|\bquizás?\b|\btal vez\b|\ba lo mejor\b|\bprobable(?:mente)?\b|\bposible(?:mente)?\b|\bparecen?\b"
            r"|\bestimad[oa]s?\b(?! (?:cliente|señor|(?-i:[A-ZÁÉÍÓÚÑ])))|\bprevist[oa]s?\b|\b(?:calcul|estim)amos\b|\bcre(?:o|emos)\b|\ben principio\b|\baproximad\w+|\balrededor de\b|\bcerca de\b|\bunos \d",
    "condición": r"\bsiempre que\b|\bsalvo\b|\bexcepto\b|\ben caso de\b|\ba menos que\b|\bsujet[oa]s? a\b|\ba condición\b|\bsi\b",
    "alcance": r"\balgun[oa]s\b|\bla mayoría\b|\bcasi\b|\bparte de\b|\bcomo (?:máximo|mínimo|mucho)\b|\bal menos\b|(?<!no )(?<!trata )\bsolo\b",
    "obligación": r"\bdeb(?:e|en|es|emos|erá|erán|ería|erían)\b|\bt(?:iene|ienen|ienes|enemos) que\b|\bhay que\b|\bobligatori[oa]s?\b|\bes necesario\b",
}


def fecha(m):
    """15 de marzo de 2027, 15/3/2027 y 15-03-27 acaban siendo lo mismo."""
    dia, mes, anio = m.groups()
    mes = MESES.index(mes.lower()) + 1 if mes.lower() in MESES else int(mes)
    if not (1 <= mes <= 12 and 1 <= int(dia) <= 31):
        return m.group(0)
    anio = "" if not anio else " " + (anio if len(anio) == 4 else "20" + anio)
    return f" {int(dia)}/{mes}{anio} "


def tarde(m):
    hora = int(m.group(1))
    return f"{hora + 12 if hora < 12 else hora}{m.group(2) or ''}"


def cifra(x):
    """1.250,00 y 1250 son la misma cifra. 14:00 y 14 también."""
    x = re.sub(r":00$", "", x)
    # ponytail: 1,250 se lee como decimal. Si hacen falta los miles con coma de México, pedir el país por opción.
    if re.fullmatch(r"\d{1,3}(?:\.\d{3})+(?:,\d+)?", x):
        x = x.replace(".", "")
    elif re.fullmatch(r"\d{1,3}(?:,\d{3})+\.\d+", x):
        x = x.replace(",", "")
    if re.fullmatch(r"\d+[.,]\d+", x):
        x = x.replace(",", ".").rstrip("0").rstrip(".")
    return x


def cifras(texto):
    texto = re.sub(r"(?<![\d.,])\d{2,3}(?: \d{2,3}){2,4}(?![\d.,]\d)", lambda m: m.group(0).replace(" ", ""), texto)  # teléfonos
    texto = re.sub(r"\b(\d{1,2}) de (" + "|".join(MESES) + r")(?: del? (\d{4}))?\b", fecha, texto, flags=re.I)
    texto = re.sub(r"(?<![\d/-])(\d{1,2})/(\d{1,2})(?:/(\d{4}|\d{2}))?(?![\d/-])", fecha, texto)
    texto = re.sub(r"(?<![\d-])(\d{1,2})-(\d{1,2})-(\d{4}|\d{2})(?![\d-])", fecha, texto)
    texto = re.sub(r"\b(\d{1,2})(:\d\d)? de la (?:tarde|noche)\b", tarde, texto)
    return {cifra(x) for x in NUM.findall(texto)}


def datos(texto):
    enlaces = {e.rstrip(".,;:") for e in ENLACE.findall(texto)}
    resto = ENLACE.sub(" ", texto)
    return {"cifras": cifras(resto), "enlaces": enlaces, "nombres": set(NOMBRE.findall(resto))}


def en_letra(numero, un_texto, otro_texto):
    """El 3 no se ha perdido si ahora pone tres y antes no lo ponía."""
    letra = next((k for k, v in LETRAS.items() if str(v) == numero), None)
    return bool(letra) and letra in un_texto and letra not in otro_texto


def compara(original, nuevo):
    """Lo que falta y lo que sobra. Los nombres se buscan en todo el otro texto porque pueden abrir frase."""
    a, b, difs = datos(original), datos(nuevo), []
    pal_a, pal_b = set(PALABRA.findall(original)), set(PALABRA.findall(nuevo))
    min_a, min_b = {p.lower() for p in pal_a}, {p.lower() for p in pal_b}
    for tipo in a:
        falta, sobra = a[tipo] - b[tipo], b[tipo] - a[tipo]
        if tipo == "nombres":
            falta, sobra = falta - pal_b, sobra - pal_a
        if tipo == "cifras":
            falta = {x for x in falta if not en_letra(x, min_b, min_a)}
            sobra = {x for x in sobra if not en_letra(x, min_a, min_b)}
        difs += [("FALTA", tipo, x) for x in sorted(falta)] + [("NUEVO", tipo, x) for x in sorted(sobra)]
    return difs


def matices(original, nuevo):
    """Dónde el original dudaba, condicionaba u obligaba más que la versión nueva."""
    avisos = []
    for tipo, patron in MATICES.items():
        a, b = ([x.lower() for x in re.findall(patron, t, re.I)] for t in (original, nuevo))
        if len(b) < len(a):
            avisos.append((tipo, ", ".join(dict.fromkeys(a))))
    return avisos


def lee(ruta):
    if ruta == "-":
        return sys.stdin.read()
    with open(ruta, encoding="utf-8") as f:
        return f.read()


def test():
    def nombres(t, nivel="FUERTE"):
        return {a[2].split()[0] for a in patrones(t) if a[1] == nivel}

    casos = {
        "1": ["No es un gasto, es una inversión.", "No solo vendemos, sino que ayudamos.", "La clave no está en vender — está en no depender.",
              "No perdí un cliente. Gané una lección.", "No hace falta dinero. Hace falta tiempo."],
        "3": ["¿El resultado? Más ventas.", "Lo que nadie te cuenta de las hipotecas."],
        "2": ["Pequeños gestos que lo cambian todo."],
        "4": ["Abrí la tienda. Sin ahorros. Sin red."],
        "5": ["¿Y tú, qué harías?", "¿Qué opinas?", "Te leo en comentarios."],
        "7": ["Voy a ser sincero, no me gusta.", "Te digo una cosa, esto funciona."],
        "8": ["Su respuesta me dejó sin palabras."],
        "10": ["En el mundo actual todo va rápido."],
        "11": ["Subieron las ventas, reflejando el esfuerzo."],
        "13": ["Lleva tu negocio al siguiente nivel."],
        "29": ["Espero que este mensaje le encuentre bien."],
    }
    for codigo, frases in casos.items():
        for frase in frases:
            assert codigo in nombres(frase), (codigo, frase)
    for limpia in ("¿Vienes tú o voy yo?", "Lo cambié todo de sitio.", "Buenas Luis, al final no llego a lo de mañana. ¿Te va bien el viernes a las 10?",
                   "No está Marta, vuelve el lunes.", "Es una casa grande y tiene jardín.",
                   'El cliente escribió "no es caro, es carísimo" en la encuesta.'):
        assert not nombres(limpia), (limpia, patrones(limpia))
    original = "El pedido 4471 llega el jueves 14 a las 12:00. Lo lleva Marta desde Vigo. Más en https://ejemplo.es/a."
    assert compara(original, original) == []
    difs = compara(original, "El pedido 4471 llega el jueves 15. Lo lleva Marta con Luis.")
    assert ("FALTA", "cifras", "14") in difs and ("NUEVO", "cifras", "15") in difs
    assert ("FALTA", "cifras", "12") in difs and ("FALTA", "nombres", "Vigo") in difs
    assert ("NUEVO", "nombres", "Luis") in difs and ("FALTA", "enlaces", "https://ejemplo.es/a") in difs
    assert not [d for d in difs if d[2] == "Marta"]
    # Mismos datos con otro formato. No es una pérdida.
    assert compara("Son 1.250,00 € el 15 de marzo de 2027 a las 14:00. Hay 3 plazas.",
                   "Son 1250 € el 15/3/2027 a las 14 h. Hay tres plazas.") == []
    assert compara("Llama al 948 12 34 56.", "Llama al 948 123 456.") == []
    assert matices("Estimada Marta, hola.", "Hola Marta.") == []
    assert compara("A las 14:30, el 3,50 %.", "A las 2:30 de la tarde, el 3,5 %.") == []
    # Cambios de verdad, aunque se parezcan.
    assert ("FALTA", "cifras", "1250") in compara("Son 1.250 €.", "Son 1.350 €.")
    assert ("FALTA", "cifras", "15/3") in compara("El 15 de marzo.", "El 15 de abril.")
    assert ("FALTA", "cifras", "3") in compara("Hay 3 plazas y tres salas.", "Hay tres salas.")
    assert matices("Podría aplicarse un recargo.", "Aplicaremos un recargo.") == [("duda", "podría")]
    assert matices("Llega el 14, siempre que lo libere la aduana.", "Llega el 14.") == [("condición", "siempre que")]
    assert matices("Puede cancelar si avisa.", "Si avisa, puede cancelar.") == []
    print("pruebas ok")


def main(args):
    if "-h" in args or "--help" in args:
        print(__doc__)
        return 0
    if "--test" in args:
        test()
        return 0
    original = None
    if "--compara" in args:
        i = args.index("--compara")
        if i + 1 >= len(args):
            print("Falta el archivo original después de --compara", file=sys.stderr)
            return 2
        original = args[i + 1]
        args = args[:i] + args[i + 2:]
    if len(args) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        texto = lee(args[0])
        antes = lee(original) if original else ""
    except (OSError, UnicodeDecodeError) as e:
        print(f"No puedo leer el archivo. {e}", file=sys.stderr)
        return 2
    difs, mira = (compara(antes, texto), matices(antes, texto)) if original else ([], [])
    avisos = patrones(texto)
    for n, nivel, nombre, trozo in avisos:
        print(f"línea {n}  {nivel:6}  {nombre}  |  {trozo}")
    for estado, tipo, valor in difs:
        print(f"{estado}  {tipo}  |  {valor}")
    for tipo, palabras in mira:
        print(f"MIRA   {tipo}  |  el original dice «{palabras}» y la versión nueva lo dice menos veces")
    fuertes = sum(a[1] == "FUERTE" for a in avisos)
    debiles = len(avisos) - fuertes
    print(f"\n{fuertes} fuertes, {debiles} débiles" + (f", {len(difs)} datos que no cuadran, {len(mira)} matices por mirar" if original else ""))
    return int(bool(fuertes or debiles >= 3 or difs or mira))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
