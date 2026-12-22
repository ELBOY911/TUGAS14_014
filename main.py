"""Program utama: hanya menampilkan menu dan memanggil fungsi."""
from crud import hapus_data, lihat_data, tambah_peminjaman, ubah_data
from tampilan import tampilkan_menu


def main():
    daftar_menu = {"1": tambah_peminjaman, "2": lihat_data,
                   "3": ubah_data, "4": hapus_data}
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu [1-5]: ").strip()
        if pilihan == "5":
            print("Terima kasih, sampai jumpa!")
            break
        if pilihan in daftar_menu:
            daftar_menu[pilihan]()
        else:
            print("Pilihan tidak valid. Masukkan angka 1-5.")


if __name__ == "__main__":
    main()
