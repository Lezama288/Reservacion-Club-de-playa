import streamlit as st
import pandas as pd

# Configuración de la página
st.set_page_config(page_title="Reserva de Toldos", page_icon="🏖️", layout="wide")

# Inicializar el estado de la sesión para guardar las reservas
if "toldos" not in st.session_state:
    st.session_state.toldos = {
        i: {"estado": "Disponible", "nombre": "", "personas": 0}
        for i in range(1, 26)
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

# Layout principal: Mapa a la izquierda, Panel de reserva a la derecha
col_mapa, col_form = st.columns([2, 1], gap="large")

with col_mapa:
    # Referencia visual tipo pantalla de cine
    st.markdown(
        """
        <div style='background-color: #0077b6; color: white; text-align: center; 
        padding: 12px; border-radius: 8px; margin-bottom: 25px; font-weight: bold; letter-spacing: 2px;'>
            🌊 FRENTE AL MAR / PISCINA 🌊
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Cuadrícula de 5 filas x 5 columnas (25 toldos)
    filas = 5
    columnas = 5

    for f in range(filas):
        cols = st.columns(columnas)
        for c in range(columnas):
            num_toldo = f * columnas + c + 1
            info = st.session_state.toldos[num_toldo]

            # Definir apariencia del botón según su estado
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

            with cols[c]:
                if st.button(
                    etiqueta,
                    key=f"btn_{num_toldo}",
                    disabled=deshabilitado,
                    use_container_width=True,
                    type=tipo_boton,
                ):
                    st.session_state.seleccionado = num_toldo
                    st.rerun()

with col_form:
    st.subheader("📋 Detalles de la Reserva")

    if st.session_state.seleccionado is not None:
        num = st.session_state.seleccionado
        st.info(f"Ha seleccionado el **Toldo #{num}**")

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
                    st.session_state.toldos[num] = {
                        "estado": "Ocupado",
                        "nombre": nombre.strip(),
                        "personas": personas,
                    }
                    st.session_state.seleccionado = None
                    st.success(f"¡Toldo #{num} reservado con éxito!")
                    st.rerun()

        if st.button("❌ Cancelar selección", use_container_width=True):
            st.session_state.seleccionado = None
            st.rerun()
    else:
        st.write("👈 Haga clic en un toldo verde del mapa para iniciar una reserva.")

    st.divider()

    # Resumen de ocupación
    ocupados = sum(1 for t in st.session_state.toldos.values() if t["estado"] == "Ocupado")
    total_personas = sum(t["personas"] for t in st.session_state.toldos.values())

    st.metric("Toldos Ocupados", f"{ocupados} / 25")
    st.metric("Total de Personas", f"{total_personas} / 100")

# Panel inferior para administrar / liberar reservas
st.divider()
with st.expander("⚙️ Administración de Reservas Actuales"):
    reservas_activas = [
        {
            "Toldo": k,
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
                st.session_state.toldos[toldo_liberar] = {
                    "estado": "Disponible",
                    "nombre": "",
                    "personas": 0,
                }
                st.rerun()
    else:
        st.write("No hay toldos reservados en este momento.")
