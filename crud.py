"""Modul berisi fitur Create, Read, Update, dan Delete."""
from excel_handler import baca_data, simpan_data
from tampilan import input_lama_pinjam, input_teks, konfirmasi, tampilkan_tabel

TARIF_PER_HARI = 2000
BATAS_HARI = 7


def hitung_biaya_status(data):
    data["total_biaya"] = data["lama_pinjam"] * TARIF_PER_HARI
    data["status"] = "TERLAMBAT" if data["lama_pinjam"] > BATAS_HARI else "TEPAT WAKTU"


def tambah_peminjaman():
    daftar_data = baca_data()
    while True:
        print('\nKetik "selesai" pada Kode Buku untuk berhenti.')
        kode_buku = input_teks("Kode Buku   : ")
        if kode_buku.lower() == "selesai":
            break
        data = {
            "kode_buku": kode_buku,
            "judul": input_teks("Judul Buku  : "),
            "peminjam": input_teks("Peminjam    : "),
            "lama_pinjam": input_lama_pinjam("Lama Pinjam : "),
        }
        hitung_biaya_status(data)
        daftar_data.append(data)
        if simpan_data(daftar_data):
            print(f"Data tersimpan. Biaya Rp{data['total_biaya']:,} ({data['status']})")
        else:
            daftar_data.pop()


def lihat_data():
    daftar_data = baca_data()
    if not daftar_data:
        print("\nBelum ada data peminjaman. Silakan tambah data dulu ya.")
        return
    tampilkan_tabel(daftar_data)


def pilih_data(daftar_data):
    if not daftar_data:
        print("\nBelum ada data peminjaman.")
        return None
    print("\nNo  | Kode Buku")
    for nomor, data in enumerate(daftar_data, 1):
        print(f"{nomor:<3} | {data['kode_buku']}")
    try:
        nomor_pilihan = int(input("Pilih No: "))
    except ValueError:
        print("Error: No harus berupa angka.")
        return None
    if 1 <= nomor_pilihan <= len(daftar_data):
        return nomor_pilihan - 1
    print("No tidak ditemukan.")
    return None


def ubah_data():
    daftar_data = baca_data()
    indeks = pilih_data(daftar_data)
    if indeks is None:
        return
    data = daftar_data[indeks]
    print("Tekan ENTER jika tidak ingin mengubah.")
    for kunci, label in [("kode_buku", "Kode Buku"), ("judul", "Judul Buku"),
                         ("peminjam", "Peminjam")]:
        nilai_baru = input(f"{label} [{data[kunci]}]: ").strip()
        if nilai_baru:
            data[kunci] = nilai_baru
    lama_baru = input_lama_pinjam(f"Lama Pinjam [{data['lama_pinjam']}]: ", boleh_kosong=True)
    if lama_baru is not None:
        data["lama_pinjam"] = lama_baru
    hitung_biaya_status(data)

    if not konfirmasi("Simpan perubahan?"):
        print("Perubahan dibatalkan.")
    elif simpan_data(daftar_data):
        print("Data berhasil diubah.")


def hapus_data():
    daftar_data = baca_data()
    indeks = pilih_data(daftar_data)
    if indeks is None:
        return
    if not konfirmasi(f"Hapus data {daftar_data[indeks]['kode_buku']}?"):
        print("Penghapusan dibatalkan.")
        return
    daftar_data.pop(indeks)
    if simpan_data(daftar_data):
        print("Data berhasil dihapus.")
