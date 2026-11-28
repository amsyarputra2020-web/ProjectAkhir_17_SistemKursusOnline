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

nama_bulan = [
    "Januari", "Februari", "Maret", "April", "Mei", "Juni",
    "Juli", "Agustus", "September", "Oktober", "November", "Desember"
]

def tambah_bulan(tgl, n):
    indeks = tgl.month - 1 + n
    tahun = tgl.year + indeks // 12
    bulan = indeks % 12 + 1
    hari = min(tgl.day, calendar.monthrange(tahun, bulan)[1])
    return date(tahun, bulan, hari)
def format_tanggal(tgl):
    return f"{tgl.day} {nama_bulan[tgl.month - 1]} {tgl.year}"


# Setiap pelajaran memiliki ID, nama, harga per bulan, dan bidang.
pelajaran = {
    1: ("Fisika", 150000, "IPA"),
    2: ("Kimia", 150000, "IPA"),
    3: ("Biologi", 150000, "IPA"),
    4: ("Bahasa Inggris TL", 120000, "IPA"),
    5: ("Excel", 100000, "Komputer"),
    6: ("Word", 100000, "Komputer"),
    7: ("Python Dasar", 150000, "Komputer"),
    8: ("Jaringan Komputer", 200000, "Komputer"),
    9: ("Sosiologi", 120000, "IPS"),
    10: ("Ekonomi", 120000, "IPS"),
    11: ("Sejarah", 120000, "IPS"),
}

bidang_pelajaran = {
    1: "IPA",
    2: "Komputer",
    3: "IPS"
}

siswa = {}
min_bulan_diskon = 3
persen_diskon = 10


def hitung_biaya(harga, bulan):
    total = harga * bulan
    potongan = total * persen_diskon // 100 if bulan >= min_bulan_diskon else 0
    return total, potongan, total - potongan


def tampil_biaya(harga, bulan, label="Total"):
    total, potongan, bayar = hitung_biaya(harga, bulan)
    if potongan:
        print(f"Harga awal : Rp{total:,}")
        print(f"Diskon     : -Rp{potongan:,}")
    print(f"{label:<14}: Rp{bayar:,}")


def input_angka(teks):
    try:
        return int(input(teks))
    except ValueError:
        return None

def input_id(teks):
    return input(teks).strip().lower()

def tampil_identitas(id_siswa, data):
    """Menampilkan identitas siswa pada setiap output yang terkait dengan siswa."""
    print(f"ID Siswa : {id_siswa}")
    print(f"Nama     : {data['nama']}")


def pilih_bidang():
    print("\nPilih Bidang Pelajaran:")
    print("1. IPA")
    print("2. Komputer")
    print("3. IPS")
    nomor = input_angka("Pilih bidang: ")

    if nomor not in bidang_pelajaran:
        print("Pilihan bidang tidak valid.")
        return None

    return bidang_pelajaran[nomor]


def tampil_pelajaran(bidang):
    print(f"\nDaftar Pelajaran Bidang {bidang}:")
    print(f"{'ID':<5}{'Pelajaran':<25}{'Harga/bulan':>15}")
    print("-" * 45)

    for id_p, (nama, harga, nama_bidang) in pelajaran.items():
        if nama_bidang == bidang:
            print(f"{id_p:<5}{nama:<25}{harga:>15,}")


def pilih_pelajaran(bidang, pesan="Pilih ID pelajaran: "):
    tampil_pelajaran(bidang)
    id_p = input_angka(pesan)

    if id_p not in pelajaran or pelajaran[id_p][2] != bidang:
        print("ID pelajaran tidak valid untuk bidang tersebut.")
        return None

    return id_p


def buat_kursus(id_p, bulan):
    mulai = date.today()
    return {
        "pelajaran": id_p,
        "bulan": bulan,
        "mulai": mulai,
        "berakhir": tambah_bulan(mulai, bulan),
    }


def pendaftaran():
    print("\n--- PENDAFTARAN SISWA BARU ---")
    nama = input("Nama siswa : ").strip()

    if not nama:
        print("Nama tidak boleh kosong.")
        return

    bidang = pilih_bidang()
    if bidang is None:
        return

    id_p = pilih_pelajaran(bidang)
    if id_p is None:
        return

    bulan = input_angka("Lama kursus (bulan): ")
    if not bulan or bulan < 1:
        print("Jumlah bulan tidak valid.")
        return

    id_siswa = buat_id_unik()
    id_kursus = buat_id_unik()
    kursus = buat_kursus(id_p, bulan)
    siswa[id_siswa] = {"nama": nama, "kursus": {id_kursus: kursus}}

    nama_p, harga, _ = pelajaran[id_p]
    print("\nPendaftaran berhasil!")
    tampil_identitas(id_siswa, siswa[id_siswa])
    print(f"ID Kursus      : {id_kursus}")
    print(f"Bidang         : {bidang}")
    print(f"Pelajaran      : {nama_p}")
    print(f"Periode        : {bulan} bulan")
    print(f"Tgl daftar     : {format_tanggal(kursus['mulai'])}")
    print(f"Berlaku sampai : {format_tanggal(kursus['berakhir'])}")
    tampil_biaya(harga, bulan, "Total")


def tampil_kursus_siswa(id_siswa, data):
    tampil_identitas(id_siswa, data)
    print("Kursus yang diambil:")

    for id_k, k in data["kursus"].items():
        nama_p, _, bidang = pelajaran[k["pelajaran"]]
        print(
            f"- ID Kursus: {id_k} | {bidang} | {nama_p} "
            f"({k['bulan']} bulan)"
        )

def tambah_kursus():
    print("\n--- TAMBAH KURSUS BARU ---")
    id_siswa = input_id("Masukkan ID siswa: ")
    if id_siswa not in siswa:
        print("ID siswa tidak ditemukan. Silakan daftar dulu.")
        return

    data = siswa[id_siswa]
    print("\nData siswa:")
    tampil_kursus_siswa(id_siswa, data)

    print("\n1. Perpanjang kursus yang sudah ada")
    print("2. Tambah pelajaran lain")
    pilih = input("Pilih: ").strip()

    if pilih == "1":
        id_k = input_id("Masukkan ID kursus yang diperpanjang: ")
        if id_k not in data["kursus"]:
            print("ID kursus tidak ditemukan.")
            return

        tambah = input_angka("Tambah berapa bulan: ")
        if not tambah or tambah < 1:
            print("Jumlah bulan tidak valid.")
            return

        k = data["kursus"][id_k]
        k["bulan"] += tambah
        k["berakhir"] = tambah_bulan(k["berakhir"], tambah)
        nama_p, harga, bidang = pelajaran[k["pelajaran"]]

        print("\nPerpanjangan berhasil!")
        tampil_identitas(id_siswa, data)
        print(f"ID Kursus      : {id_k}")
        print(f"Bidang         : {bidang}")
        print(f"Pelajaran      : {nama_p}")
        print(f"Durasi terbaru : {k['bulan']} bulan")
        print(f"Berlaku sampai : {format_tanggal(k['berakhir'])}")
        tampil_biaya(harga, tambah, "Biaya tambahan")

    elif pilih == "2":
        bidang = pilih_bidang()
        if bidang is None:
            return

        id_p = pilih_pelajaran(bidang, "Pilih ID pelajaran baru: ")
        if id_p is None:
            return

        if any(k["pelajaran"] == id_p for k in data["kursus"].values()):
            print("Pelajaran itu sudah kamu ambil.")
            return

        bulan = input_angka("Lama kursus (bulan): ")
        if not bulan or bulan < 1:
            print("Jumlah bulan tidak valid.")
            return

        id_kursus = buat_id_unik()
        kursus = buat_kursus(id_p, bulan)
        data["kursus"][id_kursus] = kursus
        nama_p, harga, _ = pelajaran[id_p]

        print("\nKursus berhasil ditambahkan!")
        tampil_identitas(id_siswa, data)
        print(f"ID Kursus      : {id_kursus}")
        print(f"Bidang         : {bidang}")
        print(f"Pelajaran      : {nama_p}")
        print(f"Durasi         : {bulan} bulan")
        print(f"Tgl daftar     : {format_tanggal(kursus['mulai'])}")
        print(f"Berlaku sampai : {format_tanggal(kursus['berakhir'])}")
        tampil_biaya(harga, bulan, "Biaya")

    else:
        print("Pilihan tidak valid.")


def lihat_kursus():
    print("\n--- RIWAYAT KURSUS ---")
    id_siswa = input_id("Masukkan ID siswa: ")

    if id_siswa not in siswa:
        print("ID siswa tidak ditemukan.")
        return

    data = siswa[id_siswa]
    hari_ini = date.today()

    print()
    tampil_identitas(id_siswa, data)
    print(f"Jumlah kursus: {len(data['kursus'])}")

    for no, (id_k, k) in enumerate(data["kursus"].items(), start=1):
        nama_p, _, bidang = pelajaran[k["pelajaran"]]
        if k["berakhir"] >= hari_ini:
            sisa = (k["berakhir"] - hari_ini).days
            status = f"AKTIF (sisa {sisa} hari)"
        else:
            status = "SUDAH BERAKHIR"

        print(f"\n{no}. {nama_p}")
        print(f"   ID Siswa      : {id_siswa}")
        print(f"   ID Kursus     : {id_k}")
        print(f"   Bidang        : {bidang}")
        print(f"   Lama          : {k['bulan']} bulan")
        print(f"   Mulai         : {format_tanggal(k['mulai'])}")
        print(f"   Berlaku sampai: {format_tanggal(k['berakhir'])}")
        print(f"   Status        : {status}")


def ubah_kursus():
    print("\n--- UBAH KURSUS ---")
    id_siswa = input_id("Masukkan ID siswa: ")

    if id_siswa not in siswa:
        print("ID siswa tidak ditemukan.")
        return

    data = siswa[id_siswa]
    print("\nData siswa:")
    tampil_kursus_siswa(id_siswa, data)

    id_k = input_id("\nMasukkan ID kursus yang ingin diubah: ")
    if id_k not in data["kursus"]:
        print("ID kursus tidak ditemukan.")
        return

    k = data["kursus"][id_k]
    pelajaran_lama = k["pelajaran"]
    nama_lama, _, bidang_lama = pelajaran[pelajaran_lama]

    print("\nPilih bidang pelajaran pengganti.")
    bidang = pilih_bidang()
    if bidang is None:
        return

    id_p = pilih_pelajaran(bidang, "Pilih ID pelajaran pengganti: ")
    if id_p is None:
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

    nama_baru, _, bidang_baru = pelajaran[id_p]
    k["pelajaran"] = id_p

    print("\nKursus berhasil diperbarui!")
    tampil_identitas(id_siswa, data)
    print(f"ID Kursus           : {id_k}")
    print(f"Bidang sebelumnya   : {bidang_lama}")
    print(f"Pelajaran sebelumnya: {nama_lama}")
    print(f"Bidang baru         : {bidang_baru}")
    print(f"Pelajaran baru      : {nama_baru}")
    print(f"Periode             : {k['bulan']} bulan")
    print(f"Tgl mulai           : {format_tanggal(k['mulai'])}")
    print(f"Berlaku sampai      : {format_tanggal(k['berakhir'])}")


def hapus_kursus():
    print("\n--- HAPUS KURSUS ---")
    id_siswa = input_id("Masukkan ID siswa: ")

    if id_siswa not in siswa:
        print("ID siswa tidak ditemukan.")
        return

    data = siswa[id_siswa]
    if not data["kursus"]:
        print("Siswa belum memiliki kursus.")
        return

    print("\nData siswa:")
    tampil_kursus_siswa(id_siswa, data)

    id_k = input_id("\nMasukkan ID kursus yang ingin dihapus: ")
    if id_k not in data["kursus"]:
        print("ID kursus tidak ditemukan.")
        return

    k = data["kursus"][id_k]
    nama_p, _, bidang = pelajaran[k["pelajaran"]]

    print("\nDetail kursus yang akan dihapus:")
    tampil_identitas(id_siswa, data)
    print(f"ID Kursus     : {id_k}")
    print(f"Bidang        : {bidang}")
    print(f"Nama pelajaran: {nama_p}")
    print(f"Durasi        : {k['bulan']} bulan")

    konfirmasi = input("\nYakin ingin menghapus kursus ini? (y/t): ").strip().lower()

    if konfirmasi == "y":
        del data["kursus"][id_k]
        print("\nKursus berhasil dihapus!")
        tampil_identitas(id_siswa, data)
        print(f"ID Kursus yang dihapus: {id_k}")
        print(f"Pelajaran             : {nama_p}")
    elif konfirmasi == "t":
        print("\nPenghapusan kursus dibatalkan.")
        tampil_identitas(id_siswa, data)
        print(f"ID Kursus: {id_k}")
    else:
        print("\nPilihan tidak valid. Kursus tidak dihapus.")
        tampil_identitas(id_siswa, data)
        print(f"ID Kursus: {id_k}")


while True:
    print("\n=== SELAMAT DATANG DI KURSUS ONLINE CIPUTRA ===")
    print("1. Pendaftaran / Tambah kursus")
    print("2. Lihat kursus")
    print("3. Ubah kursus")
    print("4. Hapus kursus")
    print("5. Keluar")

    pilih = input("Pilih menu: ").strip()

    if pilih == "1":
        print("\n1. Pendaftaran (siswa baru)")
        print("2. Tambah kursus (siswa lama)")
        sub = input("Pilih: ").strip()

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
        print("Terima kasih telah menggunakan Sistem Kursus Online!")
        break
    else:
        print("Pilihan tidak valid.")
