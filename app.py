import streamlit as st
import random

# Configuración de página
st.set_page_config(
    page_title="Ubuntu: Cartas de Conexión",
    page_icon="🧩",
    layout="wide"
)

# -----------------------------------------------------------------------------
# DICCIONARIO BASE DE PREGUNTAS
# -----------------------------------------------------------------------------
PREGUNTAS_BASE = {
    "PENSAMIENTOS": [
        "En este último tiempo, ¿qué me ha estado dando vueltas constantemente en la cabeza, o me ha quitado un poco el sueño?",
        "Si no necesitara un sueldo, ¿a qué dedicaría mi tiempo?",
        "Si tuviera que definir esta etapa de mi vida en tres palabras, ¿cuáles serían y por qué?",
        "¿Hay algo que tendría que 'soltar' para ser más feliz en el presente?",
        "Si me quedaran pocos años de vida, ¿qué cosas haría diferente a partir de este momento?",
        "¿En qué área de mi vida quisiera desarrollarme más? ¿Por qué?",
        "¿Qué quisiera hacer de manera diferente en mi vida y qué me aportaría hacerlo?",
        "¿Considero que tengo algún propósito de vida en este momento? ¿Siento que estoy viviendo de acuerdo a él?",
        "¿Con qué piedra tropiezo constantemente?",
        "¿Cómo me imagino en 5 años más? Considera las diferentes áreas de tu vida.",
        "¿Cuál ha sido mi mayor cambio personal en el último tiempo?",
        "Si tuviera una máquina para volver el tiempo atrás, ¿cambiaría algo de mi historia? ¿Por qué?",
        "¿Cuáles son los tres sueños que me gustaría cumplir, aunque parezcan fantasía o muy lejanos?",
        "¿Qué importancia tiene en mi vida la dimensión espiritual? ¿La cultivo de alguna manera?",
        "¿Cuáles son actualmente las 3 principales causas de mis mejores sonrisas? Cuenta un poco sobre ellas."
    ],
    "CONEXIONES": [
        "¿Quién es la persona que más ha influido en mi modo de ver la vida? ¿Por qué?",
        "¿Qué cualidad de algún familiar me gustaría tener? ¿Por qué?",
        "¿Qué considero que valoran más de mí mis seres queridos?",
        "¿Quiénes considero que son luz para mí en este momento de mi vida?",
        "¿Cuáles son las tres características que más valoro en un amigo/a? ¿Por qué?",
        "¿A qué relación quisiera dedicarle más tiempo en este momento de mi vida? Cuenta un poco por qué.",
        "¿Qué es lo más significativo que he hecho por alguien?",
        "¿Qué es lo que más me llama la atención en una persona? (Atractivo exterior e interior)",
        "¿Cuál ha sido la aventura que más he disfrutado con amigos/as? Cuenta cómo fue.",
        "¿Cuál es la primera impresión que creo que la gente saca de mí? ¿Qué de eso no es cierto?",
        "¿Cuál creo que es la mejor manera para solucionar una diferencia con alguien?",
        "¿Hay algo que sería incapaz de perdonar? ¿Qué y por qué?",
        "Tres características y/o costumbres de mi familia de origen que me gustan y que quisiera mantener. Una que no me gusta y que quisiera mejorar es...",
        "¿Siento que tenga alguna conversación pendiente con alguien? ¿Qué podría hacer para tenerla?",
        "¿A qué persona de mi vida admiro mucho y por qué?"
    ],
    "EMOCIONES": [
        "¿Cuáles son mis mayores miedos en la vida?",
        "¿Qué me ayuda a encontrar la calma en esos momentos en los que la pierdo?",
        "¿Qué recuerdos me hacen sonreír instantáneamente cuando vienen a mi mente?",
        "¿De qué temas me resulta incómodo hablar?",
        "¿Cuál fue mi mayor alegría y mi mayor tristeza esta semana?",
        "¿Hay alguna emoción con la que me cueste más lidiar, o que no me resulte fácil gestionar?",
        "Cuando estoy triste, algo que me ayuda es... Y, ¿de qué manera me gusta ser acompañado/a en esos momentos?",
        "¿De qué me siento cansado/a en este momento de mi vida?",
        "¿Cuál es esa situación, persona o pensamiento con la que me pongo particularmente nervioso/a?",
        "¿Qué es eso que me emociona y me mueve tanto por dentro, que incluso a veces me saca algunas lágrimas?",
        "¿Cuáles son esas cosas que más alegran mi corazón? ¿Cuando estoy así de contento/a, qué hago?",
        "¿Qué es eso en la vida con lo que me enojo particularmente? ¿Qué pienso, qué digo y qué hago cuando estoy enojado/a?",
        "¿Qué fue lo último que hizo que se me escaparan unas lágrimas? ¿Hace cuánto tiempo fue?",
        "¿Qué he identificado que te hace muy feliz? ¿Cómo me doy cuenta de que estás feliz? Y, ¿qué he identificado que te pone triste? ¿Cómo me doy cuenta de que estás triste?"
    ],
    "RECUERDOS": [
        "¿Cómo describiría mi etapa escolar?",
        "¿Qué características de mi 'yo' de niño/a se mantienen hoy?",
        "¿Cuál fue esa moda o estilo que seguí, que hoy considero vergonzoso?",
        "¿Cuál ha sido el momento más feliz de mi vida?",
        "¿Hay algo que quisiera repetir y/o que nunca volvería a hacer en la vida?",
        "¿Cuál ha sido mi mayor vergüenza o 'chascarro' en la vida?",
        "¿Cuáles fueron los hitos más importantes de mi niñez?",
        "¿Cuáles fueron los hitos más importantes de mi juventud?",
        "¿Cuáles son esas historias de mi vida, que le quisiera 'contar a mis nietos/as'?",
        "Puedo echar a volar mi curiosidad, ¿qué me gustaría que me cuentes de tu historia?",
        "¿Cuáles eran mis juegos favoritos de niño/a? ¿Considero que tienen algo que ver conmigo hoy?"
    ],
    "GENERAL": [
        "Si pudiera ser del sexo opuesto por un día, ¿qué haría?",
        "¿Qué es lo más raro/paranormal que me ha pasado en la vida?",
        "¿Cómo sería un fin de semana 'redondito/ideal' para mí, en este momento de mi vida?",
        "Si tuviera que dar una charla TED que va a escuchar todo el mundo, ¿sobre qué tema hablaría y por qué?",
        "Si pudiera tener un superpoder, ¿cuál elegiría? Explica por qué, y qué harías con él.",
        "Si me reencarnara en un objeto, ¿cuál definitivamente no me gustaría ser?",
        "Si mañana despierto atrevido/a y dispuesto/a a todo, ¿qué locura me lanzaría a hacer?",
        "Si pudiera cambiar la época en la que nací, ¿por cuál sería? ¿Qué me gustaría vivir ahí?",
        "Si pudiera vivir dentro de una película por un día, ¿cuál sería? ¿Qué me gustaría vivir ahí?",
        "¿Con qué animal me siento identificado/a? ¿Por qué?",
        "Si tuviera que elegir uno de mis cinco sentidos, ¿cuál sería y por qué?",
        "Si en este momento me pudiera hacer un 'autoregalo' (no necesariamente material), ¿cuál sería y por qué?",
        "¿Qué es lo más loco que he hecho en mi vida?",
        "Si pudiera ser un/a famoso/a durante un día, ¿quién sería y qué haría?"
    ],
    "NOSOTROS": [
        "¿Qué creo que fue lo que te enamoró de mí cuando nos conocimos? ¿Qué creo que es lo que te enamora hoy?",
        "¿En qué he cambiado desde que estamos en pareja?",
        "¿Cuáles son mis rituales/hábitos de pareja?",
        "¿Con qué detalles y expresiones tuyas me siento amado/a?",
        "¿Qué tan importante es para mí el sexo dentro de la relación? ¿Hay algo nuevo que quisiera que sea parte de nuestra intimidad?",
        "¿Cuán importante es para mí el contacto físico dentro de la relación?",
        "Si fuéramos a empezar un negocio juntos, ¿de qué me gustaría que fuera?",
        "¿Qué me gustaría hacer este año contigo, que no hayamos hecho antes?",
        "¿Cuáles son las tres principales fortalezas y oportunidades de mejora que creo que tenemos como pareja?",
        "Un momento en el que me sentí especialmente conectado/a contigo fue...",
        "¿Qué has traído a mi vida que no estaría sin ti?",
        "¿De qué otras formas yo te demuestro cariño? (Actitudes, detalles, etc.)",
        "¿En qué momento estuve especialmente orgulloso/a de ti?",
        "¿Qué fantasía quisiera cumplir contigo?",
        "¿Qué es lo que más disfruto de nuestra vida sexual?",
        "Algo que me gusta y admiro de tu familia es...",
        "Cuando pienso en nosotros, algo que siempre me hace sonreír es...",
        "El día más alegre que he vivido a tu lado fue...",
        "Si tuviéramos que dar una charla, ¿sobre qué hablaríamos? ¿Qué es eso en lo que somos especialmente buenos juntos?",
        "Algo que admiro mucho de ti es... Y eso me hace ser mejor persona porque...",
        "Un sueño que me gustaría cumplir contigo es...",
        "¿Qué proyecto me entusiasma más de los que tenemos como pareja?",
        "Del 1 al 10, ¿cómo considero que está nuestra comunicación? ¿Qué creo que podemos hacer para que esté aún mejor?",
        "¿Cuáles considero que son las tres cosas más importantes que tenemos en común?",
        "¿Cuál considero que ha sido la etapa de mayor aprendizaje de mi vida? ¿Qué fue lo más valioso que aprendí?",
        "La situación más divertida que recuerdo haber vivido contigo es...",
        "Algo que me encantaría poder hacer más seguido contigo es...",
        "Cuando estoy triste, algo que me ayuda es... Y, ¿de qué manera me gusta ser acompañado/a en esos momentos?",
        "¿Cómo te describo con otras personas?",
        "Las 5 cosas que más disfruto hacer contigo son...",
        "¿Qué es lo que más disfruto de este momento que estamos viviendo como pareja?",
        "¿Cuál es para mí el top 5 de los mejores momentos de nuestra relación?"
    ]
}

ESTILOS_CATEGORIA = {
    "PENSAMIENTOS": {"bg": "#b4bd5c", "text": "#305727"},
    "CONEXIONES":  {"bg": "#93C5FD", "text": "#1E3A8A"},
    "EMOCIONES":   {"bg": "#FCA5A5", "text": "#7F1D1D"},
    "RECUERDOS":   {"bg": "#D8B4FE", "text": "#581C87"},
    "GENERAL":     {"bg": "#FDE68A", "text": "#78350F"},
    "NOSOTROS":    {"bg": "#FBCFE8", "text": "#831843"}
}

# -----------------------------------------------------------------------------
# ESTILOS CSS PERSONALIZADOS
# -----------------------------------------------------------------------------
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Comfortaa:wght@700;800&family=Patrick+Hand&family=Caveat:wght@600;700&display=swap');
    @import url('https://fonts.cdnfonts.com/css/bryndan-write');

    .stApp {
        background: linear-gradient(135deg, #b4b86a 0%, #12cdb0 100%) !important;
        background-attachment: fixed !important;
        color: #1E293B;
    }

    h1, h2, h3, p {
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif !important;
    }

    h1, h2, h3 {
        color: #1E293B !important;
        text-align: center;
        font-weight: 700 !important;
    }

    /* BOTONES DE CATEGORÍA */
    div.stButton > button {
        width: 100% !important;
        height: 70px !important;
        border-radius: 50px !important;
        border: 3px solid #000000 !important;
        box-shadow: 4px 5px 0px #000000 !important;
        transition: all 0.2s ease !important;
        white-space: nowrap !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        margin: 0 auto !important;
    }

    div.stButton > button,
    div.stButton > button *,
    div.stButton > button p {
        font-family: 'Comfortaa', cursive, sans-serif !important;
        font-size: 17px !important;
        font-weight: 800 !important;
        letter-spacing: 1px !important;
        text-transform: uppercase;
    }

    .st-key-btn_PENSAMIENTOS button { background-color: #b4bd5c !important; color: #23431d !important; }
    .st-key-btn_CONEXIONES button { background-color: #93C5FD !important; color: #1E3A8A !important; }
    .st-key-btn_EMOCIONES button { background-color: #FCA5A5 !important; color: #7F1D1D !important; }
    .st-key-btn_RECUERDOS button { background-color: #D8B4FE !important; color: #581C87 !important; }
    .st-key-btn_GENERAL button { background-color: #FDE68A !important; color: #78350F !important; }
    .st-key-btn_NOSOTROS button { background-color: #FBCFE8 !important; color: #831843 !important; }

    div.stButton > button:hover {
        transform: translate(-1px, -1px) !important;
        box-shadow: 6px 7px 0px #000000 !important;
        filter: brightness(1.03) !important;
    }

    div.stButton > button:active {
        transform: translate(3px, 3px) !important;
        box-shadow: 1px 2px 0px #000000 !important;
    }

    .carta-box {
        padding: 35px 25px;
        border-radius: 24px;
        margin-top: 20px;
        text-align: center;
        box-shadow: 0 12px 30px rgba(0, 0, 0, 0.25);
        border: 3px solid #000000;
        max-width: 850px;
        margin-left: auto;
        margin-right: auto;
    }

    .pregunta-texto {
        font-family: 'Bryndan Write', 'Patrick Hand', 'Caveat', cursive, sans-serif !important;
        font-size: 28px !important;
        font-weight: 500;
        line-height: 1.4;
    }

    .turno-badge {
        background: #12cdb0;
        color: #000000;
        padding: 8px 22px;
        border-radius: 30px;
        font-weight: 800;
        font-size: 17px;
        border: 3px solid #000000;
        box-shadow: 3px 4px 0px #000000;
        display: inline-block;
        margin-top: 5px;
    }
    </style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# ESTADO LOCAL DE LA PARTIDA (2 JUGADORES EN EL MISMO EQUIPO)
# -----------------------------------------------------------------------------
if "mazos" not in st.session_state:
    st.session_state.mazos = {cat: list(preg) for cat, preg in PREGUNTAS_BASE.items()}
if "carta_actual" not in st.session_state:
    st.session_state.carta_actual = None
if "turno" not in st.session_state:
    st.session_state.turno = "jugador1"
if "nombre_j1" not in st.session_state:
    st.session_state.nombre_j1 = "Jugador 1"
if "nombre_j2" not in st.session_state:
    st.session_state.nombre_j2 = "Jugador 2"

def sacar_carta(cat):
    if len(st.session_state.mazos[cat]) > 0:
        quien = st.session_state.nombre_j1 if st.session_state.turno == "jugador1" else st.session_state.nombre_j2
        pregunta = random.choice(st.session_state.mazos[cat])
        st.session_state.mazos[cat].remove(pregunta)

        st.session_state.carta_actual = {
            "categoria": cat,
            "pregunta": pregunta,
            "jugador": quien
        }

        # Cambia automáticamente el turno entre Jugador 1 y Jugador 2
        st.session_state.turno = "jugador2" if st.session_state.turno == "jugador1" else "jugador1"

def reiniciar_partida():
    st.session_state.mazos = {cat: list(preg) for cat, preg in PREGUNTAS_BASE.items()}
    st.session_state.carta_actual = None
    st.session_state.turno = "jugador1"

# -----------------------------------------------------------------------------
# BARRA LATERAL: NOMBRES Y REINICIO
# -----------------------------------------------------------------------------
st.sidebar.title("⚙️ Jugadores y Partida")
st.session_state.nombre_j1 = st.sidebar.text_input("Nombre Jugador 1:", value=st.session_state.nombre_j1).strip() or "Jugador 1"
st.session_state.nombre_j2 = st.sidebar.text_input("Nombre Jugador 2:", value=st.session_state.nombre_j2).strip() or "Jugador 2"

st.sidebar.divider()
if st.sidebar.button("🔄 Reiniciar Mazos"):
    reiniciar_partida()
    st.rerun()

# -----------------------------------------------------------------------------
# INTERFAZ PRINCIPAL
# -----------------------------------------------------------------------------
st.title("🧩 Ubuntu: Cartas de Conexión")

nombre_turno = st.session_state.nombre_j1 if st.session_state.turno == "jugador1" else st.session_state.nombre_j2
color_badge = "#12cdb0" if st.session_state.turno == "jugador1" else "#fde68a"

st.markdown(
    f"<div style='text-align:center;'><span class='turno-badge' style='background:{color_badge};'>🎯 TURNO DE: {nombre_turno.upper()}</span></div>",
    unsafe_allow_html=True
)

st.write("")

# MAZOS DE CARTAS (FILA 1)
c1, c2, c3 = st.columns(3)
fila_1 = [("PENSAMIENTOS", c1), ("CONEXIONES", c2), ("EMOCIONES", c3)]

for cat, col in fila_1:
    cant = len(st.session_state.mazos[cat])
    with col:
        if col.button(f"{cat} ({cant})", key=f"btn_{cat}", disabled=(cant == 0)):
            sacar_carta(cat)
            st.rerun()

st.write("")

# MAZOS DE CARTAS (FILA 2)
c4, c5, c6 = st.columns(3)
fila_2 = [("RECUERDOS", c4), ("GENERAL", c5), ("NOSOTROS", c6)]

for cat, col in fila_2:
    cant = len(st.session_state.mazos[cat])
    with col:
        if col.button(f"{cat} ({cant})", key=f"btn_{cat}", disabled=(cant == 0)):
            sacar_carta(cat)
            st.rerun()

# CARTA DESPLEGADA
if st.session_state.carta_actual:
    cat = st.session_state.carta_actual["categoria"]
    pregunta = st.session_state.carta_actual["pregunta"]
    quien_saco = st.session_state.carta_actual["jugador"]
    estilo = ESTILOS_CATEGORIA[cat]

    st.markdown(f"""
        <div class="carta-box" style="background-color: {estilo['bg']}; color: {estilo['text']};">
            <div style="font-size: 13px; font-weight: 700; opacity: 0.8; margin-bottom: 6px;">
                CARTA DE {quien_saco.upper()} ({cat})
            </div>
            <div class="pregunta-texto">{pregunta}</div>
        </div>
    """, unsafe_allow_html=True)
