import streamlit as st
import pandas as pd
from datetime import date

# Configuración de la página
st.set_page_config(
    page_title="Reservaciones Club de Playa Isla Blanca",
    page_icon="🏖️",
    layout="wide",
)

# Datos iniciales precargados según la planilla de la foto (Jueves 03/12/26)
DATOS_INICIALES = {
    1: {"estado": "Ocupado", "hab": "1414", "pax": 2, "snack": "Pendiente", "nota": ""},
    2: {"estado": "Ocupado", "hab": "412", "pax": 3, "snack": "Pendiente", "nota": ""},
    3: {"estado": "Ocupado", "hab": "1314", "pax": 3, "snack": "Pendiente", "nota": ""},
    4: {"estado": "Ocupado", "hab": "1502", "pax": 2, "snack": "Pendiente", "nota": ""},
    5: {"estado": "Ocupado", "hab": "305", "pax": 2, "snack": "Pendiente", "nota": ""},
    6: {"estado": "Ocupado", "hab": "1512", "pax": 2, "snack": "Pendiente", "nota": ""},
    7: {"estado": "Ocupado", "hab": "1310", "pax": 2, "snack": "Pendiente", "nota": ""},
    8: {"estado": "Ocupado", "hab": "1311", "pax": 2, "snack": "Pendiente", "nota": ""},
}

# Inicializar estado de sesión
if "ubicaciones" not in st.session_state:
    st.session_state.ubicaciones = {}
    # 25 Toldos de Playa
    for i in range(1, 26):
        key = f"Toldo {i}"
        if i in DATOS_INICIALES:
            st.session_state.ubicaciones[key] = {
                "tipo": "Toldo",
                "numero": i,
                **DATOS_INICIALES[i],
            }
        else:
            st.session_state.ubicaciones[key] = {
                "tipo": "Toldo",
                "numero": i,
                "estado": "Disponible",
                "hab": "",
                "pax": 0,
                "snack": "Pendiente",
                "nota": "",
            }
    # 4 Mesas de 4 puestos en el Restaurante
    for m in range(1, 5):
        key = f"Mesa {m}"
        st.session_state.ubicaciones[key] = {
            "tipo": "Mesa Restaurante",
            "numero": m,
            "estado": "Disponible",
            "hab": "",
            "pax": 0,
            "snack": "Pendiente",
            "nota": "",
        }

if "seleccionado" not in st.session_state:
    st.session_state.seleccionado = None

# Encabezado tipo planilla Club de Playa Isla Blanca
col_titulo, col_fecha, col_turno = st.columns([2.2, 1, 1.2])
with col_titulo:
    st.title("🏖️ Reservaciones Club de Playa Isla Blanca")
with col_fecha:
    fecha_reserva = st.date_input("Fecha:", value=date(2026, 12, 3))
with col_turno:
    turno_reserva = st.selectbox(
        "Turno:",
        [
            "2:00 pm - 5:00 pm",
            "10:00 am - 1:45 pm",
            "10:45 am - 4:00 pm",
        ],
    )

col_l1, col_l2, col_l3 = st.columns(3)
col_l1.markdown("🟢 **Disponible (4 puestos)**")
col_l2.markdown("🟡 **Seleccionado**")
col_l3.markdown("🔴 **Ocupado (Hab / Pax / Snack)**")

st.divider()

# Función para renderizar cada puesto (Toldo o Mesa) con estilo planilla
def renderizar_puesto(clave, icono):
    info = st.session_state.ubicaciones[clave]
    es_seleccionado = st.session_state.seleccionado == clave
    tiene_nota = bool(info.get("nota", "").strip())
    icono_nota = " 📝" if tiene_nota else ""

    if es_seleccionado:
        etiqueta = f"🟡 {icono} {clave}{icono_nota}\n[Editando...]"
        tipo_btn = "primary"
    elif info["estado"] == "Ocupado":
        snack_tag = "✅" if info["snack"] == "Entregado" else "⏳"
        etiqueta = (
            f"🔴 {icono} {clave}{icono_nota}\n"
            f"Hab: {info['hab']} | Pax: {info['pax']}/4\n"
            f"Snack: {snack_tag} {info['snack']}"
        )
        tipo_btn = "secondary"
    else:
        etiqueta = f"🟢 {icono} {clave}{icono_nota}\nHab: --- | Pax: 0/4\nSnack: ---"
        tipo_btn = "secondary"

    if st.button(
        etiqueta,
        key=f"btn_{clave}",
        use_container_width=True,
        type=tipo_btn,
    ):
        st.session_state.seleccionado = clave
        st.rerun()

# Layout principal: Mapa a la izquierda, Panel de registro/edición a la derecha
col_mapa, col_form = st.columns([2.5, 1], gap="large")

with col_mapa:
    # --- SECCIÓN 1: 25 TOLDOS ---
    st.markdown(
        """
        <div style='background-color: #0077b6; color: white; text-align: center; 
        padding: 10px; border-radius: 8px; margin-bottom: 18px; font-weight: bold; letter-spacing: 2px;'>
            🌊 ÁREA DE PLAYA - 25 TOLDOS (4 Puestos c/u) 🌊
        </div>
        """,
        unsafe_allow_html=True,
    )

    for fila in range(5):
        cols = st.columns(5)
        for col in range(5):
            num_toldo = col * 5 + fila + 1
            with cols[col]:
                renderizar_puesto(f"Toldo {num_toldo}", "⛱️")

    st.write("")
    st.divider()

    # --- SECCIÓN 2: ÁREA DEL RESTAURANTE (4 Mesas de 4 puestos) ---
    st.markdown(
        """
        <div style='background-color: #b45309; color: white; text-align: center; 
        padding: 10px; border-radius: 8px; margin-bottom: 18px; font-weight: bold; letter-spacing: 2px;'>
            🍽️ ÁREA DEL RESTAURANTE -
