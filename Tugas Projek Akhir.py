import uuid
import calendar
from datetime import date
semua_id = set()
def buat_id_unik(panjang=5):
    while True:
        id_baru = uuid.uuid4().hex[:panjang]
        if id_baru not in semua_id:
            semua_id.add(id_baru)
            return id_baru
nama_bulan = ["Januari", "Februari", "Maret", "April", "Mei", "Juni",
              "Juli", "Agustus", "September", "Oktober", "November", "Desember"]
def tambah_bulan(tgl, n):
    """Tambah n bulan ke sebuah tanggal. Contoh: 31 Jan + 1 bulan = 28/29 Feb."""
    indeks = tgl.month - 1 + n
    tahun = tgl.year + indeks // 12
    bulan = indeks % 12 + 1
    hari = min(tgl.day, calendar.monthrange(tahun, bulan)[1])
    return date(tahun, bulan, hari)
def format_tanggal(tgl):
    """Ubah date jadi teks, contoh: 24 November 2026."""
    return f"{tgl.day} {nama_bulan[tgl.month - 1]} {tgl.year}"
pelajaran = {
    1: ("Python Dasar", 150000),
    2: ("Bahasa Inggris", 120000),
    3: ("Desain Grafis", 180000),
    4: ("Excel Dasar", 100000),
    5: ("Jaringan Komputer", 200000),
}
siswa = {}
min_bulan_diskon = 3      # minimal bulan untuk mendapat diskon
persen_diskon = 10        # besar diskon (%)
def hitung_biaya(harga, bulan):
    total = harga*bulan
    potongan = total*persen_diskon// 100 if bulan >= min_bulan_diskon else 0
    return total, potongan, total - potongan
def tampil_biaya(harga, bulan, label="Total"):
    total, potongan, bayar = hitung_biaya(harga, bulan)
    if potongan:
        print(f"Harga awal : Rp{total:,}")
        print(f"Diskon     : -Rp{potongan:,}")
    print(f"{label:<14}: Rp{bayar:,}")
def tampil_pelajaran():
    print("\nDaftar Pelajaran:")
    print(f"{'No':<4}{'Pelajaran':<22}{'Harga/bulan':>12}")
    print("-" * 38)
    for id_p, (nama, harga) in pelajaran.items():
        print(f"{id_p:<4}{nama:<22}{harga:>12,}")
def input_angka(teks):
    try:
        return int(input(teks))
    except ValueError:
        return None
def input_id(teks):
    """ID dibaca tanpa peduli huruf besar/kecil dan spasi."""
    return input(teks).strip().lower()
def buat_kursus(id_p, bulan):
    """Buat data kursus baru yang dimulai hari ini."""
    mulai = date.today()
    return {
        "pelajaran": id_p,
        "bulan": bulan,
        "mulai": mulai,
        "berakhir": tambah_bulan(mulai, bulan),
    }
def pendaftaran():
    print("\n--- PENDAFTARAN BARU ---")
    nama = input("Nama siswa : ").strip()
    if not nama:
        print("Nama tidak boleh kosong.")
        return
    tampil_pelajaran()
    id_p = input_angka("Pilih nomor pelajaran : ")
    if id_p not in pelajaran:
        print("Nomor pelajaran tidak valid.")
        return
    bulan = input_angka("Lama kursus (bulan) : ")
    if not bulan or bulan < 1:
        print("Jumlah bulan tidak valid.")
        return
    id_siswa = buat_id_unik()
    id_kursus = buat_id_unik(panjang=5)
    kursus = buat_kursus(id_p, bulan)
    siswa[id_siswa] = {"nama": nama, "kursus": {id_kursus: kursus}}
    nama_p, harga = pelajaran[id_p]
    print("\nPendaftaran berhasil!")
    print(f"ID Siswa       : {id_siswa}")
    print(f"Nama           : {nama}")
    print(f"ID Kursus      : {id_kursus}")
    print(f"Pelajaran      : {nama_p}")
    print(f"Periode        : {bulan} bulan")
    print(f"Tgl daftar     : {format_tanggal(kursus['mulai'])}")
    print(f"Berlaku sampai : {format_tanggal(kursus['berakhir'])}")
    tampil_biaya(harga, bulan, "Total")

def tambah_kursus():
    print("\n--- TAMBAH KURSUS BARU ---")
    id_siswa = input_id("Masukkan ID siswa : ")
    if id_siswa not in siswa:
        print("ID siswa tidak ditemukan. Silakan daftar dulu.")
        return
    data = siswa[id_siswa]
    print(f"\nHalo, {data['nama']}! Kursus kamu saat ini:")
    for id_k, k in data["kursus"].items():
        print(f"[{id_k}] {pelajaran[k['pelajaran']][0]} - {k['bulan']} bulan "
              f"(sampai {format_tanggal(k['berakhir'])})")
    print("\n1. Perpanjang kursus yang sudah ada")
    print("2. Tambah pelajaran lain")
    pilih = input("Pilih: ")

    if pilih == "1":
        id_k = input_id("ID kursus yang diperpanjang : ")
        if id_k not in data["kursus"]:
            print("ID kursus tidak ditemukan.")
            return
        tambah = input_angka("Tambah berapa bulan : ")
        if not tambah or tambah < 1:
            print("Jumlah bulan tidak valid.")
            return
        k = data["kursus"][id_k]
        k["bulan"] += tambah
        k["berakhir"] = tambah_bulan(k["berakhir"], tambah)   # masa berlaku bertambah
        nama_p, harga = pelajaran[k["pelajaran"]]
        print(f"Berhasil! {nama_p} sekarang {k['bulan']} bulan.")
        print(f"Berlaku sampai: {format_tanggal(k['berakhir'])}")
        tampil_biaya(harga, tambah, "Biaya tambahan")
    elif pilih == "2":
        tampil_pelajaran()
        id_p = input_angka("Pilih nomor pelajaran baru : ")
        if id_p not in pelajaran:
            print("Nomor pelajaran tidak valid.")
            return
        if any(k["pelajaran"] == id_p for k in data["kursus"].values()):
            print("Pelajaran itu sudah kamu ambil. Pilih menu perpanjang.")
            return
        bulan = input_angka("Lama kursus (bulan) : ")
        if not bulan or bulan < 1:
            print("Jumlah bulan tidak valid.")
            return
        id_kursus = buat_id_unik(panjang=8)
        kursus = buat_kursus(id_p, bulan)
        data["kursus"][id_kursus] = kursus
        nama_p, harga = pelajaran[id_p]
        print(f"Berhasil menambah {nama_p} selama {bulan} bulan.")
        print(f"ID Kursus     : {id_kursus}")
        print(f"Tgl daftar    : {format_tanggal(kursus['mulai'])}")
        print(f"Berlaku sampai: {format_tanggal(kursus['berakhir'])}")
        tampil_biaya(harga, bulan, "Biaya")
    else:
        print("Pilihan tidak valid.")

def lihat_kursus():
    print("\n--- RIWAYAT KURSUS ---")
    id_siswa = input_id("Masukkan ID siswa : ")
    if id_siswa not in siswa:
        print("ID siswa tidak ditemukan.")
        return
    data = siswa[id_siswa]
    hari_ini = date.today()
    print(f"\nNama     : {data['nama']}")
    print(f"ID Siswa : {id_siswa}")
    print(f"Jumlah kursus: {len(data['kursus'])}")
    for no, (id_k, k) in enumerate(data["kursus"].items(), start=1):
        nama_p, harga = pelajaran[k["pelajaran"]]
        if k["berakhir"] >= hari_ini:
            sisa = (k["berakhir"] - hari_ini).days
            status = f"AKTIF (sisa {sisa} hari)"
        else:
            status = "SUDAH BERAKHIR"
        print(f"\n{no}. {nama_p}")
        print(f"   ID Kursus     : {id_k}")
        print(f"   Lama          : {k['bulan']} bulan")
        print(f"   Mulai         : {format_tanggal(k['mulai'])}")
        print(f"   Berlaku sampai: {format_tanggal(k['berakhir'])}")
        print(f"   Status        : {status}")

def ubah_kursus():
    print("\n--- UBAH KURSUS ---")
    id_siswa = input_id("Masukkan ID siswa : ")
    if id_siswa not in siswa:
        print("ID siswa tidak ditemukan.")
        return
    data = siswa[id_siswa]
    print(f"\nNama siswa : {data['nama']}")
    print("\nDaftar kursus:")
    for no, (id_k, k) in enumerate(data["kursus"].items(), start=1):
        nama_p = pelajaran[k["pelajaran"]][0]
        print(f"\n{no}. {nama_p}")
        print(f"   ID Kursus : {id_k}")
        print(f"   Durasi    : {k['bulan']} bulan")
    id_k = input_id("\nMasukkan ID kursus yang ingin diubah : ")
    if id_k not in data["kursus"]:
        print("ID kursus tidak ditemukan.")
        return
    k = data["kursus"][id_k]
    pelajaran_lama = k["pelajaran"]
    nama_lama = pelajaran[pelajaran_lama][0]
    print()
    tampil_pelajaran()
    id_p = input_angka("\nPilih pelajaran pengganti : ")
    if id_p not in pelajaran:
        print("Nomor pelajaran tidak valid.")
        return
    if id_p == pelajaran_lama:
        print("Pelajaran yang dipilih sama dengan sebelumnya.")
        return
    if any(
        kursus["pelajaran"] == id_p
        for id_kursus, kursus in data["kursus"].items()
        if id_kursus != id_k
    ):
        print("Pelajaran tersebut sudah kamu ambil.")
        return
    nama_baru = pelajaran[id_p][0]
    k["pelajaran"] = id_p
    print("\nKursus berhasil diperbarui!")
    print(f"Pelajaran sebelumnya : {nama_lama}")
    print(f"Pelajaran baru       : {nama_baru}")
    print(f"Durasi               : {k['bulan']} bulan")
    print(f"Tgl mulai            : {format_tanggal(k['mulai'])}")
    print(f"Berlaku sampai       : {format_tanggal(k['berakhir'])}")

def hapus_kursus():
    print("\n--- HAPUS KURSUS ---")
    id_siswa = input_id("Masukkan ID siswa : ")
    if id_siswa not in siswa:
        print("ID siswa tidak ditemukan.")
        return
    data = siswa[id_siswa]
    if not data["kursus"]:
        print("Siswa belum memiliki kursus.")
        return
    print(f"\nNama siswa : {data['nama']}")
    print("\nDaftar kursus:")
    for no, (id_k, k) in enumerate(data["kursus"].items(), start=1):
        nama_p = pelajaran[k["pelajaran"]][0]
        print(f"\n{no}. {nama_p}")
        print(f"   ID Kursus : {id_k}")
        print(f"   Durasi    : {k['bulan']} bulan")
    id_k = input_id("\nMasukkan ID kursus yang ingin dihapus : ")
    if id_k not in data["kursus"]:
        print("ID kursus tidak ditemukan.")
        return
    k = data["kursus"][id_k]
    nama_p = pelajaran[k["pelajaran"]][0]
    print("\nDetail kursus yang akan dihapus:")
    print(f"Nama pelajaran : {nama_p}")
    print(f"ID Kursus      : {id_k}")
    print(f"Durasi         : {k['bulan']} bulan")
    konfirmasi = input("\nYakin ingin menghapus kursus ini? (y/t): ").lower()
    if konfirmasi == "y":
        del data["kursus"][id_k]
        print(f"\nKursus {nama_p} berhasil dihapus!")
    elif konfirmasi == "t":
        print("\nPenghapusan kursus dibatalkan.")
    else:
        print("\nPilihan tidak valid. Kursus tidak dihapus.")

while True:
    print("\n=== SISTEM KURSUS ONLINE ===")
    print("1. Tambah kursus")
    print("2. Lihat kursus")
    print("3. Ubah kursus")
    print("4. Hapus kursus")
    print("5. Keluar")
    pilih = input("Pilih: ")
    if pilih == "1":
        print("\n1. Pendaftaran (siswa baru)")
        print("2. Tambah kursus baru (siswa lama)")
        sub = input("Pilih: ")
        if sub == "1":
            pendaftaran()
        elif sub == "2":
            tambah_kursus()
        else:
            print("Pilihan tidak valid.")
    elif pilih == "2":
        lihat_kursus()
    elif pilih == "3":
        ubah_kursus()
    elif pilih == "4":
        hapus_kursus()
    elif pilih == "5":
        print("Terima kasih!")
        break
    else:
        print("Pilihan tidak valid.")