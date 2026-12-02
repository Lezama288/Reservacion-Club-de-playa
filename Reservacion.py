import streamlit as st
import pandas as pd

# Configuración de la página
st.set_page_config(page_title="Reserva de Toldos", page_icon="🏖️", layout="wide")

# Inicializar el estado de la sesión para guardar las reservas (40 toldos en total)
if "toldos" not in st.session_state:
    st.session_state.toldos = {}
    # Toldos 1 al 25: Zona Playa / Piscina
    for i in range(1, 26):
        st.session_state.toldos[i] = {
            "zona": "Playa / Piscina",
            "estado": "Disponible",
            "nombre": "",
            "personas": 0,
        }
    # Toldos 26 al 40: Zona Restaurante (15 puestos adicionales)
    for i in range(26, 41):
        st.session_state.toldos[i] = {
            "zona": "Área Restaurante",
            "estado": "Disponible",
            "nombre": "",
            "personas": 0,
        }

if "seleccionado" not in st.session_state:
    st.session_state.seleccionado = None

# Título y leyenda
st.title("🏖️ Sistema de Reserva de Toldos")
st.markdown("Seleccione un toldo disponible en el mapa (Capacidad máxima: **4 personas por toldo**).")

col_leyenda1, col_leyenda2, col_leyenda3 = st.columns(3)
col_leyenda1.markdown("🟢 **Disponible**")
col_leyenda2.markdown("🟡 **Seleccionado**")
col_leyenda3.markdown("🔴 **Ocupado**")

st.divider()

# Función auxiliar para renderizar cada botón de toldo
def renderizar_boton_toldo(num_toldo):
    info = st.session_state.toldos[num_toldo]

    if info["estado"] == "Ocupado":
        etiqueta = f"🔴 Toldo {num_toldo}\n({info['personas']}/4 pers.)"
        deshabilitado = True
        tipo_boton = "secondary"
    elif st.session_state.seleccionado == num_toldo:
        etiqueta = f"🟡 Toldo {num_toldo}\n[Seleccionado]"
        deshabilitado = False
        tipo_boton = "primary"
    else:
        etiqueta = f"🟢 Toldo {num_toldo}\n(Libre)"
        deshabilitado = False
        tipo_boton = "secondary"

    if st.button(
        etiqueta,
        key=f"btn_{num_toldo}",
        disabled=deshabilitado,
        use_container_width=True,
        type=tipo_boton,
    ):
        st.session_state.seleccionado = num_toldo
        st.rerun()

# Layout principal: Mapa a la izquierda, Panel de reserva a la derecha
col_mapa, col_form = st.columns([2.3, 1], gap="large")

with col_mapa:
    # --- SECCIÓN 1: FRENTE AL MAR / PISCINA (Toldos 1 al 25 en filas de 6) ---
    st.markdown(
        """
        <div style='background-color: #0077b6; color: white; text-align: center; 
        padding: 10px; border-radius: 8px; margin-bottom: 20px; font-weight: bold; letter-spacing: 2px;'>
            🌊 FRENTE AL MAR / PISCINA (Toldos 1 - 25) 🌊
        </div>
        """,
        unsafe_allow_html=True,
    )

    toldos_playa = list(range(1, 26))
    cols_por_fila_playa = 6

    for i in range(0, len(toldos_playa), cols_por_fila_playa):
        fila_actual = toldos_playa[i : i + cols_por_fila_playa]
        cols = st.columns(cols_por_fila_playa)
        for idx, num_toldo in enumerate(fila_actual):
            with cols[idx]:
                renderizar_boton_toldo(num_toldo)

    st.write("")
    st.divider()

    # --- SECCIÓN 2: ÁREA DEL RESTAURANTE (15 puestos: Toldos 26 al 40) ---
    st.markdown(
        """
        <div style='background-color: #d97706; color: white; text-align: center; 
        padding: 10px; border-radius: 8px; margin-bottom: 20px; font-weight: bold; letter-spacing: 2px;'>
            🍽️ ÁREA DEL RESTAURANTE (Toldos 26 - 40) 🍽️
        </div>
        """,
        unsafe_allow_html=True,
    )

    toldos_restaurante = list(range(26, 41))
    cols_por_fila_rest = 5  # 3 filas de 5 puestos = 15 puestos

    for i in range(0, len(toldos_restaurante), cols_por_fila_rest):
        fila_actual = toldos_restaurante[i : i + cols_por_fila_rest]
        cols = st.columns(cols_por_fila_rest)
        for idx, num_toldo in enumerate(fila_actual):
            with cols[idx]:
                renderizar_boton_toldo(num_toldo)

with col_form:
    st.subheader("📋 Detalles de la Reserva")

    if st.session_state.seleccionado is not None:
        num = st.session_state.seleccionado
        zona_actual = st.session_state.toldos[num]["zona"]
        st.info(f"Ha seleccionado el **Toldo #{num}**\n\nUbicación: **{zona_actual}**")

        with st.form("form_reserva"):
            nombre = st.text_input("Nombre del titular:")
            personas = st.number_input(
                "Cantidad de personas (Máx. 4):",
                min_value=1,
                max_value=4,
                value=2,
                step=1,
            )
            confirmar = st.form_submit_button("✅ Confirmar Reserva", use_container_width=True)

            if confirmar:
                if nombre.strip() == "":
                    st.error("Por favor, ingrese el nombre del titular.")
                else:
                    st.session_state.toldos[num]["estado"] = "Ocupado"
                    st.session_state.toldos[num]["nombre"] = nombre.strip()
                    st.session_state.toldos[num]["personas"] = personas
                    st.session_state.seleccionado = None
                    st.success(f"¡Toldo #{num} reservado con éxito!")
                    st.rerun()

        if st.button("❌ Cancelar selección", use_container_width=True):
            st.session_state.seleccionado = None
            st.rerun()
    else:
        st.write("👈 Haga clic en un toldo verde del mapa para iniciar una reserva.")

    st.divider()

    # Resumen de ocupación general y por zona
    ocupados_total = sum(1 for t in st.session_state.toldos.values() if t["estado"] == "Ocupado")
    ocupados_playa = sum(
        1 for k, t in st.session_state.toldos.items() if k <= 25 and t["estado"] == "Ocupado"
    )
    ocupados_rest = sum(
        1 for k, t in st.session_state.toldos.items() if k > 25 and t["estado"] == "Ocupado"
    )
    total_personas = sum(t["personas"] for t in st.session_state.toldos.values())

    st.metric("Ocupación Total", f"{ocupados_total} / 40 Toldos")
    col_m1, col_m2 = st.columns(2)
    col_m1.metric("Playa/Piscina", f"{ocupados_playa} / 25")
    col_m2.metric("Restaurante", f"{ocupados_rest} / 15")
    st.metric("Total de Personas", f"{total_personas} / 160")

# Panel inferior para administrar / liberar reservas
st.divider()
with st.expander("⚙️ Administración de Reservas Actuales"):
    reservas_activas = [
        {
            "Toldo": k,
            "Zona": v["zona"],
            "Titular": v["nombre"],
            "Personas": v["personas"],
        }
        for k, v in st.session_state.toldos.items()
        if v["estado"] == "Ocupado"
    ]

    if reservas_activas:
        df = pd.DataFrame(reservas_activas)
        st.dataframe(df, use_container_width=True, hide_index=True)

        col_lib1, col_lib2 = st.columns([2, 1])
        with col_lib1:
            toldo_liberar = st.selectbox(
                "Seleccione un toldo para liberar:",
                options=[r["Toldo"] for r in reservas_activas],
            )
        with col_lib2:
            st.write("")
            st.write("")
            if st.button("🗑️ Liberar Toldo", use_container_width=True):
                st.session_state.toldos[toldo_liberar]["estado"] = "Disponible"
                st.session_state.toldos[toldo_liberar]["nombre"] = ""
                st.session_state.toldos[toldo_liberar]["personas"] = 0
                st.rerun()
    else:
        st.write("No hay toldos reservados en este momento.")
