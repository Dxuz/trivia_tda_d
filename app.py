import streamlit as st
import random
from pathlib import Path

# --- 1. CONFIGURACIÓN ---
st.set_page_config(page_title="Trivia Telecom", page_icon="📡", layout="centered")

# --- 2. GESTIÓN DE SONIDOS ---
@st.cache_data
def cargar_audio(nombre_archivo: str) -> bytes:
    """Carga el audio usando rutas absolutas para evitar errores de directorio."""
    ruta_base = Path(__file__).parent
    ruta_archivo = ruta_base / nombre_archivo
    try:
        if ruta_archivo.exists():
            with open(ruta_archivo, "rb") as f:
                return f.read()
    except Exception:
        return None
    return None

def reproducir(archivo: str):
    """Reproduce el audio en la interfaz."""
    audio_bytes = cargar_audio(archivo)
    if audio_bytes:
        st.audio(audio_bytes, format="audio/wav")

# --- 3. BASE DE DATOS DE PREGUNTAS ---
PREGUNTAS = [
    {"pregunta": "¿Qué significa TDM en telecomunicaciones?", "opciones": ["Time Division Multiplexing", "Total Data Mode", "Transfer Data Method", "Time Digital Machine"], "correcta": 0, "explicacion": "TDM divide el tiempo del canal para múltiples señales."},
    {"pregunta": "¿Qué protocolo se usa para transferir páginas web?", "opciones": ["HTTP", "FTP", "SMTP", "SNMP"], "correcta": 0, "explicacion": "HTTP permite la comunicación entre navegador y servidor web."},
    {"pregunta": "¿Cuál es la unidad de frecuencia?", "opciones": ["Hertz", "Volt", "Watt", "Ampere"], "correcta": 0, "explicacion": "La frecuencia se mide en Hertz (Hz)."},
    {"pregunta": "¿Qué dispositivo enruta paquetes en una red?", "opciones": ["Router", "Switch", "Hub", "Repeater"], "correcta": 0, "explicacion": "El router decide la ruta de los paquetes entre redes."},
    {"pregunta": "¿Qué significa IP?", "opciones": ["Internet Protocol", "Internal Program", "Input Port", "Internet Process"], "correcta": 0, "explicacion": "IP identifica dispositivos en redes."},
    {"pregunta": "¿Qué significa OSI?", "opciones": ["Open Systems Interconnection", "Open Signal Interface", "Operating System Internet", "Optical Signal Interface"], "correcta": 0, "explicacion": "OSI es un modelo de referencia de redes."},
    {"pregunta": "¿Cuál capa del modelo OSI enruta paquetes?", "opciones": ["Red", "Transporte", "Sesión", "Física"], "correcta": 0, "explicacion": "La capa de red se encarga del enrutamiento."},
    {"pregunta": "¿Qué medio transmite datos usando luz?", "opciones": ["Fibra óptica", "Cable coaxial", "Par trenzado", "Radio"], "correcta": 0, "explicacion": "La fibra usa pulsos de luz."},
    {"pregunta": "¿Qué protocolo envía correos?", "opciones": ["SMTP", "HTTP", "FTP", "POP"], "correcta": 0, "explicacion": "SMTP envía correos electrónicos."},
    {"pregunta": "¿Qué protocolo recibe correos?", "opciones": ["POP3", "FTP", "HTTP", "SSH"], "correcta": 0, "explicacion": "POP3 descarga correos desde el servidor."},
    {"pregunta": "¿Qué es ancho de banda?", "opciones": ["Capacidad de transmisión", "Frecuencia", "Voltaje", "Energía"], "correcta": 0, "explicacion": "El ancho de banda mide cuántos datos se transmiten."},
    {"pregunta": "¿Qué red cubre área local?", "opciones": ["LAN", "WAN", "MAN", "PAN"], "correcta": 0, "explicacion": "LAN es red local."},
    {"pregunta": "¿Qué red cubre grandes distancias?", "opciones": ["WAN", "LAN", "PAN", "SAN"], "correcta": 0, "explicacion": "WAN conecta ciudades o países."},
    {"pregunta": "¿Qué tecnología usa ondas de radio para internet?", "opciones": ["WiFi", "Ethernet", "DSL", "Cable"], "correcta": 0, "explicacion": "WiFi transmite datos por radio."}
]

# --- 4. ESTADOS DE SESIÓN ---
if "indice" not in st.session_state: st.session_state.indice = 0
if "puntos" not in st.session_state: st.session_state.puntos = 0
if "vidas" not in st.session_state: st.session_state.vidas = 3
if "inicio" not in st.session_state: st.session_state.inicio = False
if "preguntas_mezcladas" not in st.session_state: st.session_state.preguntas_mezcladas = PREGUNTAS.copy()

# --- 5. PANTALLA INICIAL ---
if not st.session_state.inicio:
    st.title("📡 Trivia Telecomunicaciones")
    st.write("Responde sin prisas. Tienes 3 vidas.")
    
    if st.button("🚀 Iniciar juego"):
        reproducir("sonidos/inicio.wav")
        random.shuffle(st.session_state.preguntas_mezcladas)
        st.session_state.inicio = True
        st.session_state.indice = 0
        st.session_state.puntos = 0
        st.session_state.vidas = 3
        st.rerun()
    st.stop()

# --- 6. PANTALLA DE JUEGO ---
st.title("📡 Trivia Telecom")

# HUD
col1, col2 = st.columns(2)
col1.metric("⭐ Puntos", st.session_state.puntos)
col2.metric("❤️ Vidas", st.session_state.vidas)

# Comprobar si terminó el juego o se acabaron las vidas
if st.session_state.indice >= len(st.session_state.preguntas_mezcladas) or st.session_state.vidas <= 0:
    if st.session_state.vidas <= 0:
        st.error("☠️ GAME OVER")
    else:
        st.success("🎉 ¡Trivia completada!")
    
    st.write(f"### Puntaje final: {st.session_state.puntos}")
    if st.button("🔄 Reiniciar"):
        st.session_state.inicio = False
        st.rerun()
    st.stop()

# Mostrar Pregunta Actual
q = st.session_state.preguntas_mezcladas[st.session_state.indice]
st.info(f"Pregunta {st.session_state.indice + 1} de {len(PREGUNTAS)}")
st.markdown(f"### {q['pregunta']}")

# Opciones de respuesta
for i, op in enumerate(q["opciones"]):
    if st.button(op, key=f"btn_{st.session_state.indice}_{i}", use_container_width=True):
        # Lógica de validación
        if i == q["correcta"]:
            reproducir("sonidos/correcto.wav")
            st.success(f"✅ ¡Correcto! {q['explicacion']}")
            st.session_state.puntos += 1
        else:
            reproducir("sonidos/incorrecto.wav")
            st.error(f"❌ Incorrecto. {q['explicacion']}")
            st.session_state.vidas -= 1
        
        # Pequeña pausa para ver el resultado y pasar a la siguiente
        import time
        time.sleep(2)
        st.session_state.indice += 1
        st.rerun()
