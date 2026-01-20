import streamlit as st
import pandas as pd

def calcular_subtotal(nombre_producto, precio_producto, cantidad_producto):
    subtotal=float(precio_producto)*float(cantidad_producto)
    isv = subtotal * 0.15
    total_con_isv = subtotal + isv
    nueva_fila={
        "Producto": nombre_producto,
        "Precio": precio_producto,
        "Cantidad": cantidad_producto,
        "Subtotal": subtotal,
        "ISV (15%)": isv,
        "Total": total_con_isv}
    
    st.session_state.table_data=pd.concat(
        [st.session_state.table_data,
        pd.DataFrame([nueva_fila])],
        ignore_index=True
    )


if "table_data" not in st.session_state:
    st.session_state.table_data = pd.DataFrame(
        columns=["Producto", "Precio", "Cantidad", "Subtotal", "ISV (15%)", "Total"]
    )


st.title("Supermercado El Grandioso")



precios = {
    "Manzana": 12.0,
    "Pera": 16.0,
    "Harina": 12.2,
    "Huevo": 4.12,
    "Refresco Pepsi": 32.0
}


producto_precio = 0.0

producto_nombre = st.selectbox("Seleccione un producto", list(precios.keys()))

producto_precio = precios[producto_nombre]

st.write(f"**Precio:** L. {producto_precio:.2f}")

with st.form("Producto_form"):
      #producto_nombre=st.text_input("Ingrese el nombre del producto")
      #producto_nombre=st.selectbox("Seleccione un producto", list(precios.keys()))
      #if producto_nombre:
        #producto_precio = precios[producto_nombre]
      #st.write(f"**Precio:** L. {producto_precio:.2f}")
      #producto_precio=st.number_input("Ingrese el precio del producto", min_value=0)
      producto_cantidad=st.number_input("Ingrese la cantidad de producto", min_value=1)

      subtotal_button=st.form_submit_button("Comprar producto")



if subtotal_button:
      calcular_subtotal(producto_nombre,producto_precio,producto_cantidad)

st.subheader("🛒 Productos en el carrito")
st.dataframe(st.session_state.table_data)


col1, col2 = st.columns(2)

with col1:
    if st.button("Calcular total a pagar💲"):
        st.balloons()
        total=(st.session_state.table_data["Precio"]*st.session_state.table_data["Cantidad"]).sum()

        st.subheader('El precio total:')
        st.success(f"**Total final a pagar: L. {total:.2f}**")
with col2:
     if st.button("Limpiar 🧽", type="secondary", use_container_width=True):
        st.session_state.table_data = pd.DataFrame(
            columns=["Producto", "Precio", "Cantidad", "Subtotal", "ISV (15%)", "Total"]
        )
        st.success("Se ha limpiado todo correctamente")
        st.rerun() 

