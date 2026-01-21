import os
import datetime
from datetime import datetime

id_counter = 1

data_barang = [{
        "id": id_counter,
        "nama": "kursi",
        "kategori": "hilang",
        "deskripsi": "hilang sama saya",
        "lokasi": "dirumah saya",
        "tanggal": datetime.now(),
        "status": 'Belum ditemukan',
        "kontak": "08324734"
    }]
# ===================== UTILITY =====================
def clear_screen():
    os.system("cls " if os.name == "nt" else "clear")

def pause():
    input("\nTekan ENTER untuk melanjutkan...")

def input_tidak_kosong(pesan):
    while True:
        data = input(f"{pesan} (click 'x' untuk batal) : ").strip()
        if data.lower() == "x":
            return menu()
        elif data:
            return data
        print("Input tidak boleh kosong!")

def input_pilihan(pesan, pilihan):
    while True:
        data = input(pesan).strip().lower()
        if data == "x":
            return menu()
        elif data in pilihan:
            return data
        print(f"Pilihan harus salah satu dari {pilihan}")

def cari_barang_by_id(id_barang):
    for barang in data_barang:
        if barang["id"] == id_barang:
            return barang
    return None

def garis():
    print("=" * 115)

# ===================== CREATE =====================

def tambah_barang():
    global id_counter
    clear_screen()
    print("=== TAMBAH DATA BARANG ===")

    nama = input_tidak_kosong("Nama barang: ")
    kategori = input_pilihan("Kategori (hilang/ditemukan): ", ["hilang", "ditemukan"])
    deskripsi = input_tidak_kosong("Deskripsi: ")
    lokasi = input_tidak_kosong("Lokasi: ")
    # tanggal = input_tidak_kosong("Tanggal (DD-MM-YYYY): ")
    kontak = input_tidak_kosong("Kontak pelapor: ")

    if kategori == "hilang":
        status = "Belum Ditemukan"
    else:
        status = "Belum Diambil"

    id_counter += 1

    data_barang.append({
        "id": id_counter,
        "nama": nama,
        "kategori": kategori.capitalize(),
        "deskripsi": deskripsi,
        "lokasi": lokasi,
        "tanggal": datetime.now(),
        "status": status,
        "kontak": kontak
    })

    print("\nData barang berhasil ditambahkan!")
    pause()

# ===================== READ =====================

def tampilkan_barang():
    clear_screen()
    garis()
    print("DAFTAR BARANG".center(115))
    garis()

    if not data_barang:
        print("Belum ada data barang.".center(115))
        pause()
        return

    print(f"{"ID":<4} | {"Nama Barang":<18} | {"Kategori":<10} | {"Status":<20} | {"Lokasi":<18} | {"Tanggal":<12} | {"Kontak":<14}")
    for barang in data_barang:
        print("-" * 115)
        print(f"{barang['id']:<4} | {barang['nama']:<18} | {barang['kategori']:<10} | {barang['status']:<20} | {barang['lokasi']:<18} | {barang['tanggal'].strftime("%d-%m-%Y %H:%M:%S"):<12} | {barang['kontak']:<14}")
        
    pause()

# ===================== SEARCH =====================

def cari_barang():
    clear_screen()
    print("=== CARI BARANG ===")
    keyword = input_tidak_kosong("Masukkan nama/lokasi/kategori: ").lower()

    hasil = [
        barang for barang in data_barang
        if keyword in barang["nama"].lower()
        or keyword in barang["lokasi"].lower()
        or keyword in barang["kategori"].lower()
    ]

    if not hasil:
        print("\nBarang tidak ditemukan.")
    else:
        for barang in hasil:
            print()
            print("-" *40)
            print("Hasil Pencarian".center(40))
            print("-" * 40)
            print(f"ID              : {barang['id']}")
            print(f"Nama Barang     : {barang['nama']}")
            print(f"Kategori        : {barang['kategori']}")
            print(f"Status          : {barang['status']}")

    pause()

# ===================== UPDATE =====================

def update_status_barang():
    clear_screen()
    print("=== UPDATE STATUS BARANG ===")

    try:
        id_barang = int(input("Masukkan ID barang: "))
    except ValueError:
        print("ID harus berupa angka!")
        pause()
        return

    barang = cari_barang_by_id(id_barang)
    
    if not barang:
        print("\nBarang tidak ditemukan!")
        pause()
        return

    print()
    print("-" * 40)
    print("STATUS BARANG".center(40))
    print("-" * 40)
    
    print(f"Barang: {barang['nama']}")
    print(f"Status saat ini: {barang['status']}\n")

    if barang["kategori"] == "Hilang":
        print("1. Tandai Sudah Ditemukan")
        print("2. Tandai Sudah Diambil")
        pilihan = input_pilihan("Pilih (1/2): ", ["1", "2"])

        if pilihan == "1":
            barang["status"] = "Sudah Ditemukan"
        else:
            barang["status"] = "Sudah Diambil"

    else:
        print("1. Tandai Sudah Diambil")
        pilihan = input_pilihan("Pilih (1): ", ["1"])
        barang["status"] = "Sudah Diambil"

    print("\nStatus berhasil diperbarui!")
    pause()

# ===================== DELETE =====================

def hapus_barang():
    clear_screen()
    print("=== HAPUS DATA BARANG ===")

    try:
        id_barang = int(input("Masukkan ID barang: "))
    except ValueError:
        print("ID harus berupa angka!")
        pause()
        return hapus_barang()

    barang = cari_barang_by_id(id_barang)
    if not barang:
        print("\nBarang tidak ditemukan!")
        pause()
        return

    konfirmasi = input_pilihan(
        f"Yakin hapus '{barang['nama']}'? (y/n): ", ["y", "n"]
    )

    if konfirmasi == "y":
        data_barang.remove(barang)
        print("Data berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")

    pause()

def laporan_terbaru():
    if not data_barang:
        print("Belum ada data barang.".center(115))
        pause()
        return
    print("Laporan barang hilang terbaru")
    print()

    laporan_barang_hilang_terbaru = sorted([barang for barang in data_barang if barang['kategori'].lower() == 'hilang'], key=lambda item: item['tanggal'], reverse=True)
    laporan_barang_ditemukan_terbaru = sorted([barang for barang in data_barang if barang['kategori'].lower() == "ditemukan"], key=lambda item: item['tanggal'], reverse=True)

    print(f"{"ID":<4} | {"Nama Barang":<18} | {"Kategori":<10} | {"Status":<20} | {"Lokasi":<18} | {"Tanggal":<12} | {"Kontak":<14}")

    for barang in laporan_barang_hilang_terbaru:
        print("-" * 115)
        print(f"{barang['id']:<4} | {barang['nama']:<18} | {barang['kategori']:<10} | {barang['status']:<20} | {barang['lokasi']:<18} | {barang['tanggal'].strftime("%d-%m-%Y %H:%M:%S"):<12} | {barang['kontak']:<14}")

    print()
    print("Laporan barang ditemukan terbaru \n")
    
    print(f"{"ID":<4} | {"Nama Barang":<18} | {"Kategori":<10} | {"Status":<20} | {"Lokasi":<18} | {"Tanggal":<12} | {"Kontak":<14}")

    for barang in laporan_barang_ditemukan_terbaru:
        print("-" * 115)
        print(f"{barang['id']:<4} | {barang['nama']:<18} | {barang['kategori']:<10} | {barang['status']:<20} | {barang['lokasi']:<18} | {barang['tanggal'].strftime("%d-%m-%Y %H:%M:%S"):<12} | {barang['kontak']:<14}")
    print()

# ===================== MENU =====================

def menu():
    while True:
        clear_screen()
        print("")
        print("=== SISTEM BARANG HILANG & DITEMUKAN ===")
        print("1. Tambah Data Barang")
        print("2. Tampilkan Semua Barang")
        print("3. Cari Barang")
        print("4. Update Status Barang")
        print("5. Hapus Data Barang")
        print("6. Lihat laporan terbaru")
        print("7. Keluar")

        pilihan = input("Pilih menu (1-6): ").strip()

        match pilihan:
            case "1":
                tambah_barang()
            case "2":
                tampilkan_barang()
            case "3":
                cari_barang()
            case "4":
                update_status_barang()
            case "5":
                hapus_barang()
            case "6":
                laporan_terbaru()
            case "7":
                print("\nTerima kasih telah menggunakan layanan kami.")
                return 
            case _:
                print("Pilihan tidak valid!")
                pause()

# ===================== MAIN =====================

if __name__ == "__main__":
    menu()