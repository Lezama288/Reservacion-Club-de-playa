import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(
    page_title="Reservaciones Club de Playa Isla Blanca",
    page_icon="🏖️",
    layout="wide",
)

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

if "ubicaciones" not in st.session_state:
    st.session_state.ubicaciones = {}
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

# Estilos tipo plano arquitectónico (muros, sombrillas circulares y mesas cuadradas)
st.markdown(
    """
    <style>
        .plano-recinto {
            background-color: #ececec;
            border: 4px solid #111111;
            border-radius: 4px;
            padding: 18px;
            margin-bottom: 14px;
        }
        .titulo-plano {
            font-size: 22px;
            font-weight: 800;
            color: #111111;
            margin-bottom: 12px;
            letter-spacing: 0.5px;
        }
        /* Toldos circulares estilo sombrilla */
        div[data-testid="stButton"] > button.toldo-btn {
            width: 78px !important;
            height: 78px !important;
            border-radius: 50% !important;
            padding: 2px !important;
            margin: 4px auto !important;
            display: flex !important;
            flex-direction: column !important;
            align-items: center !important;
            justify-content: center !important;
            font-size: 11px !important;
            line-height: 1.15 !important;
            border: 2px solid #555555 !important;
            box-shadow: inset 0 0 0 2px rgba(255,255,255,0.45);
        }
        /* Mesas cuadradas estilo restaurante */
        div[data-testid="stButton"] > button.mesa-btn {
            width: 82px !important;
            height: 82px !important;
            border-radius: 6px !important;
            padding: 4px !important;
            margin: 4px auto !important;
            display: flex !important;
            flex-direction: column !important;
            align-items: center !important;
            justify-content: center !important;
            font-size: 11px !important;
            line-height: 1.15 !important;
            border: 2.5px solid #333333 !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# Encabezado superior
col_t, col_f, col_tu = st.columns([2.2, 1, 1.2])
with col_t:
    st.title("🏖️ Reservaciones Club de Playa Isla Blanca")
with col_f:
    fecha_reserva = st.date_input("Fecha:", value=date(2026, 12, 3))
with col_tu:
    turno_reserva = st.selectbox(
        "Turno:",
        ["2:00 pm - 5:00 pm", "10:00 am - 1:45 pm", "10:45 am - 4:00 pm"],
    )

l1, l2, l3 = st.columns(3)
l1.markdown("⚪ **Libre** · 🟢 **Disponible**")
l2.markdown("🟡 **Seleccionado**")
l3.markdown("🔴 **Ocupado (Hab / Pax)**")

st.divider()


def aplicar_forma_boton(clave_widget, clase_css, color_fondo, color_texto):
    st.markdown(
        f"""
        <script>
        (function() {{
            const buttons = window.parent.document.querySelectorAll('button');
            buttons.forEach(btn => {{
                if (btn.innerText && btn.innerText.includes("{clave_widget}")) {{
                    btn.classList.add("{clase_css}");
                    btn.style.backgroundColor = "{color_fondo}";
                    btn.style.color = "{color_texto}";
                }}
            }});
        }})();
        </script>
        """,
        unsafe_allow_html=True,
    )


def renderizar_unidad(clave, etiqueta_corta, es_mesa=False):
    info = st.session_state.ubicaciones[clave]
    es_sel = st.session_state.seleccionado == clave
    nota_mark = "📝" if str(info.get("nota", "")).strip() else ""

    if es_sel:
        texto_btn = f"#{etiqueta_corta}\nSEL {nota_mark}"
        bg, fg = "#facc15", "#111111"
    elif info["estado"] == "Ocupado":
        texto_btn = f"#{etiqueta_corta}\nH:{info['hab']}\n{info['pax']}p {nota_mark}"
        bg, fg = "#ef4444", "#ffffff"
    else:
        texto_btn = f"#{etiqueta_corta}\nLibre {nota_mark}"
        bg, fg = "#f8fafc", "#111111"

    # Etiqueta única invisible en el botón para identificarlo limpiamente
    tag_unico = f"[{clave}]"
    if st.button(f"{texto_btn}\n{tag_unico}", key=f"btn_{clave}", help=f"{clave} - Hab: {info['hab'] or '---'} | Pax: {info['pax']}/4 | Snack: {info['snack']}"):
        st.session_state.seleccionado = clave
        st.rerun()

    # Inyección CSS directa por atributo o posición
    clase = "mesa-btn" if es_mesa else "toldo-btn"
    st.markdown(
        f"""
        <style>
            div.st-key-btn_{clave.replace(" ", "_")} button {{
                width: {"84px" if es_mesa else "78px"} !important;
                height: {"84px" if es_mesa else "78px"} !important;
                border-radius: {"6px" if es_mesa else "50%"} !important;
                background-color: {bg} !important;
                color: {fg} !important;
                border: 2px solid #222222 !important;
                padding: 2px !important;
                font-size: 10.5px !important;
                line-height: 1.15 !important;
                display: flex !important;
                align-items: center !important;
                justify-content: center !important;
                text-align: center !important;
                margin: 3px auto !important;
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )


# Distribución en plano: Toldos a la izquierda, Restaurante a la derecha
col_plano, col_panel = st.columns([2.6, 1], gap="large")

with col_plano:
    col_zona_toldos, col_zona_rest = st.columns([1.65, 1], gap="medium")

    with col_zona_toldos:
        st.markdown(
            """
            <div style="background-color:#e5e5e5; border:4px solid #111111; padding:14px 10px; border-radius:2px;">
                <div style="font-size:24px; font-weight:800; color:#111111; margin-bottom:10px; padding-left:6px;">
                    Toldos
                </div>
            """,
            unsafe_allow_html=True,
        )
        # 5 filas x 5 columnas de toldos circulares
        for fila in range(5):
            cols_t = st.columns(5)
            for col in range(5):
                num_t = col * 5 + fila + 1
                with cols_t[col]:
                    renderizar_unidad(f"Toldo {num_t}", str(num_t), es_mesa=False)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_zona_rest:
        st.markdown(
            """
            <div style="background-color:#e5e5e5; border-top:4px solid #111111; border-right:4px solid #111111; border-bottom:4px solid #111111; padding:14px 12px; min-height:260px;">
                <div style="font-size:20px; font-weight:800; color:#111111; margin-bottom:12px;">
                    Restaurante
                </div>
            """,
            unsafe_allow_html=True,
        )
        # 4 mesas cuadradas de 4 puestos
        m_fila1 = st.columns(2)
        with m_fila1[0]:
            renderizar_unidad("Mesa 1", "M1", es_mesa=True)
        with m_fila1[1]:
            renderizar_unidad("Mesa 2", "M2", es_mesa=True)

        m_fila2 = st.columns(2)
        with m_fila2[0]:
            renderizar_unidad("Mesa 3", "M3", es_mesa=True)
        with m_fila2[1]:
            renderizar_unidad("Mesa 4", "M4", es_mesa=True)

        st.markdown(
            """
                <div style="background-color:#ffffff; border:2px solid #111111; height:85px; margin-top:14px; display:flex; align-items:center; justify-content:center; color:#444; font-size:12px; font-weight:600;">
                    Barra / Cocina
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

with col_panel:
    st.subheader("📋 Detalle del Puesto")

    if st.session_state.seleccionado is not None:
        clave = st.session_state.seleccionado
        datos = st.session_state.ubicaciones[clave]
        st.info(f"**{clave}** ({datos['tipo']})")

        with st.form("form_unidad"):
            hab = st.text_input("Habitación (Hab):", value=str(datos["hab"]), placeholder="Ej. 1414")
            pax_val = int(datos["pax"]) if datos["pax"] else 2
            pax = st.number_input("Personas (Pax - Máx. 4):", min_value=1, max_value=4, value=pax_val, step=1)
            snack = st.selectbox(
                "Snack:",
                ["Pendiente", "Entregado", "No aplica"],
                index=["Pendiente", "Entregado", "No aplica"].index(
                    datos["snack"] if datos["snack"] in ["Pendiente", "Entregado", "No aplica"] else "Pendiente"
                ),
            )
            nota = st.text_area("Notas:", value=str(datos.get("nota", "")), height=75)

            if st.form_submit_button("✅ Guardar", use_container_width=True):
                if hab.strip() == "":
                    st.error("Ingrese el número de habitación.")
                else:
                    st.session_state.ubicaciones[clave].update(
                        {
                            "estado": "Ocupado",
                            "hab": hab.strip(),
                            "pax": pax,
                            "snack": snack,
                            "nota": nota.strip(),
                        }
                    )
                    st.session_state.seleccionado = None
                    st.rerun()

        b1, b2 = st.columns(2)
        with b1:
            if datos["estado"] == "Ocupado" and st.button("🗑️ Liberar", use_container_width=True):
                st.session_state.ubicaciones[clave].update(
                    {"estado": "Disponible", "hab": "", "pax": 0, "snack": "Pendiente", "nota": ""}
                )
                st.session_state.seleccionado = None
                st.rerun()
        with b2:
            if st.button("❌ Cerrar", use_container_width=True):
                st.session_state.seleccionado = None
                st.rerun()
    else:
        st.write("Seleccione un toldo circular o una mesa cuadrada en el plano para editar.")

    st.divider()

    toldos_ocup = sum(
        1 for v in st.session_state.ubicaciones.values() if v["tipo"] == "Toldo" and v["estado"] == "Ocupado"
    )
    mesas_ocup = sum(
        1 for v in st.session_state.ubicaciones.values() if v["tipo"] == "Mesa Restaurante" and v["estado"] == "Ocupado"
    )
    total_pax = sum(int(v["pax"]) for v in st.session_state.ubicaciones.values())
    snacks_pend = sum(
        1 for v in st.session_state.ubicaciones.values() if v["estado"] == "Ocupado" and v["snack"] == "Pendiente"
    )

    m1, m2 = st.columns(2)
    m1.metric("Toldos", f"{toldos_ocup}/25")
    m2.metric("Mesas", f"{mesas_ocup}/4")
    m3, m4 = st.columns(2)
    m3.metric("Total Pax", f"{total_pax}/116")
    m4.metric("Snacks Pend.", snacks_pend)

st.divider()
with st.expander("📊 Reporte del Turno y Exportación CSV"):
    filas_rep = [
        {
            "Fecha": fecha_reserva.strftime("%d/%m/%Y"),
            "Turno": turno_reserva,
            "Puesto": k,
            "Área": v["tipo"],
            "Hab": v["hab"],
            "Pax": v["pax"],
            "Snack": v["snack"],
            "Notas": v.get("nota", ""),
        }
        for k, v in st.session_state.ubicaciones.items()
        if v["estado"] == "Ocupado"
    ]
    if filas_rep:
        df = pd.DataFrame(filas_rep)
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.download_button(
            "📥 Descargar CSV",
            df.to_csv(index=False).encode("utf-8-sig"),
            file_name=f"Planilla_Isla_Blanca_{fecha_reserva}.csv",
            mime="text/csv",
        )
    else:
        st.write("Sin reservas activas en este turno.")
