import streamlit as st
import random

st.title("Ejercicios de Números Cuánticos")

st.write(
"""
Practica identificando los números cuánticos de un electrón.
Debes ingresar:

- n  → número cuántico principal
- l  → número cuántico azimutal
- m  → número cuántico magnético
- s  → número cuántico de espín
"""
)

# Generar ejercicio
if "ejercicio" not in st.session_state:

    n = random.randint(1,4)
    l = random.randint(0,n-1)
    m = random.randint(-l,l)
    s = random.choice([-0.5,0.5])

    st.session_state.ejercicio = (n,l,m,s)

n,l,m,s = st.session_state.ejercicio

st.subheader("Ejercicio")

st.write(
f"""
Un electrón tiene los siguientes números cuánticos posibles.

Introduce los valores correctos.
"""
)

# Inputs del usuario
user_n = st.number_input("n", step=1)
user_l = st.number_input("l", step=1)
user_m = st.number_input("m", step=1)
user_s = st.number_input("s", step=0.5)

# Botón verificar
if st.button("Verificar respuesta"):

    if user_n == n and user_l == l and user_m == m and user_s == s:
        st.success("✅ Correcto")
    else:
        st.error("❌ Incorrecto")
        st.write("Respuesta correcta:")
        st.write(f"n = {n}, l = {l}, m = {m}, s = {s}")

# Nuevo ejercicio
if st.button("Generar nuevo ejercicio"):

    n = random.randint(1,4)
    l = random.randint(0,n-1)
    m = random.randint(-l,l)
    s = random.choice([-0.5,0.5])

    st.session_state.ejercicio = (n,l,m,s)
    st.rerun()
