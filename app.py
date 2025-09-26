import streamlit as st

st.set_page_config(page_title="Mi Emprendimiento 🌸", page_icon="🌸", layout="centered")

# Bases de datos en memoria
if "materiales" not in st.session_state:
    st.session_state.materiales = {}
if "productos_propios" not in st.session_state:
    st.session_state.productos_propios = {}
if "productos_reventa" not in st.session_state:
    st.session_state.productos_reventa = {}

st.markdown(
    """
    <style>
    body {
        background-color: #ffeef5;
    }
    .stButton>button {
        background-color: #ffb6c1;
        color: white;
        border-radius: 10px;
        font-weight: bold;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("🌸 Mi Emprendimiento 🌸")

menu = st.sidebar.radio("Menú", ["Materiales", "Productos Propios", "Productos Reventa"])

# --- Pantalla de materiales ---
if menu == "Materiales":
    st.header("📦 Materiales")

    nombre = st.text_input("Nombre material")
    costo = st.number_input("Costo unitario", min_value=0.0, format="%.2f")

    if st.button("Agregar material"):
        if nombre and costo > 0:
            st.session_state.materiales[nombre] = costo
            st.success(f"Material '{nombre}' agregado")

    st.subheader("Lista de materiales")
    for mat, cost in st.session_state.materiales.items():
        st.write(f"- {mat}: ${cost:.2f}")

# --- Pantalla de productos propios ---
elif menu == "Productos Propios":
    st.header("👜 Productos Propios")

    nombre_prod = st.text_input("Nombre producto")
    margen = st.number_input("% Ganancia", min_value=0.0, format="%.1f")

    st.subheader("Agregar materiales al producto")
    materiales_usados = {}

    for mat in st.session_state.materiales:
        cantidad = st.number_input(f"{mat} (cantidad)", min_value=0.0, format="%.2f", key=f"{mat}_{nombre_prod}")
        if cantidad > 0:
            materiales_usados[mat] = cantidad

    if st.button("Guardar producto"):
        if nombre_prod and margen >= 0:
            costo_total = sum(st.session_state.materiales[m] * c for m, c in materiales_usados.items())
            venta = costo_total * (1 + margen/100)
            st.session_state.productos_propios[nombre_prod] = (costo_total, venta)
            st.success(f"Producto '{nombre_prod}' guardado")

    st.subheader("Lista de productos")
    for prod, (costo, venta) in st.session_state.productos_propios.items():
        st.write(f"- {prod}: Costo ${costo:.2f} → Venta ${venta:.2f}")

# --- Pantalla de productos reventa ---
elif menu == "Productos Reventa":
    st.header("🛍️ Productos de Reventa")

    nombre_rev = st.text_input("Nombre producto reventa")
    costo_rev = st.number_input("Costo compra", min_value=0.0, format="%.2f")
    margen_rev = st.number_input("% Ganancia", min_value=0.0, format="%.1f")

    if st.button("Guardar reventa"):
        if nombre_rev and costo_rev > 0:
            venta = costo_rev * (1 + margen_rev/100)
            st.session_state.productos_reventa[nombre_rev] = (costo_rev, venta)
            st.success(f"Producto de reventa '{nombre_rev}' guardado")

    st.subheader("Lista de reventas")
    for prod, (costo, venta) in st.session_state.productos_reventa.items():
        st.write(f"- {prod}: Costo ${costo:.2f} → Venta ${venta:.2f}")
