import datetime
import os

# --- DATA STORAGE (Collections) ---
# Kita menggunakan List untuk menyimpan semua transaksi
riwayat_transaksi = []


# --- FUNGSI MODULAR (Requirement 1) ---

def clear_screen():
    """Membersihkan layar terminal untuk tampilan yang rapi."""
    os.system('cls' if os.name == 'nt' else 'clear')


def tampilkan_menu():
    """Menampilkan opsi utama kepada pengguna."""
    print("\n" + "=" * 40)
    print("  🛡️  PocketGuard - Manajemen Keuangan  🛡️")
    print("=" * 40)
    print("1. 💰 Tambah Pemasukan")
    print("2. 💸 Tambah Pengeluaran")
    print("3. 📊 Lihat Riwayat Transaksi")
    print("4. 💼 Lihat Total Saldo")
    print("5. 🚪 Keluar")
    print("-" * 40)


def minta_jumlah():
    """Meminta input jumlah uang dengan validasi angka."""
    while True:
        try:
            jumlah = float(input("Masukkan jumlah uang (Rp): "))
            if jumlah > 0:
                return jumlah
            else:
                print("❌ Error: Jumlah harus lebih dari nol.")
        except ValueError:
            print("❌ Error: Mohon masukkan angka yang valid.")


def minta_kategori(jenis):
    """Meminta input kategori dan menambahkan ke dictionary."""
    print(f"\nPilih Kategori {jenis}:")
    if jenis == "Pemasukan":
        print("1. Gaji\n2. Bonus\n3. Investasi\n4. Lainnya")
    else:
        print("1. Makanan\n2. Transportasi\n3. Pendidikan\n4. Hiburan\n5. Lainnya")

    pilihan = input("Masukkan nomor kategori: ")

    if jenis == "Pemasukan":
        kat_map = {"1": "Gaji", "2": "Bonus", "3": "Investasi", "4": "Lainnya"}
    else:
        kat_map = {"1": "Makanan", "2": "Transportasi", "3": "Pendidikan", "4": "Hiburan", "5": "Lainnya"}

    return kat_map.get(pilihan, "Lainnya")


def tambah_transaksi(jenis):
    """Logic untuk menambah data ke list (Data Processing)."""
    clear_screen()
    print(f">>> Mode: Tambah {jenis} <<<")

    jumlah = minta_jumlah()
    kategori = minta_kategori(jenis)
    deskripsi = input("Keterangan tambahan (opsional): ")
    tanggal = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

    # Dictionary untuk menyimpan data satu transaksi
    transaksi = {
        "jenis": jenis,
        "jumlah": jumlah,
        "kategori": kategori,
        "deskripsi": deskripsi,
        "tanggal": tanggal
    }

    riwayat_transaksi.append(transaksi)
    print(f"\n✅ Berhasil! {jenis} sebesar Rp {jumlah:,.0f} telah dicatat.")


def lihat_riwayat():
    """Menampilkan semua data dari list menggunakan formatted string."""
    clear_screen()
    print(">>> 📜 Riwayat Transaksi <<<")
    print("-" * 60)

    if not riwayat_transaksi:
        print("Belum ada transaksi记录.")
    else:
        # Loop untuk menampilkan setiap item di list
        for idx, transaksi in enumerate(riwayat_transaksi, 1):
            warna = "✅" if transaksi['jenis'] == "Pemasukan" else "❌"
            print(f"{idx}. {transaksi['tanggal']} | {warna} {transaksi['jenis']}")
            print(f"   Kategori: {transaksi['kategori']} | Jumlah: Rp {transaksi['jumlah']:,.0f}")
            if transaksi['deskripsi']:
                print(f"   Note: {transaksi['deskripsi']}")
            print("-" * 60)


def hitung_saldo():
    """Logic untuk menghitung total saldo berdasarkan filtering data."""
    total_pemasukan = 0
    total_pengeluaran = 0

    # Logic Control: Loop untuk menjumlahkan data
    for t in riwayat_transaksi:
        if t['jenis'] == "Pemasukan":
            total_pemasukan += t['jumlah']
        elif t['jenis'] == "Pengeluaran":
            total_pengeluaran += t['jumlah']

    saldo_total = total_pemasukan - total_pengeluaran

    clear_screen()
    print(">>> 💼 Laporan Saldo <<<")
    print("=" * 40)
    print(f"Total Pemasukan : Rp {total_pemasukan:,.0f}")
    print(f"Total Pengeluaran: Rp {total_pengeluaran:,.0f}")
    print("-" * 40)

    # Logika warna sederhana untuk saldo
    if saldo_total >= 0:
        print(f"💰 SALDO AKHIR  : Rp {saldo_total:,.0f} (Healthy)")
    else:
        print(f"⚠️ SALDO AKHIR  : Rp {saldo_total:,.0f} (Minus!)")
    print("=" * 40)


def jalankan_aplikasi():
    """Fungsi Utama (Main Loop) yang mengatur alur program."""
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-5): ")

        # Control Flow: If-Elif-Else
        if pilihan == '1':
            tambah_transaksi("Pemasukan")
        elif pilihan == '2':
            tambah_transaksi("Pengeluaran")
        elif pilihan == '3':
            lihat_riwayat()
        elif pilihan == '4':
            hitung_saldo()
        elif pilihan == '5':
            print("\n👋 Terima kasih telah menggunakan PocketGuard!")
            break
        else:
            print("\n❌ Pilihan tidak valid. Silakan coba lagi.")

        input("\nTekan Enter untuk kembali ke menu...")


# --- ENTRY POINT ---
if __name__ == "__main__":
    jalankan_aplikasi()
