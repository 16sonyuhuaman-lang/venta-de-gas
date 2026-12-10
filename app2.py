
# ==========================================
# VENGAS WEB - SISTEMA DE VENTAS DE GAS
# CAPA DE VISTA / EJECUCION PRINCIPAL
# ==========================================

import streamlit as st
from modelos import Producto
from servicios import db

# ==========================================
# CONFIGURACION DE PAGINA
# ==========================================

st.set_page_config(
    page_title="Vengas Web",
    page_icon="🏪",
    layout="wide",
    initial_sidebar_state="expanded"
)

if "carrito" not in st.session_state:
    st.session_state.carrito = []

# ==========================================
# DISEÑO Y COLORES
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #101827;
    color: #F8FAFC;
}

.main .block-container {
    padding-top: 2rem;
}

[data-testid="stSidebar"] {
    background-color: #17243A;
    border-right: 2px solid #365477;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

h1 {
    color: #60A5FA !important;
    font-weight: 800;
}

h2, h3, h4 {
    color: #93C5FD !important;
}

p, label {
    color: #F8FAFC;
}

[data-testid="stMetric"] {
    background-color: #1E304A;
    border: 1px solid #365477;
    padding: 18px;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    color: #4ADE80 !important;
}

[data-testid="stMetricLabel"] {
    color: #CBD5E1 !important;
}

.stButton > button {
    background-color: #2563EB;
    color: white !important;
    border: 1px solid #3B82F6;
    border-radius: 8px;
    font-weight: bold;
    padding: 8px 18px;
}

.stButton > button:hover {
    background-color: #1D4ED8;
    border: 1px solid #60A5FA;
}

.stTextInput input,
.stNumberInput input,
.stDateInput input,
.stTextArea textarea {
    background-color: #263B5B !important;
    color: white !important;
    border: 1px solid #52749B !important;
}

[data-testid="stDataFrame"] {
    background-color: #1E304A;
    border-radius: 10px;
}

[data-testid="stExpander"] {
    background-color: #1E304A;
    border: 1px solid #365477;
}

hr {
    border-color: #365477;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# FUNCION PARA CONSULTAR PRODUCTOS
# ==========================================

def obtener_productos():
    try:
        respuesta = db.table("productos").select("*").execute()
        return respuesta.data or []
    except Exception as e:
        st.error(f"Error al consultar productos: {e}")
        return []


# ==========================================
# MENU LATERAL
# ==========================================

st.sidebar.title("🏪 VENGAS WEB")
st.sidebar.caption("SISTEMA DE VENTAS DE GAS")
st.sidebar.divider()

opcion = st.sidebar.radio(
    "MENU PRINCIPAL",
    [
        "🏠 Inicio",
        "📦 Balones de Gas",
        "👥 Clientes",
        "🧑‍💼 Repartidores",
        "🛒 Realizar Pedido",
        "🧾 Pedidos y Detalles",
        "💰 Comisiones",
        "📊 Reportes"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Vengas Web - Administración")


# ==========================================
# 1. INICIO
# ==========================================

if opcion == "🏠 Inicio":

    st.title("🏪 Bienvenido a Vengas Web")

    st.subheader("Sistema de gestión y venta de balones de gas")

    productos = obtener_productos()

    total_productos = len(productos)

    total_stock = sum(
        int(p.get("stock") or 0)
        for p in productos
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric("📦 Productos registrados", total_productos)

    with col2:
        st.metric("📊 Unidades en inventario", total_stock)

    st.divider()

    st.subheader("Panel de administración")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("📦 Gestión de balones de gas")

    with col2:
        st.info("👥 Administración de clientes")

    with col3:
        st.info("🚚 Gestión de repartidores")

    st.success("Selecciona una opción del menú lateral para comenzar.")


# ==========================================
# 2. PRODUCTOS E INVENTARIO
# ==========================================

elif opcion == "📦 Balones de Gas":

    st.title("📦 Gestión de Balones de Gas")

    tab1, tab2, tab3 = st.tabs([
        "📋 Ver Inventario",
        "➕ Registrar Producto",
        "✏️ Modificar Nombre"
    ])

    # --------------------------------------
    # VER INVENTARIO
    # --------------------------------------

    with tab1:

        st.subheader("Inventario de productos")

        productos = obtener_productos()

        if productos:

            st.dataframe(
                productos,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No hay productos registrados aún.")

    # --------------------------------------
    # REGISTRAR PRODUCTO
    # --------------------------------------

    with tab2:

        st.subheader("Registrar nuevo producto")

        with st.form("form_producto", clear_on_submit=True):

            id_p = st.text_input("ID Producto (Ej. B001)")

            nom = st.text_input("Nombre del producto")

            cap = st.number_input(
                "Capacidad KG",
                min_value=0.01,
                step=0.50
            )

            pre = st.number_input(
                "Precio S/",
                min_value=0.01,
                step=0.50
            )

            stk = st.number_input(
                "Stock inicial",
                min_value=0,
                step=1
            )

            guardar = st.form_submit_button("💾 Guardar Producto")

            if guardar:

                if not id_p.strip() or not nom.strip():

                    st.warning("Completa el ID y el nombre.")

                else:

                    try:

                        nuevo = Producto(
                            id_p.strip(),
                            nom.strip(),
                            float(cap),
                            float(pre),
                            int(stk)
                        )

                        db.table("productos").insert(
                            nuevo.to_dict()
                        ).execute()

                        st.success(
                            f"Producto '{nom}' guardado correctamente."
                        )

                        st.rerun()

                    except Exception as e:

                        st.error(f"Error al guardar producto: {e}")

    # --------------------------------------
    # MODIFICAR PRODUCTO
    # --------------------------------------

    with tab3:

        st.subheader("Modificar nombre del producto")

        productos = obtener_productos()

        if productos:

            opciones_prod = {
                f"[{p.get('id_prod', 'Sin ID')}] {p.get('nombre', '')}": p
                for p in productos
            }

            elegido = st.selectbox(
                "Selecciona el producto a modificar",
                list(opciones_prod.keys())
            )

            prod_sel = opciones_prod[elegido]

            nuevo_nombre = st.text_input(
                "Nuevo nombre",
                value=prod_sel.get("nombre", "")
            )

            if st.button("Actualizar Nombre"):

                if not nuevo_nombre.strip():

                    st.warning("El nombre no puede estar vacío.")

                else:

                    try:

                        db.table("productos").update({
                            "nombre": nuevo_nombre.strip()
                        }).eq(
                            "id_prod",
                            prod_sel["id_prod"]
                        ).execute()

                        st.success("Nombre actualizado correctamente.")

                        st.rerun()

                    except Exception as e:

                        st.error(f"Error al actualizar: {e}")

        else:

            st.info("No hay productos para modificar.")


# ==========================================
# 3. CLIENTES
# ==========================================

elif opcion == "👥 Clientes":

    st.title("👥 Gestión de Clientes")

    try:

        clientes = db.table("clientes").select("*").execute().data or []

        if clientes:

            st.dataframe(
                clientes,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info("No hay clientes registrados.")

    except Exception as e:

        st.error(f"Error al consultar clientes: {e}")


# ==========================================
# 4. REPARTIDORES
# ==========================================

elif opcion == "🧑‍💼 Repartidores":

    st.title("🧑‍💼 Gestión de Repartidores")

    try:

        repartidores = db.table("repartidores").select("*").execute().data or []

        if repartidores:

            st.dataframe(
                repartidores,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info("No hay repartidores registrados.")

    except Exception as e:

        st.error(f"Error al consultar repartidores: {e}")


# ==========================================
# 5. REALIZAR PEDIDO
# ==========================================

elif opcion == "🛒 Realizar Pedido":

    st.title("🛒 Realizar Pedido")

    st.info(
        "La pantalla de pedidos necesita confirmar "
        "las columnas y relaciones de tu base de datos."
    )


# ==========================================
# 6. PEDIDOS Y DETALLES
# ==========================================

elif opcion == "🧾 Pedidos y Detalles":

    st.title("🧾 Pedidos y Detalles")

    try:

        pedidos = db.table("pedidos").select("*").execute().data or []

        if pedidos:

            st.dataframe(
                pedidos,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info("No hay pedidos registrados.")

    except Exception as e:

        st.error(f"Error al consultar pedidos: {e}")


# ==========================================
# 7. COMISIONES
# ==========================================

elif opcion == "💰 Comisiones":

    st.title("💰 Gestión de Comisiones")

    try:

        comisiones = db.table("comisiones").select("*").execute().data or []

        if comisiones:

            st.dataframe(
                comisiones,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info("No hay comisiones registradas.")

    except Exception as e:

        st.error(f"Error al consultar comisiones: {e}")


# ==========================================
# 8. REPORTES
# ==========================================

elif opcion == "📊 Reportes":

    st.title("📊 Reportes del Sistema")

    productos = obtener_productos()

    total_productos = len(productos)

    total_stock = sum(
        int(p.get("stock") or 0)
        for p in productos
    )

    valor_inventario = sum(
        float(p.get("precio") or 0) *
        int(p.get("stock") or 0)
        for p in productos
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Productos registrados", total_productos)

    with col2:
        st.metric("Unidades disponibles", total_stock)

    with col3:
        st.metric("Valor del inventario", f"S/ {valor_inventario:.2f}")

    st.divider()

    st.subheader("Detalle del inventario")

    if productos:

        st.dataframe(
            productos,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "📥 Descargar reporte CSV",
            data=__import__("csv").DictWriter,
            disabled=True
        ) if False else None

        import csv
        import io

        archivo = io.StringIO()

        columnas = list(productos[0].keys())

        escritor = csv.DictWriter(
            archivo,
            fieldnames=columnas,
            extrasaction="ignore"
        )

        escritor.writeheader()
        escritor.writerows(productos)

        st.download_button(
            "📥 Descargar reporte de inventario",
            data=archivo.getvalue().encode("utf-8-sig"),
            file_name="reporte_inventario.csv",
            mime="text/csv"
        )

    else:

        st.info("No hay productos para generar el reporte.")


# ==========================================
# FIN DEL SISTEMA
# ==========================================
