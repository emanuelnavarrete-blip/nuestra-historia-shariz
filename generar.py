import hashlib
import html
import os
import re

# 1. Datos generales
titulo_principal = "Nuestra Historia"
subtitulo = "A ti, mi Shariz Jared. Si algún día olvidas cuánto te amé, vuelve a leer nuestra historia."
archivo_cancion = "wonderwall.mp3"
nombre_cancion = "Wonderwall - Oasis"

# Usa "." si las fotos/videos están sueltos en la misma carpeta que index.html (como en tu GitHub),
# o usa "recuerdos" si están dentro de la carpeta recuerdos.
carpeta_media = "."

detalles_amor = [
    "Eres mi pensamiento favorito 🎀 ♥",
    "Gracias por cada sonrisa tuya ✧ ♡",
    "Mi lugar seguro siempre será a tu lado ♥ 🎀",
    "Cada instante contigo me enamora más ♡ ✧",
    "Contigo todo tiene más luz 🎀 ♥"
]

poema_titulo = "A ti, mi Shariz Jared"
poema_subtitulo = "Si algún día olvidas cuánto te amé, vuelve a leer nuestra historia."

poema_texto = """No sé en qué momento exacto Dios decidió cruzar nuestros caminos. Quizás fue mucho antes de aquel primer mensaje, antes de aquella pregunta lanzada al aire en TikTok, antes de que dos personas que trabajaban en el mismo banco descubrieran que tenían algo más en común que un lugar de trabajo.

Quién diría que una simple respuesta terminaría convirtiéndose en mi conversación favorita, que una solicitud de amistad se convertiría en una historia, y que un número de teléfono sería la primera puerta hacia la persona con la que hoy sueño compartir mi vida.

Y entonces llegó aquel 25 de diciembre de 2025.

Mientras el mundo celebraba la Navidad, yo estaba intentando conseguir algo que ningún regalo podía comprar: una oportunidad contigo.

Te invité a salir. Recuerdo que aceptaste con miedo, quizás sin imaginar todo lo que había detrás de aquel hombre que te decía, con tanta seguridad, que sería el hombre con quien te quedarías toda la vida; que ya no tendrías que salir con nadie más, porque mi intención era amarte tanto que no necesitarías buscar ese amor en otra persona.

Te prometí amarte de una manera tan bonita que las heridas de tu pasado dejaran de doler. No porque pudiera borrar lo que habías vivido, sino porque quería demostrarte que también existía un amor capaz de cuidarte, respetarte y hacerte sentir segura.

Y aunque no sabía todo lo que nos esperaba, tenía algo muy claro: quería ser el hombre con quien eligieras compartir tu vida.

Nuestra primera cita tenía como destino la playa, pero el destino, que a veces tiene maneras extrañas de escribir las historias, terminó llevándonos a Habich, cerca de mi casa.

Y allí, entre conversaciones y unas alitas, comenzó algo que ninguno de los dos podía imaginar hasta dónde llegaría.

Aquella noche me atreví a robarte un beso.

Quizás para ti fue solamente un beso inesperado, pero para mí fue el comienzo de un sentimiento que todavía hoy intento explicar con palabras.

Al día siguiente volvimos a vernos. Esta vez me regalaste algo mucho más grande que un beso correspondido: me permitiste conocerte un poquito más. Me contaste tu historia, me mostraste partes de tu corazón y entendí que no quería ser alguien que llegara a tu vida para dejar más heridas.

Quería cuidarte.

Me prometí esforzarme por hacerte feliz, proteger tu corazón y demostrarte que el amor también puede ser un lugar donde descansar.

Y así comenzó nuestra historia, mi niña.

Una historia que tiene su propia canción: *Wonderwall*.

Cada vez que suena, quisiera que el mundo se detuviera un instante y nos devolviera a todos esos momentos en los que bastaba tenerte cerca para sentir que todo estaba bien.

Todavía recuerdo mi cumpleaños, cuando llegaste a mi vida con aquellas zapatillas que tanto quería. Quizás para otros era un regalo, pero para mí era mucho más: era saber que alguien había pensado en mí, que alguien había querido hacerme feliz.

Y cómo olvidar tu cumpleaños...

Por primera vez llevé mariachis para una mujer. Quería verte sonreír, sorprenderte y hacerte sentir protagonista de un día que merecía ser inolvidable. Preparé una celebración hermosa, con J-Hope, tu artista favorito de BTS, porque quería que por un momento todo lo que te gusta, todo lo que te hace feliz y todo lo que eres estuviera presente.

Si pudiera volver a vivir ese día, volvería a organizarlo todo, solamente para contemplar otra vez esa sonrisa tuya.

Esa sonrisa que tanto amo.

Porque sí, mi amor, también amo tus berrinches, tus caprichos, esa manera tan tuya de ser una niñita engreída que a veces me hace renegar y que, al mismo tiempo, me hace querer abrazarte todavía más.

No quiero que pierdas esa parte de ti. No quiero que la vida te quite esa espontaneidad, esa dulzura ni esa niña que llevas dentro.

Le pido a Dios que cuide tu corazón siempre, incluso en aquellos momentos en los que yo no sepa encontrar las palabras correctas para hacerlo.

Fuiste la primera mujer que llevé a mi casa, la primera a quien mi familia recibió con cariño, la primera que hizo que mi hogar también fuera el suyo. Porque desde que llegaste, nunca quise que te sintieras como una visita, sino como parte de mi familia. Quería que supieras que allí también tenías un hogar, un lugar donde siempre pudieras sentirte querida, acogida y en familia.

Y yo tuve el privilegio de ser el primer hombre que conoció a tus padres, de acercarme a tu mundo y de conocer esa parte de tu historia que no cualquiera tiene la oportunidad de conocer.

Qué bonito fue descubrir que no solamente estaba enamorándome de una mujer, sino que también estaba encontrando un lugar en su vida.

Fuimos a la iglesia juntos.

Y cada vez que pienso en eso, recuerdo que mis sueños contigo nunca fueron solamente materiales. Claro que quiero viajar contigo, conocer nuevos países, conseguir éxitos, tener estabilidad económica, ahorrar para nuestra casa y construir un patrimonio.

Pero también quiero que nunca nos falte Dios.

Quiero que nuestros hijos crezcan sabiendo que existe un Dios al que podemos acudir cuando la vida se vuelve difícil. Quiero una niña y un niño, quiero escuchar sus risas por nuestra casa, quiero verlos crecer y descubrir en ellos un poquito de cada uno de nosotros.

Quiero viajar contigo por el mundo y regresar siempre al mismo hogar.

Quiero verte cumplir tus sueños y que tú me veas cumplir los míos.

Quiero que algún día miremos hacia atrás y podamos decir: «Mira todo lo que conseguimos, amor. Y pensar que un día solamente éramos dos personas conversando por TikTok».

Pero nuestra historia no solamente está hecha de cumpleaños, regalos, canciones y besos.

También está hecha de esos días en los que la vida nos puso a prueba.

Recuerdo cuando mi carro se malogró y estuviste conmigo. Cuando tuve que acompañarte al hospital porque te encontrabas mal. Cuando nos tocó preocuparnos, resolver problemas y sostenernos mutuamente.

Recuerdo cuando luchábamos por nuestras oportunidades laborales, cuando celebramos que ingresaste a trabajar al banco y cuando yo también conseguí una oportunidad laboral que representaba un paso importante para mi futuro.

Qué bonito fue verte avanzar.

Qué bonito fue saber que no solamente compartíamos momentos de diversión, sino también sacrificios, preocupaciones, metas y sueños.

Y cuando alguna vez sentiste que no podías más, cuando pensaste que quizás era mejor estar sola, yo intenté mostrarte que no tenías que cargar con todo tú sola.

Siempre quise que entendieras que una relación no significa que nunca tendremos problemas. Significa que, cuando aparezcan, podamos recordar que estamos en el mismo equipo.

Yo quería ser esa mano firme a la que pudieras sujetarte cuando sintieras que el mundo te estaba tumbando.

No porque seas débil, sino porque incluso las personas más fuertes merecen tener dónde descansar.

Y si algo he querido desde que llegaste a mi vida, es que nunca tengas que preguntarte si tienes a alguien a tu lado.

Porque yo quería estar.

En tus días buenos, en tus días malos, en tus berrinches, en tus logros, en tus miedos, en tus silencios y en todas esas versiones de ti que quizás todavía no conoces.

Pero hoy también quiero hablarte de algo que me duele.

A veces dos personas que se aman pueden terminar haciéndose sentir solas, no porque hayan dejado de quererse, sino porque, en medio de sus emociones, dejan de escucharse.

Ayer yo sentí que no estabas considerando lo que sentía mientras te esperaba.

Y tú sentiste que no estuve para ti cuando más me necesitabas.

Qué triste, ¿verdad?

Dos personas que han querido cuidarse tanto, terminando una noche sintiendo que la otra no estaba ahí.

Quizás me ganó el orgullo. Quizás te ganó la frustración. Quizás ambos esperamos que el otro entendiera algo que nunca supimos expresar correctamente.

Y quiero pedirte perdón por mi manera de reaccionar.

No quiero que mis emociones se conviertan en una razón para hacerte sentir abandonada. No quiero que una discusión te haga dudar de cuánto me importas.

Pero tampoco quiero que olvidemos que ambos tenemos un corazón que merece ser cuidado.

No te escribo esto para recordarte mis esfuerzos, para cobrarte los regalos, los momentos ni las cosas que hice por ti.

Te lo escribo porque cada uno de esos recuerdos tiene un pedacito de mi corazón.

Y porque todavía hay tantas cosas que quisiera vivir contigo.

Todavía quiero conocer nuevos países de tu mano.

Todavía quiero ahorrar contigo para nuestra casa.

Todavía quiero verte con nuestro bebé en brazos.

Todavía quiero llevarte flores sin que sea una fecha especial.

Todavía quiero escucharte cantar, verte sonreír, renegar por tus caprichos y quedarme mirándote cuando no te des cuenta.

Todavía quiero que *Wonderwall* sea nuestra canción.

Todavía quiero arrodillarme algún día delante de Dios y agradecerle por haberme permitido construir una familia contigo.

No sé qué nos depara el futuro, Shariz Jared.

No puedo prometerte que nunca volveremos a discutir, que nunca nos equivocaremos o que todos los días serán perfectos.

Pero sí puedo decirte que mi intención nunca fue amarte solamente cuando todo fuera bonito.

Yo quería amarte también cuando la vida se pusiera difícil.

Quería aprender a escucharte mejor, comprenderte mejor y construir contigo una relación en la que ninguno tuviera que sentirse solo.

Y si algún día la vida nos permite mirar hacia atrás desde nuestro hogar, con nuestros hijos jugando cerca y nuestras fotografías llenando las paredes, quisiera encontrar esta página y mostrarte dónde comenzó todo.

Mostrarte aquella pregunta de TikTok.

Recordarte aquel 25 de diciembre.

Volver a escuchar nuestra canción.

Y decirte que, entre millones de personas, tuve la fortuna de encontrarte.

**Mi Shariz, yo no quería ser una página bonita en tu historia. Quería ser el hombre con quien escribieras todas las que todavía faltan.**

Si alguna vez dudas de lo que significaste para mí, vuelve aquí.

Si alguna vez olvidas cómo te miraba, vuelve aquí.

Si alguna vez la vida nos hace olvidar lo bonito que fue encontrarnos, vuelve aquí.

Porque antes de cualquier discusión, antes de cualquier orgullo y antes de cualquier herida, existieron dos personas que se eligieron, que se besaron por primera vez y que comenzaron a soñar con una vida juntos.

Y yo todavía miro ese futuro con amor.

Con amor del bueno, del que quiere construir, del que quiere cuidar, del que quiere aprender y del que le pide a Dios que bendiga aquello que dos corazones intentan construir.

**Gracias por haber sido mi historia favorita.**

Y si todavía me lo permites...

**Quisiera que sigamos escribiéndola.**

Con todo mi amor,

Tu Ema. ❤️"""


def calcular_hash_archivo(ruta_completa):
    hasher = hashlib.sha256()
    with open(ruta_completa, "rb") as archivo:
        while bloque := archivo.read(65536):
            hasher.update(bloque)
    return hasher.hexdigest()


def formatear_poema(texto):
    parrafos = [p.strip() for p in texto.strip().split("\n\n") if p.strip()]
    html_parrafos = []
    for p in parrafos:
        seguro = html.escape(p)
        seguro = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", seguro)
        seguro = re.sub(r"\*(.+?)\*", r"<em>\1</em>", seguro)
        seguro = seguro.replace("\n", "<br>")
        html_parrafos.append(f"<p>{seguro}</p>")
    return "\n".join(html_parrafos)


poema_html = formatear_poema(poema_texto)

# 2. Leemos la carpeta, quitamos duplicados exactos y ordenamos: primero fotos, luego videos
extensiones_foto = (".jpg", ".jpeg", ".png", ".webp", ".gif")
extensiones_video = (".mp4", ".mov", ".webm", ".m4v")

carpeta_lectura = "." if not carpeta_media else carpeta_media
hashes_vistos = set()
fotos_unicas = []
videos_unicos = []
duplicados_omitidos = 0

if os.path.exists(carpeta_lectura):
    for nombre_archivo in sorted(os.listdir(carpeta_lectura), key=str.lower):
        if nombre_archivo.lower() == "index.html":
            continue
        ruta_completa = os.path.join(carpeta_lectura, nombre_archivo)
        if not os.path.isfile(ruta_completa):
            continue
        ext = os.path.splitext(nombre_archivo)[1].lower()
        if ext not in extensiones_foto and ext not in extensiones_video:
            continue

        huella = calcular_hash_archivo(ruta_completa)
        if huella in hashes_vistos:
            duplicados_omitidos += 1
            continue
        hashes_vistos.add(huella)

        ruta_relativa = (
            nombre_archivo
            if carpeta_lectura == "."
            else f"{carpeta_lectura.strip('/')}/{nombre_archivo}"
        )
        if ext in extensiones_foto:
            fotos_unicas.append(("foto", ruta_relativa, nombre_archivo))
        else:
            videos_unicos.append(("video", ruta_relativa, nombre_archivo))

archivos_media = fotos_unicas + videos_unicos
total_media = len(archivos_media)

# 3. Generamos las tarjetas de fotos y videos con pequeños detalles de amor
tarjetas_html = ""
for i, (tipo, ruta, _) in enumerate(archivos_media, start=1):
    ruta_segura = html.escape(ruta)
    alt_seguro = html.escape(f"Recuerdo {i} con Shariz")
    frase_amor = html.escape(detalles_amor[(i - 1) % len(detalles_amor)])
    etiqueta_media = "Video" if tipo == "video" else "Recuerdo"

    if tipo == "video":
        media_html = f"""
        <video class="media-item" controls playsinline preload="metadata">
            <source src="{ruta_segura}" type="video/mp4">
            Tu navegador no soporta este video.
        </video>
        """
    else:
        media_html = f'<img class="media-item" src="{ruta_segura}" alt="{alt_seguro}" loading="lazy">'

    tarjetas_html += f"""
    <article class="card">
        <div class="card-top">
            <span class="badge">🎀 {etiqueta_media} #{i:02d}</span>
            <span class="corazon-pulso">♥</span>
        </div>
        <div class="media-frame">
            {media_html}
        </div>
        <div class="detalle-amor">{frase_amor}</div>
    </article>
    """

if not tarjetas_html:
    tarjetas_html = """
    <div class="card">
        <p class="mensaje-vacio">🎀 Pon tus fotos y videos en la carpeta del proyecto y vuelve a ejecutar el script.</p>
    </div>
    """

# 4. Plantilla completa de la página web
pagina_html = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{html.escape(titulo_principal)} · {html.escape(poema_titulo)}</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,400;1,600&family=Nunito:wght@500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {{
            --fresa: #d94e82;
            --fresa-oscuro: #9e2756;
            --chicle: #ffe6f0;
            --texto: #3d222c;
            --texto-suave: #754a5b;
            --borde: rgba(217, 78, 130, 0.24);
        }}
        * {{
            box-sizing: border-box;
        }}
        html {{
            scroll-behavior: smooth;
        }}
        body {{
            font-family: 'Nunito', 'Segoe UI', sans-serif;
            background:
                radial-gradient(circle at 12% 8%, #ffdce9 0%, transparent 45%),
                radial-gradient(circle at 88% 18%, #ffe8f3 0%, transparent 45%),
                radial-gradient(circle at 50% 85%, #fce1ee 0%, transparent 50%),
                linear-gradient(180deg, #fff6fa 0%, #ffe6f1 55%, #fbd6e7 100%);
            color: var(--texto);
            margin: 0;
            padding: 26px 16px 56px 16px;
            line-height: 1.7;
            min-height: 100vh;
            overflow-x: hidden;
        }}
        .fondo-animado {{
            position: fixed;
            inset: 0;
            pointer-events: none;
            z-index: 0;
            overflow: hidden;
        }}
        .flotante {{
            position: absolute;
            bottom: -40px;
            color: rgba(217, 78, 130, 0.28);
            animation: subirFlotando linear infinite;
            user-select: none;
        }}
        .flotante:nth-child(1) {{ left: 7%; font-size: 1.15rem; animation-duration: 13s; animation-delay: 0s; }}
        .flotante:nth-child(2) {{ left: 20%; font-size: 1.45rem; animation-duration: 16s; animation-delay: 3s; }}
        .flotante:nth-child(3) {{ left: 36%; font-size: 1rem; animation-duration: 12s; animation-delay: 5s; }}
        .flotante:nth-child(4) {{ left: 54%; font-size: 1.35rem; animation-duration: 15s; animation-delay: 2s; }}
        .flotante:nth-child(5) {{ left: 72%; font-size: 1.05rem; animation-duration: 14s; animation-delay: 6s; }}
        .flotante:nth-child(6) {{ left: 88%; font-size: 1.4rem; animation-duration: 17s; animation-delay: 1s; }}
        .flotante:nth-child(7) {{ left: 45%; font-size: 1.1rem; animation-duration: 15s; animation-delay: 4s; }}

        .corazon-toque {{
            position: fixed;
            pointer-events: none;
            z-index: 999;
            font-size: 1.25rem;
            color: #e04f85;
            transform: translate(-50%, -50%);
            animation: brotarCorazon 0.95s ease-out forwards;
            user-select: none;
        }}

        @keyframes brotarCorazon {{
            0% {{
                opacity: 1;
                transform: translate(-50%, -50%) scale(0.6);
            }}
            100% {{
                opacity: 0;
                transform: translate(-50%, -115px) scale(1.35);
            }}
        }}

        @keyframes subirFlotando {{
            0% {{
                transform: translateY(0) translateX(0) rotate(0deg);
                opacity: 0;
            }}
            15% {{
                opacity: 0.88;
            }}
            50% {{
                transform: translateY(-52vh) translateX(15px) rotate(12deg);
            }}
            85% {{
                opacity: 0.72;
            }}
            100% {{
                transform: translateY(-108vh) translateX(-14px) rotate(-10deg);
                opacity: 0;
            }}
        }}

        @keyframes latidoSuave {{
            0%, 100% {{ transform: scale(1) rotate(-3deg); }}
            50% {{ transform: scale(1.15) rotate(4deg); }}
        }}

        .container {{
            position: relative;
            z-index: 1;
            max-width: 580px;
            margin: 0 auto;
        }}
        header {{
            text-align: center;
            padding: 20px 14px 10px 14px;
        }}
        .moño-top {{
            font-size: 2.1rem;
            display: inline-block;
            animation: latidoSuave 2.8s ease-in-out infinite;
            margin-bottom: 6px;
        }}
        .sello {{
            display: block;
            width: fit-content;
            margin: 0 auto 12px auto;
            font-size: 0.74em;
            letter-spacing: 1.8px;
            text-transform: uppercase;
            font-weight: 700;
            color: var(--fresa-oscuro);
            background: rgba(255, 255, 255, 0.9);
            border: 1.5px dashed var(--borde);
            padding: 6px 16px;
            border-radius: 999px;
            box-shadow: 0 6px 16px rgba(217, 78, 130, 0.12);
        }}
        h1 {{
            font-family: 'Cormorant Garamond', Georgia, serif;
            color: var(--fresa-oscuro);
            font-size: 2.9em;
            font-weight: 600;
            margin: 0 0 10px 0;
            line-height: 1.1;
            text-shadow: 0 2px 12px rgba(255, 255, 255, 0.95);
        }}
        .subtitulo {{
            font-family: 'Cormorant Garamond', Georgia, serif;
            font-style: italic;
            color: var(--texto-suave);
            font-size: 1.25em;
            line-height: 1.45;
            margin: 0 auto;
            max-width: 490px;
        }}
        .tabs {{
            display: flex;
            justify-content: center;
            gap: 10px;
            margin: 22px 0 26px 0;
            flex-wrap: wrap;
        }}
        .tab-btn {{
            background: rgba(255, 255, 255, 0.92);
            color: var(--fresa-oscuro);
            border: 1.5px solid var(--borde);
            padding: 10px 18px;
            border-radius: 999px;
            font-size: 0.9em;
            font-weight: 700;
            cursor: pointer;
            transition: all 0.24s ease;
            box-shadow: 0 4px 12px rgba(217, 78, 130, 0.09);
        }}
        .tab-btn:hover {{
            background: #fff;
            transform: translateY(-2px);
        }}
        .tab-btn.active {{
            background: linear-gradient(135deg, #ff7eb3, var(--fresa));
            color: #fff;
            border-color: transparent;
            box-shadow: 0 8px 20px rgba(217, 78, 130, 0.32);
        }}
        .tab-panel {{
            display: none;
        }}
        .tab-panel.active {{
            display: block;
            animation: aparecer 0.4s ease;
        }}
        @keyframes aparecer {{
            from {{ opacity: 0; transform: translateY(10px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}
        .card {{
            background: rgba(255, 252, 254, 0.96);
            border: 2px solid rgba(255, 255, 255, 0.95);
            outline: 1.5px solid var(--borde);
            border-radius: 26px;
            padding: 15px 15px 14px 15px;
            margin-bottom: 24px;
            box-shadow: 0 14px 30px rgba(217, 78, 130, 0.13);
            transition: transform 0.28s ease, box-shadow 0.28s ease;
        }}
        .card:hover {{
            transform: translateY(-4px);
            box-shadow: 0 18px 36px rgba(217, 78, 130, 0.2);
        }}
        .card-top {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 11px;
            padding: 0 4px;
        }}
        .badge {{
            background: var(--chicle);
            color: var(--fresa-oscuro);
            border: 1px solid var(--borde);
            padding: 4px 13px;
            border-radius: 999px;
            font-size: 0.78em;
            font-weight: 700;
        }}
        .corazon-pulso {{
            color: var(--fresa);
            font-size: 1.05em;
            animation: latidoSuave 2.4s ease-in-out infinite;
        }}
        .media-frame {{
            border-radius: 20px;
            overflow: hidden;
            background: #241118;
            box-shadow: 0 8px 20px rgba(158, 39, 86, 0.15);
        }}
        .media-item {{
            width: 100%;
            max-height: 510px;
            object-fit: cover;
            display: block;
            transition: transform 0.4s ease;
        }}
        .card:hover .media-item {{
            transform: scale(1.015);
        }}
        .detalle-amor {{
            margin-top: 11px;
            padding-top: 9px;
            border-top: 1px dashed rgba(217, 78, 130, 0.2);
            text-align: center;
            font-family: 'Cormorant Garamond', Georgia, serif;
            font-style: italic;
            font-size: 1.12em;
            color: var(--texto-suave);
        }}
        .mensaje-vacio {{
            text-align: center;
            color: var(--texto-suave);
            margin: 10px 0;
        }}
        .cta-carta {{
            text-align: center;
            margin: 28px 0 10px 0;
        }}
        .btn-ir-carta {{
            background: linear-gradient(135deg, #ff7eb3, var(--fresa));
            color: #fff;
            border: none;
            padding: 14px 26px;
            border-radius: 999px;
            font-size: 0.95em;
            font-weight: 700;
            cursor: pointer;
            box-shadow: 0 10px 24px rgba(217, 78, 130, 0.32);
            transition: transform 0.2s ease;
        }}
        .btn-ir-carta:hover {{
            transform: translateY(-2px) scale(1.02);
        }}
        .hoja-carta {{
            position: relative;
            background: linear-gradient(180deg, #ffffff 0%, #fff4f9 100%);
            border: 2px solid rgba(255, 255, 255, 0.95);
            outline: 1.5px solid var(--borde);
            border-top: 5px solid var(--fresa);
            border-radius: 26px;
            padding: 32px 24px 28px 24px;
            box-shadow: 0 16px 36px rgba(217, 78, 130, 0.15);
        }}
        .comilla-decorativa {{
            font-family: 'Cormorant Garamond', Georgia, serif;
            font-size: 3.4em;
            line-height: 0.6;
            color: rgba(217, 78, 130, 0.28);
            text-align: center;
            margin-bottom: 10px;
            user-select: none;
        }}
        .hoja-carta h2 {{
            font-family: 'Cormorant Garamond', Georgia, serif;
            color: var(--fresa-oscuro);
            font-size: 2.15em;
            font-weight: 600;
            text-align: center;
            margin: 0 0 8px 0;
            line-height: 1.15;
        }}
        .hoja-sub {{
            font-family: 'Cormorant Garamond', Georgia, serif;
            text-align: center;
            font-style: italic;
            color: var(--texto-suave);
            font-size: 1.18em;
            margin: 0 0 24px 0;
            padding-bottom: 18px;
            border-bottom: 1.5px dashed var(--borde);
        }}
        .hoja-carta p {{
            font-family: 'Cormorant Garamond', Georgia, serif;
            margin: 0 0 16px 0;
            color: var(--texto);
            font-size: 1.25em;
            line-height: 1.62;
            text-align: left;
        }}
        .hoja-carta strong {{
            color: var(--fresa-oscuro);
            font-weight: 600;
        }}
        .cierre-carta {{
            margin-top: 22px;
            padding-top: 16px;
            border-top: 1.5px dashed var(--borde);
            text-align: center;
            font-family: 'Cormorant Garamond', Georgia, serif;
            font-style: italic;
            font-size: 1.25em;
            color: var(--fresa-oscuro);
        }}
        .musica-box {{
            background: rgba(255, 255, 255, 0.94);
            border: 1.5px solid var(--borde);
            border-radius: 22px;
            padding: 14px 18px;
            margin-top: 28px;
            box-shadow: 0 10px 24px rgba(217, 78, 130, 0.13);
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 12px;
        }}
        .musica-info {{
            font-size: 0.9em;
            color: var(--texto-suave);
        }}
        .btn-musica {{
            background: linear-gradient(135deg, #ff7eb3, var(--fresa));
            color: #fff;
            border: none;
            padding: 10px 16px;
            border-radius: 999px;
            font-size: 0.88em;
            font-weight: 700;
            cursor: pointer;
            white-space: nowrap;
        }}
        .btn-musica:hover {{
            background: var(--fresa-oscuro);
        }}
        footer {{
            text-align: center;
            margin-top: 32px;
            font-size: 0.86em;
            color: var(--texto-suave);
        }}
        .btn-arriba {{
            background: transparent;
            border: none;
            color: var(--fresa-oscuro);
            font-size: 0.88em;
            font-weight: 700;
            cursor: pointer;
            margin-top: 8px;
            text-decoration: underline;
        }}
    </style>
</head>
<body>
    <div class="fondo-animado" aria-hidden="true">
        <span class="flotante">♥</span>
        <span class="flotante">🎀</span>
        <span class="flotante">✧</span>
        <span class="flotante">♡</span>
        <span class="flotante">♥</span>
        <span class="flotante">🎀</span>
        <span class="flotante">♥</span>
    </div>

    <div class="container" id="inicio">
        <header>
            <div class="moño-top">🎀</div>
            <div class="sello">Con todo mi corazón · ♥</div>
            <h1>{html.escape(titulo_principal)}</h1>
            <p class="subtitulo">{html.escape(subtitulo)}</p>
        </header>

        <nav class="tabs">
            <button class="tab-btn active" type="button" onclick="cambiarPestana('recuerdos', this)">
                🎀 Nuestros Recuerdos
            </button>
            <button class="tab-btn" type="button" onclick="cambiarPestana('carta', this)">
                💌 Para ti, Shariz
            </button>
        </nav>

        <section id="tab-recuerdos" class="tab-panel active">
            {tarjetas_html}
            <div class="cta-carta">
                <button class="btn-ir-carta" type="button" onclick="abrirCartaDesdeAbajo()">
                    Leer lo que escribí para ti 💌
                </button>
            </div>
        </section>

        <section id="tab-carta" class="tab-panel">
            <article class="hoja-carta">
                <div class="comilla-decorativa">“</div>
                <h2>{html.escape(poema_titulo)}</h2>
                <p class="hoja-sub">{html.escape(poema_subtitulo)}</p>
                {poema_html}
                <div class="cierre-carta">🎀 Te amo con todo mi corazón, Shariz ♥</div>
            </article>
        </section>

        <div class="musica-box">
            <div class="musica-info">
                🎵 <strong>{html.escape(nombre_cancion)}</strong>
            </div>
            <button id="btn-musica" class="btn-musica" type="button">
                ▶ Reproducir
            </button>
            <audio id="audio-fondo" loop autoplay preload="auto">
                <source src="{html.escape(archivo_cancion)}" type="audio/mpeg">
            </audio>
        </div>

        <footer>
            <div>Hecho con cariño, moñitos y sinceridad para ti 🎀 ♥</div>
            <button class="btn-arriba" type="button" onclick="window.scrollTo({{ top: 0, behavior: 'smooth' }})">
                Volver arriba
            </button>
        </footer>
    </div>

    <script>
        function cambiarPestana(nombre, boton) {{
            document.querySelectorAll(".tab-panel").forEach(p => p.classList.remove("active"));
            document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
            document.getElementById("tab-" + nombre).classList.add("active");
            boton.classList.add("active");
        }}

        function abrirCartaDesdeAbajo() {{
            const botones = document.querySelectorAll(".tab-btn");
            cambiarPestana("carta", botones[1]);
            window.scrollTo({{ top: 0, behavior: "smooth" }});
        }}

        function soltarCorazon(x, y) {{
            const simbolos = ["♥", "🎀", "♡", "✧"];
            const el = document.createElement("span");
            el.className = "corazon-toque";
            el.textContent = simbolos[Math.floor(Math.random() * simbolos.length)];
            el.style.left = x + "px";
            el.style.top = y + "px";
            document.body.appendChild(el);
            setTimeout(() => el.remove(), 950);
        }}

        document.addEventListener("click", (e) => {{
            soltarCorazon(e.clientX, e.clientY);
        }});

        document.addEventListener("touchstart", (e) => {{
            if (e.touches && e.touches[0]) {{
                soltarCorazon(e.touches[0].clientX, e.touches[0].clientY);
            }}
        }}, {{ passive: true }});

        const btn = document.getElementById("btn-musica");
        const audio = document.getElementById("audio-fondo");

        function intentarReproducir() {{
            audio.play().then(() => {{
                btn.textContent = "⏸ Pausar";
            }}).catch(() => {{
                const desbloquear = () => {{
                    audio.play().then(() => {{
                        btn.textContent = "⏸ Pausar";
                    }}).catch(() => {{}});
                    document.removeEventListener("click", desbloquear);
                    document.removeEventListener("touchstart", desbloquear);
                }};
                document.addEventListener("click", desbloquear);
                document.addEventListener("touchstart", desbloquear);
            }});
        }}

        window.addEventListener("load", intentarReproducir);

        btn.addEventListener("click", (e) => {{
            e.stopPropagation();
            if (audio.paused) {{
                audio.play().then(() => {{
                    btn.textContent = "⏸ Pausar";
                }});
            }} else {{
                audio.pause();
                btn.textContent = "▶ Reproducir";
            }}
        }});
    </script>
</body>
</html>
"""

# 5. Guardamos el archivo final
with open("index.html", "w", encoding="utf-8") as f:
    f.write(pagina_html)

print(f"¡Listo! Se creó index.html con {total_media} recuerdos únicos ({duplicados_omitidos} duplicados omitidos).")