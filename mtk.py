import streamlit as st

p = st.number_input("Masukkan nilai p:", value=1.0)
q = st.number_input("Masukkan nilai q:", value=1.0)
r = st.number_input("Masukkan nilai r:", value=1.0)
s = st.number_input("Masukkan nilai s:", value=1.0)
t = st.number_input("Masukkan nilai t:", value=0.0)
a =  st.number_input("Masukan Nilai a:", value=2.0)
def f_kiri(x, p, q):
    return p * x + q

def f_kanan(x, r, s, t):
    return r * x**2 + s * x + t




