import random
from datetime import datetime, timedelta

NAMA_HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
NAMA_BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli",
              "Agustus", "September", "Oktober", "November", "Desember"]
JAM_BUKA = 8
JAM_TUTUP = 17
LEBAR = 60

paket_fotografi = {
    1: {"nama": "Paket Wisuda", "tipe": {
        "Reguler": {"harga": 500000,
                    "fasilitas": ["1 fotografer", "Durasi 2 jam", "30 foto edit dasar", "Soft file via Google Drive"]},
        "VIP": {"harga": 900000,
                "fasilitas": ["1 fotografer + 1 cameramen", "Durasi 4 jam", "75 foto edit premium",
                              "Video highlight 1 menit", "Cetak 2 foto 10R + bingkai"]}}},
    2: {"nama": "Paket Pernikahan", "tipe": {
        "Reguler": {"harga": 2500000,
                    "fasilitas": ["2 fotografer", "Durasi 6 jam", "150 foto edit dasar", "Album digital"]},
        "VIP": {"harga": 5000000,
                "fasilitas": ["2 fotografer + 2 cameramen", "Durasi 10 jam", "300 foto edit premium",
                              "Video sinematik 5 menit", "Drone", "Album cetak eksklusif"]}}},
    3: {"nama": "Paket Produk", "tipe": {
        "Reguler": {"harga": 350000,
                    "fasilitas": ["1 fotografer", "Durasi 2 jam", "20 foto produk", "Background polos"]},
        "VIP": {"harga": 650000,
                "fasilitas": ["1 fotografer + 1 asisten", "Durasi 4 jam", "50 foto produk", "Background tematik",
                              "Video produk 30 detik"]}}},
    4: {"nama": "Paket Keluarga", "tipe": {
        "Reguler": {"harga": 750000,
                    "fasilitas": ["1 fotografer", "Durasi 2 jam", "40 foto edit dasar", "1 lokasi"]},
        "VIP": {"harga": 1250000,
                "fasilitas": ["1 fotografer + 1 cameramen", "Durasi 4 jam", "80 foto edit premium",
                              "2 lokasi", "Cetak 3 foto 12R + bingkai"]}}}
}

biaya_tambahan = [
    {"nama": "Edit foto premium (retouch)", "harga": 150000},
    {"nama": "Cetak album foto", "harga": 200000},
    {"nama": "Sewa lokasi/studio tambahan", "harga": 100000},
]

voucher_diskon = {
    "HEMAT10": {"jenis": "persen", "nilai": 10, "khusus": None, "ket": "Diskon 10% semua paket"},
    "VIP20": {"jenis": "persen", "nilai": 20, "khusus": "VIP", "ket": "Diskon 20% khusus paket VIP"},
    "POTONG50": {"jenis": "nominal", "nilai": 50000, "khusus": None, "ket": "Potongan Rp 50.000"},
}

keranjang = []
riwayat = []
tanggal_penuh = []
sistem = {"selisih": timedelta(0), "no_booking": 0, "no_transaksi": 0, "pelanggan": ""}


def sekarang():
    """Waktu sistem = waktu asli + selisih (untuk fitur simulasi tanggal)."""
    return datetime.now() + sistem["selisih"]


def format_tanggal(tgl):
    return f"{NAMA_HARI[tgl.weekday()]}, {tgl.day} {NAMA_BULAN[tgl.month - 1]} {tgl.year}"


def format_waktu(dt):
    return f"{format_tanggal(dt)}, pukul {dt.strftime('%H:%M:%S')}"


def rupiah(angka):
    return "Rp " + f"{angka:,.0f}".replace(",", ".")


def garis(karakter="="):
    print(karakter * LEBAR)


def tampil_waktu_sekarang():
    sekarang_ini = sekarang()
    print(f"Hari/Tanggal : {format_tanggal(sekarang_ini)}")
    print(f"Jam          : {sekarang_ini.strftime('%H:%M:%S')}")


def input_angka(pesan, minimum, maksimum):
    """Minta angka bulat dalam rentang minimum..maksimum, ulangi sampai valid."""
    while True:
        try:
            nilai = int(input(pesan))
            if minimum <= nilai <= maksimum:
                return nilai
            print(f"Input harus antara {minimum} sampai {maksimum}!")
        except ValueError:
            print("Error: input harus berupa angka bulat!")


def input_ya_tidak(pesan):
    while True:
        jawab = input(pesan).strip().lower()
        if jawab in ("y", "ya"):
            return True
        if jawab in ("n", "t", "tidak"):
            return False
        print("Jawab dengan 'y' (ya) atau 'n' (tidak)!")


def input_teks(pesan):
    while True:
        teks = input(pesan).strip()
        if teks != "":
            return teks
        print("Input tidak boleh kosong!")


def input_format_waktu(pesan, pola, contoh):
    while True:
        teks = input(pesan).strip()
        try:
            return datetime.strptime(teks, pola)
        except ValueError:
            print(f"Format salah! Gunakan format {contoh}.")


def buat_tanggal_penuh():
    """Pilih 6 tanggal acak dalam 30 hari ke depan sebagai tanggal yang sudah penuh."""
    hari_ini = sekarang().date()
    kandidat = [hari_ini + timedelta(days=i) for i in range(1, 31)]
    return sorted(random.sample(kandidat, 6))


def tampil_tanggal_penuh():
    print("Tanggal yang sudah PENUH (tidak bisa dipesan):")
    for tgl in tanggal_penuh:
        print(f"  - {tgl.strftime('%d-%m-%Y')} ({NAMA_HARI[tgl.weekday()]})")


def jadwal_bentrok(tgl, jam, abaikan_id=None):
    """True jika tanggal+jam sudah dipakai pesanan lain (keranjang / riwayat aktif)."""
    semua = list(keranjang)
    for trx in riwayat:
        semua.extend(trx["item"])
    for item in semua:
        if item["id"] == abaikan_id or item["status"] == "Dibatalkan":
            continue
        if item["tanggal"] == tgl and item["jam"] == jam:
            return True
    return False


def input_jadwal(abaikan_id=None):
    """Minta tanggal & jam sesi dengan validasi lengkap. Mengembalikan (tanggal, jam)."""
    tampil_tanggal_penuh()
    print(f"Jam operasional sesi: {JAM_BUKA:02d}:00 - {JAM_TUTUP:02d}:00 (jam mulai maksimal {JAM_TUTUP:02d}:00)")
    while True:
        tgl = input_format_waktu("Tanggal sesi (DD-MM-YYYY): ", "%d-%m-%Y", "DD-MM-YYYY").date()
        if tgl < sekarang().date():
            print("Tanggal sudah lewat! Pilih hari ini atau setelahnya.")
        elif tgl in tanggal_penuh:
            print("Maaf, tanggal tersebut sudah penuh. Pilih tanggal lain.")
        else:
            break
    while True:
        waktu = input_format_waktu("Jam mulai sesi (HH:MM): ", "%H:%M", "HH:MM")
        menit = waktu.hour * 60 + waktu.minute
        jam = waktu.strftime("%H:%M")
        if menit < JAM_BUKA * 60 or menit > JAM_TUTUP * 60:
            print(f"Di luar jam operasional! Pilih jam {JAM_BUKA:02d}:00 sampai {JAM_TUTUP:02d}:00.")
        elif tgl == sekarang().date() and jam <= sekarang().strftime("%H:%M"):
            print("Jam tersebut sudah lewat untuk hari ini!")
        elif jadwal_bentrok(tgl, jam, abaikan_id):
            print("Jam tersebut sudah dibooking pelanggan lain. Pilih jam lain.")
        else:
            return tgl, jam


def tampil_daftar_paket():
    print("\n--- DAFTAR PAKET ---")
    for nomor, paket in paket_fotografi.items():
        reguler = paket["tipe"]["Reguler"]["harga"]
        vip = paket["tipe"]["VIP"]["harga"]
        print(f"{nomor}. {paket['nama']:<18} Reguler {rupiah(reguler):<14} | VIP {rupiah(vip)}")


def tampil_detail_tipe(paket):
    print(f"\n--- Pilihan Tipe untuk {paket['nama']} ---")
    nomor = 1
    for nama_tipe, data in paket["tipe"].items():
        print(f"{nomor}. {nama_tipe} - {rupiah(data['harga'])}")
        for fas in data["fasilitas"]:
            print(f"     * {fas}")
        nomor += 1


def hitung_diskon(kode, tipe, subtotal):
    """Mengembalikan (diskon, pesan). diskon = 0 jika voucher tidak berlaku."""
    if kode not in voucher_diskon:
        return 0, "Kode voucher tidak ditemukan."
    data = voucher_diskon[kode]
    if data["khusus"] is not None and data["khusus"] != tipe:
        return 0, f"Voucher {kode} hanya berlaku untuk paket {data['khusus']}."
    if data["jenis"] == "persen":
        diskon = subtotal * data["nilai"] // 100
    else:
        diskon = data["nilai"]
    diskon = min(diskon, subtotal)
    return diskon, f"Voucher {kode} berhasil dipakai!"


def tawarkan_voucher(tipe, subtotal):
    """Tampilkan daftar voucher lalu minta kode. Mengembalikan (kode, diskon)."""
    print("\n--- VOUCHER DISKON TERSEDIA ---")
    for kode, data in voucher_diskon.items():
        print(f"  {kode:<9}: {data['ket']}")
    while True:
        kode = input("Masukkan kode voucher (kosongkan untuk lewati): ").strip().upper()
        if kode == "":
            return "-", 0
        diskon, pesan = hitung_diskon(kode, tipe, subtotal)
        print(pesan)
        if diskon > 0:
            return kode, diskon


def pesan_paket():
    tampil_daftar_paket()
    nomor = input_angka("\nMasukkan nomor paket (0 = batal): ", 0, len(paket_fotografi))
    if nomor == 0:
        print("Pemesanan dibatalkan.")
        return
    paket = paket_fotografi[nomor]

    tampil_detail_tipe(paket)
    daftar_tipe = list(paket["tipe"].keys())
    pilih_tipe = input_angka("Pilih tipe (0 = batal): ", 0, len(daftar_tipe))
    if pilih_tipe == 0:
        print("Pemesanan dibatalkan.")
        return
    tipe = daftar_tipe[pilih_tipe - 1]
    harga_paket = paket["tipe"][tipe]["harga"]

    print("\n--- JADWAL SESI ---")
    tgl, jam = input_jadwal()

    print(f"\n--- BIAYA TAMBAHAN untuk {paket['nama']} ({tipe}) ---")
    tambahan = []
    for opsi in biaya_tambahan:
        if input_ya_tidak(f"Tambah {opsi['nama']} (+{rupiah(opsi['harga'])})? (y/n): "):
            tambahan.append(opsi)
    subtotal = harga_paket + sum(opsi["harga"] for opsi in tambahan)
    print(f"Subtotal sebelum diskon: {rupiah(subtotal)}")

    kode, diskon = tawarkan_voucher(tipe, subtotal)

    sistem["no_booking"] += 1
    item = {
        "id": f"BK-{sistem['no_booking']:03d}",
        "paket": paket["nama"], "tipe": tipe,
        "tanggal": tgl, "jam": jam,
        "harga_paket": harga_paket, "tambahan": tambahan,
        "voucher": kode, "diskon": diskon,
        "total": subtotal - diskon,
        "dipesan": sekarang(), "status": "Aktif",
    }
    keranjang.append(item)

    print("\n" + "=" * LEBAR)
    print("PEMESANAN BERHASIL DITAMBAHKAN KE KERANJANG".center(LEBAR))
    garis()
    print(f"Booking ID   : {item['id']}  (pesanan ke-{sistem['no_booking']})")
    print(f"Dipesan pada : {format_waktu(item['dipesan'])}")
    print(f"Paket        : {item['paket']} ({item['tipe']})")
    print(f"Jadwal sesi  : {format_tanggal(tgl)}, pukul {jam}")
    print(f"Total        : {rupiah(item['total'])}")
    garis()


def tampil_item(item, nomor=None):
    awal = f"{nomor}. " if nomor is not None else ""
    print(f"{awal}[{item['id']}] {item['paket']} ({item['tipe']})")
    print(f"     Jadwal   : {format_tanggal(item['tanggal'])}, pukul {item['jam']}")
    if item["tambahan"]:
        print("     Tambahan : " + ", ".join(opsi["nama"] for opsi in item["tambahan"]))
    if item["voucher"] != "-":
        print(f"     Voucher  : {item['voucher']} (hemat {rupiah(item['diskon'])})")
    print(f"     Harga    : {rupiah(item['total'])}")


def tampil_keranjang():
    """Menampilkan isi keranjang + hari/tanggal/jam. Mengembalikan total."""
    print("\n--- KERANJANG PESANAN ---")
    tampil_waktu_sekarang()
    garis("-")
    if len(keranjang) == 0:
        print("Keranjang Anda masih kosong.")
        return 0
    total = 0
    for i in range(len(keranjang)):
        tampil_item(keranjang[i], i + 1)
        total += keranjang[i]["total"]
    garis("-")
    print(f"TOTAL KERANJANG : {rupiah(total)}")
    return total


def kelola_keranjang():
    while True:
        tampil_keranjang()
        if len(keranjang) == 0:
            return
        print("\n1. Hapus satu pesanan")
        print("2. Kosongkan keranjang")
        print("3. Ubah jadwal pesanan")
        print("0. Kembali ke menu utama")
        pilihan = input_angka("Pilih (0-3): ", 0, 3)
        if pilihan == 0:
            return
        elif pilihan == 1:
            nomor = input_angka("Nomor pesanan yang dihapus (0 = batal): ", 0, len(keranjang))
            if nomor != 0 and input_ya_tidak(f"Yakin hapus {keranjang[nomor - 1]['id']}? (y/n): "):
                terhapus = keranjang.pop(nomor - 1)
                print(f"Pesanan {terhapus['id']} berhasil dihapus dari keranjang.")
        elif pilihan == 2:
            if input_ya_tidak("Yakin kosongkan seluruh keranjang? (y/n): "):
                keranjang.clear()
                print("Keranjang berhasil dikosongkan.")
        else:
            nomor = input_angka("Nomor pesanan yang diubah jadwalnya (0 = batal): ", 0, len(keranjang))
            if nomor != 0:
                item = keranjang[nomor - 1]
                item["tanggal"], item["jam"] = input_jadwal(item["id"])
                print(f"Jadwal {item['id']} berhasil diubah.")


def cetak_faktur(trx):
    print("\n" + "=" * LEBAR)
    print("FAKTUR / NOTA PEMESANAN JASA FOTOGRAFI".center(LEBAR))
    garis()
    print(f"No. Transaksi : {trx['id']}")
    print(f"Pelanggan     : {trx['pelanggan']}")
    print(f"Waktu bayar   : {format_waktu(trx['waktu'])}")
    garis("-")
    for item in trx["item"]:
        print(f"[{item['id']}] {item['paket']} ({item['tipe']}) - Status: {item['status']}")
        print(f"   Jadwal : {format_tanggal(item['tanggal'])}, pukul {item['jam']}")
        print(f"   {'Harga paket':<36}{rupiah(item['harga_paket']):>18}")
        for opsi in item["tambahan"]:
            print(f"   {'+ ' + opsi['nama']:<36}{rupiah(opsi['harga']):>18}")
        if item["diskon"] > 0:
            print(f"   {'Diskon (' + item['voucher'] + ')':<36}{'- ' + rupiah(item['diskon']):>18}")
        print(f"   {'Subtotal':<36}{rupiah(item['total']):>18}")
    garis("-")
    print(f"{'TOTAL':<39}{rupiah(trx['total']):>18}")
    print(f"{'DIBAYAR':<39}{rupiah(trx['dibayar']):>18}")
    print(f"{'KEMBALIAN':<39}{rupiah(trx['kembalian']):>18}")
    garis()
    print("Terima kasih telah menggunakan jasa kami!".center(LEBAR))
    garis()


def cetak_bukti_refund(total, terbayar):
    """Bukti pengembalian dana saat pelanggan membatalkan setelah membayar sebagian."""
    sisa = total - terbayar
    print("\n" + "=" * LEBAR)
    print("BUKTI PENGEMBALIAN DANA (REFUND)".center(LEBAR))
    garis()
    print(f"Pelanggan          : {sistem['pelanggan']}")
    print(f"Waktu pembatalan   : {format_waktu(sekarang())}")
    garis("-")
    print(f"{'Total tagihan':<30}{rupiah(total):>20}")
    print(f"{'Uang yang sudah dibayar':<30}{rupiah(terbayar):>20}")
    print(f"{'Kekurangan bayar':<30}{rupiah(sisa):>20}")
    garis("-")
    print(f"{'UANG DIKEMBALIKAN':<30}{rupiah(terbayar):>20}")
    garis()
    print("Alasan: pembayaran belum lunas dan pelanggan membatalkan checkout.")
    print("Seluruh uang yang sudah dibayarkan dikembalikan kepada pelanggan.")
    print("Pesanan tetap tersimpan di keranjang.")
    garis()


def checkout():
    if len(keranjang) == 0:
        print("\nKeranjang kosong. Silakan lakukan pemesanan terlebih dahulu.")
        return
    total = tampil_keranjang()
    print(f"\nTotal yang harus dibayar: {rupiah(total)}")

    if not input_ya_tidak("Lanjutkan ke pembayaran? (y/n): "):
        print("Checkout dibatalkan. Pesanan tetap tersimpan di keranjang.")
        return

    terbayar = 0
    sisa = total
    while sisa > 0:
        print(f"\nSisa tagihan: {rupiah(sisa)}")
        bayar = input_angka("Masukkan nominal pembayaran (0 = batalkan checkout): Rp ", 0, 10 ** 12)
        if bayar == 0:
            if terbayar > 0:
                # Sudah bayar sebagian lalu batal -> uang dikembalikan + bukti refund
                cetak_bukti_refund(total, terbayar)
            else:
                print("Checkout dibatalkan. Belum ada pembayaran.")
                print("Pesanan tetap tersimpan di keranjang.")
            return
        terbayar += bayar
        sisa = total - terbayar
        if sisa > 0:
            print(f"Uang Anda kurang {rupiah(sisa)}. Silakan tambah pembayaran atau masukkan 0 untuk membatalkan.")

    kembalian = terbayar - total
    sistem["no_transaksi"] += 1
    transaksi = {
        "id": f"TRX-{sistem['no_transaksi']:03d}",
        "pelanggan": sistem["pelanggan"],
        "waktu": sekarang(),
        "item": keranjang[:],
        "total": total, "dibayar": terbayar, "kembalian": kembalian,
    }
    riwayat.append(transaksi)
    keranjang.clear()
    if kembalian == 0:
        print("\nPembayaran berhasil. Uang Anda pas!")
    else:
        print(f"\nPembayaran berhasil. Kembalian Anda: {rupiah(kembalian)}")
    cetak_faktur(transaksi)


def lihat_riwayat():
    print("\n--- RIWAYAT TRANSAKSI ---")
    tampil_waktu_sekarang()
    garis("-")
    if len(riwayat) == 0:
        print("Belum ada transaksi.")
        return
    for trx in riwayat:
        print(f"{trx['id']} | {format_waktu(trx['waktu'])} | {trx['pelanggan']}")
        for item in trx["item"]:
            print(f"   - [{item['id']}] {item['paket']} ({item['tipe']}) | "
                  f"{item['tanggal'].strftime('%d-%m-%Y')} {item['jam']} | "
                  f"{rupiah(item['total'])} | {item['status']}")
        print(f"   Total dibayar: {rupiah(trx['total'])}")
        garis("-")
    print(f"Jumlah transaksi: {len(riwayat)}")
    nomor = input_angka("Cetak ulang faktur nomor ke- (0 = kembali): ", 0, len(riwayat))
    if nomor != 0:
        cetak_faktur(riwayat[nomor - 1])


def ubah_tanggal_sistem():
    print("\n--- UBAH TANGGAL SISTEM (SIMULASI) ---")
    print(f"Waktu sistem saat ini: {format_waktu(sekarang())}")
    tgl = input_format_waktu("Tanggal baru (DD-MM-YYYY): ", "%d-%m-%Y", "DD-MM-YYYY")
    jam = input_format_waktu("Jam baru (HH:MM): ", "%H:%M", "HH:MM")
    target = datetime(tgl.year, tgl.month, tgl.day, jam.hour, jam.minute)
    sistem["selisih"] = target - datetime.now()
    print(f"Waktu sistem sekarang: {format_waktu(sekarang())}")


def tampil_menu():
    print("\n" + "=" * LEBAR)
    print("ABADI FOTOGRAFI".center(LEBAR))
    garis()
    tampil_waktu_sekarang()
    print(f"Pelanggan    : {sistem['pelanggan']}")
    garis("-")
    print("1. Lihat Daftar Paket")
    print("2. Pesan Paket")
    print("3. Lihat / Kelola Keranjang")
    print("4. Checkout dan Pembayaran")
    print("5. Riwayat Transaksi")
    print("6. Ubah Tanggal Sistem (Simulasi)")
    print("7. Keluar")
    garis()


tanggal_penuh.extend(buat_tanggal_penuh())
print("Selamat datang di layanan jasa fotografi kami!")
sistem["pelanggan"] = input_teks("Masukkan nama Anda: ")

while True:
    tampil_menu()
    pilihan = input_angka("Pilih menu (1-7): ", 1, 7)

    if pilihan == 1:
        tampil_daftar_paket()
    elif pilihan == 2:
        pesan_paket()
    elif pilihan == 3:
        kelola_keranjang()
    elif pilihan == 4:
        checkout()
    elif pilihan == 5:
        lihat_riwayat()
    elif pilihan == 6:
        ubah_tanggal_sistem()
    else:
        if len(keranjang) > 0 and not input_ya_tidak(
                f"Masih ada {len(keranjang)} pesanan di keranjang. Yakin keluar? (y/n): "):
            continue
        print("Terima kasih telah menggunakan layanan jasa fotografi kami!")
        break
    