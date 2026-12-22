"""Modul untuk membaca dan menyimpan data peminjaman ke file Excel."""
import os
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

NAMA_FILE = "peminjaman_buku.xlsx"
HEADER = ["No", "Kode Buku", "Judul Buku", "Peminjam",
          "Lama Pinjam", "Total Biaya", "Status"]
FORMAT_RUPIAH = '"Rp"#,##0'
BORDER_TIPIS = Border(*[Side(style="thin") for _ in range(4)])


# Menghitung total biaya, rata-rata lama pinjam, dan jumlah terlambat
def hitung_ringkasan(daftar_data):
    total_biaya = sum(data["total_biaya"] for data in daftar_data)
    rata_rata = 0
    if daftar_data:
        total_hari = sum(data["lama_pinjam"] for data in daftar_data)
        rata_rata = round(total_hari / len(daftar_data), 2)
    jumlah_terlambat = sum(1 for data in daftar_data
                           if data["status"] == "TERLAMBAT")
    return total_biaya, rata_rata, jumlah_terlambat


# Membaca semua baris data (berhenti di baris kosong sebelum ringkasan)
def baca_data():
    if not os.path.exists(NAMA_FILE):
        return []
    lembar = load_workbook(NAMA_FILE).active
    daftar_data = []
    for baris in lembar.iter_rows(min_row=2, max_col=7, values_only=True):
        if baris[0] is None:
            break
        daftar_data.append({
            "kode_buku": str(baris[1]),
            "judul": str(baris[2]),
            "peminjam": str(baris[3]),
            "lama_pinjam": int(baris[4]),
            "total_biaya": int(baris[5]),
            "status": baris[6],
        })
    return daftar_data


# Membuat workbook baru beserta header
def buat_workbook():
    buku_kerja = Workbook()
    lembar = buku_kerja.active
    lembar.title = "Peminjaman"
    lembar.append(HEADER)
    return buku_kerja


# Mengatur tampilan header, lebar kolom, dan freeze panes
def atur_tampilan(lembar):
    for sel in lembar[1]:
        sel.font = Font(bold=True, color="0000FF")
        sel.fill = PatternFill("solid", fgColor="FFFF00")
        sel.alignment = Alignment(horizontal="center", vertical="center")
        sel.border = BORDER_TIPIS
    lebar_kolom = {"A": 5, "B": 14, "C": 30, "D": 22,
                   "E": 14, "F": 16, "G": 16}
    for huruf, lebar in lebar_kolom.items():
        lembar.column_dimensions[huruf].width = lebar
    lembar.row_dimensions[1].height = 25
    lembar.freeze_panes = "A2"


# Menulis tiga baris ringkasan setelah satu baris kosong
def tulis_ringkasan(lembar, daftar_data):
    total_biaya, rata_rata, jumlah_terlambat = hitung_ringkasan(daftar_data)
    isi_ringkasan = [
        ("Total Biaya Peminjaman", total_biaya, FORMAT_RUPIAH),
        ("Rata-rata Lama Pinjam", rata_rata, "0.00"),
        ("Jumlah Peminjaman Terlambat", jumlah_terlambat, "0"),
    ]
    baris_awal = len(daftar_data) + 3
    for nomor_baris, (label, nilai, format_angka) in enumerate(isi_ringkasan, baris_awal):
        for kolom in range(1, 7):
            lembar.cell(nomor_baris, kolom).border = BORDER_TIPIS
        lembar.cell(nomor_baris, 1, label).font = Font(bold=True)
        lembar.merge_cells(start_row=nomor_baris, start_column=1,
                           end_row=nomor_baris, end_column=5)
        sel_nilai = lembar.cell(nomor_baris, 6, nilai)
        sel_nilai.number_format = format_angka


# Memuat file (atau membuat baru), lalu menulis ulang data dan ringkasan
def simpan_data(daftar_data):
    if os.path.exists(NAMA_FILE):
        buku_kerja = load_workbook(NAMA_FILE)
    else:
        buku_kerja = buat_workbook()
    lembar = buku_kerja.active

    # Lepas merge dan bersihkan baris lama agar ringkasan tidak bertumpuk
    for area in list(lembar.merged_cells.ranges):
        lembar.unmerge_cells(str(area))
    lembar.delete_rows(2, lembar.max_row)

    for nomor, data in enumerate(daftar_data, 1):
        lembar.append([nomor, data["kode_buku"], data["judul"], data["peminjam"],
                       data["lama_pinjam"], data["total_biaya"], data["status"]])
        for sel in lembar[nomor + 1]:
            sel.border = BORDER_TIPIS
        lembar.cell(nomor + 1, 6).number_format = FORMAT_RUPIAH

    atur_tampilan(lembar)
    tulis_ringkasan(lembar, daftar_data)

    try:
        buku_kerja.save(NAMA_FILE)
        return True
    except PermissionError:
        print(f"Gagal menyimpan. Tutup dulu file {NAMA_FILE} di Excel, lalu coba lagi.")
        return False
