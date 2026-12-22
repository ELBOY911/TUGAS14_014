"""Modul untuk tampilan terminal dan input pengguna."""
from excel_handler import HEADER, hitung_ringkasan


def tampilkan_menu():
    garis = "=" * 45
    print(f"\n{garis}\n   APLIKASI PEMINJAMAN BUKU PERPUSTAKAAN\n{garis}")
    print("  1. Tambah Peminjaman (Create)")
    print("  2. Lihat Data Peminjaman (Read)")
    print("  3. Ubah Data Peminjaman (Update)")
    print("  4. Hapus Data Peminjaman (Delete)")
    print("  5. Keluar")
    print(garis)


def tampilkan_tabel(daftar_data):
    baris_tabel = []
    for nomor, data in enumerate(daftar_data, 1):
        baris_tabel.append([str(nomor), data["kode_buku"], data["judul"],
                            data["peminjam"], str(data["lama_pinjam"]),
                            f"Rp{data['total_biaya']:,}", data["status"]])
    lebar = [max(len(baris[i]) for baris in [HEADER] + baris_tabel)
             for i in range(len(HEADER))]
    garis = "+" + "+".join("-" * (angka + 2) for angka in lebar) + "+"

    print(garis)
    for indeks, baris in enumerate([HEADER] + baris_tabel):
        print("|" + "|".join(f" {teks:<{lebar[i]}} " for i, teks in enumerate(baris)) + "|")
        if indeks == 0:
            print(garis)
    print(garis)

    total_biaya, rata_rata, jumlah_terlambat = hitung_ringkasan(daftar_data)
    print(f"Total Biaya Peminjaman      : Rp{total_biaya:,}")
    print(f"Rata-rata Lama Pinjam       : {rata_rata:.2f} hari")
    print(f"Jumlah Peminjaman Terlambat : {jumlah_terlambat}")


def input_teks(pesan):
    while True:
        teks = input(pesan).strip()
        if teks:
            return teks
        print("Input tidak boleh kosong.")


def input_lama_pinjam(pesan, boleh_kosong=False):
    while True:
        teks = input(pesan).strip()
        if not teks and boleh_kosong:
            return None
        try:
            lama_pinjam = int(teks)
        except ValueError:
            print("Error: Lama Pinjam harus berupa angka bulat.")
            continue
        if lama_pinjam >= 1:
            return lama_pinjam
        print("Error: Lama Pinjam minimal 1 hari.")


def konfirmasi(pesan):
    while True:
        jawaban = input(f"{pesan} (y/n): ").strip().lower()
        if jawaban in ("y", "n"):
            return jawaban == "y"
        print("Ketik y atau n.")
