import streamlit as st
import pandas as pd
from datetime import date

# Configuración de la página
st.set_page_config(
    page_title="Reservaciones Club de Playa Isla Blanca",
    page_icon="🏖️",
    layout="wide",
)

# Usuarios y roles configurados
USUARIOS = {
    "guestservice": {"password": "123", "rol": "admin", "nombre": "Administrador"},
    "recepcion": {"password": "recepcion123", "rol": "solo_anadir", "nombre": "Operador de Registro"},
}

if "usuario_actual" not in st.session_state:
    st.session_state.usuario_actual = None

# Pantalla de inicio de sesión
if st.session_state.usuario_actual is None:
    st.title("🏖️ Reservaciones Club de Playa Isla Blanca")
    st.subheader("Inicio de Sesión")

    with st.form("form_login"):
        usuario_input = st.text_input("Usuario").strip().lower()
        password_input = st.text_input("Contraseña", type="password")
        ingresar = st.form_submit_button("Ingresar", use_container_width=True)

        if ingresar:
            cred = USUARIOS.get(usuario_input)
            if cred and cred["password"] == password_input:
                st.session_state.usuario_actual = {
                    "username": usuario_input,
                    "rol": cred["rol"],
                    "nombre": cred["nombre"],
                }
                st.rerun()
            else:
                st.error("Usuario o contraseña incorrectos.")

    st.caption("Usuarios de prueba: `GuestService` / `123` (control total) y `Recepcion` / `recepcion123` (solo añadir en puestos disponibles).")
    st.stop()

rol_actual = st.session_state.usuario_actual["rol"]
es_admin = rol_actual == "admin"

# Datos iniciales precargados según la planilla de referencia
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

# Barra superior con información de sesión y cierre
col_titulo, col_fecha, col_turno, col_sesion = st.columns([2.0, 1.0, 1.1, 1.1])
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
with col_sesion:
    st.write(f"**Usuario:** {st.session_state.usuario_actual['nombre']}")
    if st.button("Cerrar sesión", use_container_width=True):
        st.session_state.usuario_actual = None
        st.session_state.seleccionado = None
        st.rerun()

col_l1, col_l2, col_l3 = st.columns(3)
col_l1.markdown("🟢 **Disponible (4 puestos)**")
col_l2.markdown("🟡 **Seleccionado**")
col_l3.markdown("🔴 **Ocupado (Hab / Pax / Snack)**")

st.divider()


# Función para renderizar cada puesto (Toldo o Mesa) con estilo planilla
def renderizar_puesto(clave, icono):
    info = st.session_state.ubicaciones[clave]
    es_seleccionado = st.session_state.seleccionado == clave
    tiene_nota = bool(str(info.get("nota", "")).strip())
    icono_nota = " 📝" if tiene_nota else ""

    if es_seleccionado:
        etiqueta = f"🟡 {icono} {clave}{icono_nota}\n[Consultando/Editando...]"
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
            🍽️ ÁREA DEL RESTAURANTE - 4 MESAS (4 Puestos c/u) 🍽️
        </div>
        """,
        unsafe_allow_html=True,
    )

    cols_mesas = st.columns(4)
    for m in range(1, 5):
        with cols_mesas[m - 1]:
            renderizar_puesto(f"Mesa {m}", "🪑")

with col_form:
    st.subheader("📋 Registro de Planilla")

    if st.session_state.seleccionado is not None:
        clave = st.session_state.seleccionado
        datos_actuales = st.session_state.ubicaciones[clave]
        esta_ocupado = datos_actuales["estado"] == "Ocupado"
        puede_guardar = es_admin or (not esta_ocupado)

        st.info(f"Puesto: **{clave}** ({datos_actuales['tipo']}) — Estado: **{datos_actuales['estado']}**")

        if not puede_guardar:
            st.warning(
                "Este puesto ya está ocupado. Su perfil solo permite añadir información en puestos disponibles; "
                "no puede modificar ni liberar registros ya guardados."
            )

        with st.form("form_planilla"):
            hab = st.text_input(
                "Número de Habitación (Hab):",
                value=str(datos_actuales["hab"]),
                placeholder="Ej. 1414",
                disabled=not puede_guardar,
            )
            pax_actual = int(datos_actuales["pax"]) if datos_actuales["pax"] else 2
            pax = st.number_input(
                "Cantidad de Personas (Pax - Máx. 4):",
                min_value=1,
                max_value=4,
                value=pax_actual,
                step=1,
                disabled=not puede_guardar,
            )
            snack = st.selectbox(
                "Control de Snack:",
                options=["Pendiente", "Entregado", "No aplica"],
                index=["Pendiente", "Entregado", "No aplica"].index(
                    datos_actuales["snack"]
                    if datos_actuales["snack"] in ["Pendiente", "Entregado", "No aplica"]
                    else "Pendiente"
                ),
                disabled=not puede_guardar,
            )
            nota = st.text_area(
                "Notas / Observaciones:",
                value=str(datos_actuales.get("nota", "")),
                placeholder="Ej. Cumpleaños, silla adicional, alergia, preferencia...",
                height=80,
                disabled=not puede_guardar,
            )

            guardar = st.form_submit_button(
                "✅ Guardar en Planilla",
                use_container_width=True,
                disabled=not puede_guardar,
            )

            if guardar and puede_guardar:
                if hab.strip() == "":
                    st.error("Debe indicar el número de habitación (Hab).")
                else:
                    st.session_state.ubicaciones[clave]["estado"] = "Ocupado"
                    st.session_state.ubicaciones[clave]["hab"] = hab.strip()
                    st.session_state.ubicaciones[clave]["pax"] = pax
                    st.session_state.ubicaciones[clave]["snack"] = snack
                    st.session_state.ubicaciones[clave]["nota"] = nota.strip()
                    st.session_state.seleccionado = None
                    st.rerun()

        col_acc1, col_acc2 = st.columns(2)
        with col_acc1:
            if esta_ocupado and es_admin:
                if st.button("🗑️ Liberar Puesto", use_container_width=True):
                    st.session_state.ubicaciones[clave]["estado"] = "Disponible"
                    st.session_state.ubicaciones[clave]["hab"] = ""
                    st.session_state.ubicaciones[clave]["pax"] = 0
                    st.session_state.ubicaciones[clave]["snack"] = "Pendiente"
                    st.session_state.ubicaciones[clave]["nota"] = ""
                    st.session_state.seleccionado = None
                    st.rerun()
        with col_acc2:
            if st.button("❌ Cancelar", use_container_width=True):
                st.session_state.seleccionado = None
                st.rerun()
    else:
        st.write("👈 Haga clic sobre cualquier **Toldo** o **Mesa** para consultar o registrar información.")

    st.divider()

    # Métricas de control del turno
    toldos_ocup = sum(
        1
        for v in st.session_state.ubicaciones.values()
        if v["tipo"] == "Toldo" and v["estado"] == "Ocupado"
    )
    mesas_ocup = sum(
        1
        for v in st.session_state.ubicaciones.values()
        if v["tipo"] == "Mesa Restaurante" and v["estado"] == "Ocupado"
    )
    total_pax = sum(int(v["pax"]) for v in st.session_state.ubicaciones.values())
    snacks_pendientes = sum(
        1
        for v in st.session_state.ubicaciones.values()
        if v["estado"] == "Ocupado" and v["snack"] == "Pendiente"
    )

    c1, c2 = st.columns(2)
    c1.metric("Toldos Ocupados", f"{toldos_ocup} / 25")
    c2.metric("Mesas Rest.", f"{mesas_ocup} / 4")

    c3, c4 = st.columns(2)
    c3.metric("Total Pax", f"{total_pax} / 116")
    c4.metric("Snacks Pendientes", snacks_pendientes)

# Tabla resumen y descarga de reporte del turno
st.divider()
with st.expander("📊 Ver Reporte Consolidado del Turno y Exportar"):
    registros = [
        {
            "Fecha": fecha_reserva.strftime("%d/%m/%Y"),
            "Turno": turno_reserva,
            "Ubicación": k,
            "Área": v["tipo"],
            "Hab": v["hab"],
            "Pax": v["pax"],
            "Snack": v["snack"],
            "Notas": v.get("nota", ""),
        }
        for k, v in st.session_state.ubicaciones.items()
        if v["estado"] == "Ocupado"
    ]

    if registros:
        df_reporte = pd.DataFrame(registros)
        st.dataframe(df_reporte, use_container_width=True, hide_index=True)

        csv = df_reporte.to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            label="📥 Descargar Planilla en CSV (Excel)",
            data=csv,
            file_name=f"Planilla_Isla_Blanca_{fecha_reserva}.csv",
            mime="text/csv",
        )
    else:
        st.write("No hay ocupaciones registradas en este turno.")
