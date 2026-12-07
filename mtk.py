import streamlit as st

st.title("Pengecek Kekontinuan Fungsi Potongan")
st.write("f(x) = px + q untuk x < a, dan f(x) = rx² + sx + t untuk x ≥ a")

p = st.number_input("p", value=0.0)
q = st.number_input("q", value=0.0)
r = st.number_input("r", value=0.0)
s = st.number_input("s", value=0.0)
t = st.number_input("t", value=0.0)
a = st.number_input("a (titik sambung)", value=0.0)

def f_kiri(x):
    return p * x + q

def f_kanan(x):
    return r * x**2 + s * x + t

def f(x):
    if x < a:
        return f_kiri(x)
    else:
        return f_kanan(x)

f_a = f(a)
lim_kiri = f_kiri(a)
lim_kanan = f_kanan(a)

pilihan = st.selectbox(
    "Pilih fitur",
    [
        "Nilai f(a), limit kiri, limit kanan",
        "Tabel nilai di sekitar a",
        "Kesimpulan kontinu",
        "Grafik",
        "Semua fitur",
    ],
)

def tampil_nilai():
    st.subheader("Nilai f(a) dan limit")
    st.write(f"f(a) = {f_a}")
    st.write(f"Limit kiri = {lim_kiri}")
    st.write(f"Limit kanan = {lim_kanan}")


def tampil_tabel():
    st.subheader("Tabel nilai di sekitar a")
    selisih = [0.1, 0.01, 0.001]
    baris = []
    for d in selisih:
        x_kiri = a - d
        baris.append({"sisi": "kiri", "x": round(x_kiri, 4), "f(x)": round(f(x_kiri), 4)})
        x_kanan = a + d
        baris.append({"sisi": "kanan", "x": round(x_kanan, 4), "f(x)": round(f(x_kanan), 4)})
    st.table(baris)


def tampil_kesimpulan():
    st.subheader("Kesimpulan")
    sama_kiri = round(f_a, 6) == round(lim_kiri, 6)
    sama_kanan = round(f_a, 6) == round(lim_kanan, 6)
    if sama_kiri and sama_kanan:
        st.success(f"KONTINU di x = {a}, karena f(a) = limit kiri = limit kanan = {f_a}.")
    else:
        st.error(
            f"TIDAK KONTINU di x = {a}: limit kiri = {lim_kiri}, "
            f"limit kanan = {lim_kanan}, f(a) = {f_a}. Terdapat loncatan."
        )

def tampil_grafik():
    st.subheader("Grafik")
    x_list = []
    kiri = []
    kanan = []
    titik_a = []
    limit_kiri = []
    for i in range(-20, 21):
        x = a + i * 0.1
        x_list.append(x)
        if i < 0:
            kiri.append(f(x))
            kanan.append(None)
        else:
            kiri.append(None)
            kanan.append(f(x))
        if i == 0:
            titik_a.append(f_a)
            limit_kiri.append(lim_kiri)
        else:
            titik_a.append(None)
            limit_kiri.append(None)
    data = {
        "x": x_list,
        "Bagian kiri": kiri,
        "Bagian kanan": kanan,
        "Titik (a, f(a))": titik_a,
        "Limit kiri di a": limit_kiri,
    }
    st.scatter_chart(
        data,
        x="x",
        y=["Bagian kiri", "Bagian kanan", "Titik (a, f(a))", "Limit kiri di a"],
    )

if pilihan == "Nilai f(a), limit kiri, limit kanan":
    tampil_nilai()
elif pilihan == "Tabel nilai di sekitar a":
    tampil_tabel()
elif pilihan == "Kesimpulan kontinu":
    tampil_kesimpulan()
elif pilihan == "Grafik":
    tampil_grafik()
else:
    tampil_nilai()
    tampil_tabel()
    tampil_kesimpulan()
    tampil_grafik()