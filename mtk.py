
import math


def input_angka(pesan):
    """Meminta input angka dan mengulang jika tidak valid."""
    while True:
        try:
            return float(input(pesan))
        except ValueError:
            print("Input harus berupa angka. Contoh: 2 atau 2.5")


def nilai_f(x, a, p, q, r, s, t):
    """Menghitung nilai fungsi sesuai bagian domainnya."""
    if x < a:
        return p * x + q
    return r * x**2 + s * x + t


def tampilkan_grafik(a, p, q, r, s, t, limit_kiri, nilai_f_a):
    """Menampilkan grafik fungsi potongan."""
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("\nMatplotlib belum terpasang.")
        print("Instal dengan: python -m pip install matplotlib")
        return

    rentang = 1.0
    jumlah_titik = 400

    # Grafik bagian kiri
    x_kiri = [
        a - rentang + (rentang * i / jumlah_titik)
        for i in range(jumlah_titik)
    ]
    y_kiri = [p * x + q for x in x_kiri]

    # Grafik bagian kanan
    x_kanan = [
        a + (rentang * i / (jumlah_titik - 1))
        for i in range(jumlah_titik)
    ]
    y_kanan = [
        r * x**2 + s * x + t for x in x_kanan
    ]

    plt.figure(figsize=(9, 5))

    plt.plot(x_kiri, y_kiri, label="Bagian kiri")
    plt.plot(x_kanan, y_kanan, label="Bagian kanan")

    # Titik terbuka: limit kiri
    plt.scatter(
        [a], [limit_kiri],
        s=100,
        facecolors="white",
        edgecolors="red",
        linewidths=2,
        zorder=5,
        label="Limit kiri"
    )

    # Titik penuh: nilai fungsi
    plt.scatter(
        [a], [nilai_f_a],
        s=35,
        color="green",
        zorder=6,
        label="f(a) / Limit kanan"
    )

    plt.axvline(
        a, linestyle="--",
        linewidth=1,
        label=f"x = a = {a:g}"
    )

    plt.axhline(0, linewidth=0.8)
    plt.axvline(0, linewidth=0.8)

    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.title("Grafik Fungsi Potongan")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()


def main():

    print("=" * 45)
    print(" ANALISIS LIMIT DAN KEKONTINUAN FUNGSI ")
    print("=" * 45)

    print("\nModel fungsi:")
    print("f(x) = px + q          untuk x < a")
    print("f(x) = rx² + sx + t    untuk x >= a")

    # INPUT PENGGUNA
    print("\n========== INPUT PARAMETER ==========")

    p = input_angka("Masukkan nilai p: ")
    q = input_angka("Masukkan nilai q: ")
    r = input_angka("Masukkan nilai r: ")
    s = input_angka("Masukkan nilai s: ")
    t = input_angka("Masukkan nilai t: ")
    a = input_angka("Masukkan titik sambung a: ")

    # PERHITUNGAN LIMIT
    nilai_f_a = r * a**2 + s * a + t

    limit_kiri = p * a + q

    limit_kanan = r * a**2 + s * a + t

    print("\n========== HASIL PERHITUNGAN ==========")

    print(f"f(a)        = {nilai_f_a:.6f}")
    print(f"Limit kiri  = {limit_kiri:.6f}")
    print(f"Limit kanan = {limit_kanan:.6f}")

    # TABEL NILAI
    print("\n========== TABEL NILAI ==========")

    print(f"{'Posisi':<18}{'x':>14}{'f(x)':>18}")
    print("-" * 50)

    for selisih in (0.1, 0.01, 0.001):
        x = a - selisih
        y = nilai_f(x, a, p, q, r, s, t)

        print(
            f"{'a - ' + str(selisih):<18}"
            f"{x:>14.6f}{y:>18.6f}"
        )

    for selisih in (0.1, 0.01, 0.001):
        x = a + selisih
        y = nilai_f(x, a, p, q, r, s, t)

        print(
            f"{'a + ' + str(selisih):<18}"
            f"{x:>14.6f}{y:>18.6f}"
        )

    # PEMERIKSAAN KEKONTINUAN
    sama_kiri_kanan = math.isclose(
        limit_kiri, limit_kanan,
        rel_tol=1e-9, abs_tol=1e-9
    )

    sama_kanan_fungsi = math.isclose(
        limit_kanan, nilai_f_a,
        rel_tol=1e-9, abs_tol=1e-9
    )

    sama_kiri_fungsi = math.isclose(
        limit_kiri, nilai_f_a,
        rel_tol=1e-9, abs_tol=1e-9
    )

    print("\n========== KEKONTINUAN ==========")

    if sama_kiri_kanan and sama_kanan_fungsi and sama_kiri_fungsi:

        print(f"Fungsi KONTINU di x = {a:g}")
        print("Alasan: limit kiri = limit kanan = f(a).")

    else:

        print(f"Fungsi TIDAK KONTINU di x = {a:g}")

        if not sama_kiri_kanan:
            print(
                "Alasan: limit kiri tidak sama dengan "
                "limit kanan."
            )
        else:
            print(
                "Alasan: nilai limit tidak sama dengan "
                "nilai fungsi di titik a."
            )

    # MENAMPILKAN GRAFIK
    print("\nMenampilkan grafik...")

    tampilkan_grafik(
        a, p, q, r, s, t,
        limit_kiri, nilai_f_a
    )


# MENJALANKAN PROGRAM
if __name__ == "__main__":
    main()