# DAFTAR KATA BAHASA DAERAH (kamus milik sendiri)
# ---------------------------------------------------------------
DAFTAR_KATA_DAERAH = [
    "BATARA", "BULANG", "MEONG", "DOANG", "GALASI",
    "GINCU", "GOLLA", "SAPATU", "KALUKU", "GANGANG",
]
 
 
class KamusGenetika:
    """Menyimpan seluruh state proses GA supaya bisa dipakai
    ulang antar pilihan menu (populasi, fitness, seleksi, dst)."""
 
    def __init__(self, kamus):
        self.kamus = kamus
        self.target = None
        self.jumlah_individu = 0
        self.populasi = []
        self.nilai_fitness = []
        self.peluang = []
        self.batas_kumulatif = []
        self.hasil_seleksi = []
        self.hasil_crossover = []
        self.hasil_mutasi = []
 
    # -----------------------------------------------------------
    # FUNGSI BANTU
    # -----------------------------------------------------------
    @staticmethod
    def nilai_fitness_individu(individu, target):
        if len(individu) != len(target):
            return 0.0
        total_cocok = 0
        for huruf_individu, huruf_target in zip(individu, target):
            if huruf_individu == huruf_target:
                total_cocok += 1
        return total_cocok / len(target)
 
    # -----------------------------------------------------------
    # MENU 1: TAMPILKAN KAMUS
    # -----------------------------------------------------------
    def tampilkan_kamus(self):
        print("\n--- [Menu 1] Kamus Bahasa Makassar ---")
        for nomor, kata in enumerate(self.kamus, start=1):
            print(f"{nomor}. {kata}")
 
    # -----------------------------------------------------------
    # MENU 2: CARI KATA + INPUT POPULASI AWAL
    # -----------------------------------------------------------
    def cari_kata(self):
        print("\n--- [Menu 2] Cari Kata ---")
        kata_dicari = input("Masukkan kata dari kamus yang ingin dicari: ").strip().upper()
        kata_dicari = kata_dicari.replace("'", "").replace("`", "")
 
        if kata_dicari not in self.kamus:
            print(f"Kata '{kata_dicari}' TIDAK ADA di database kamus!")
            return
 
        self.target = kata_dicari
        print(f"Kata '{self.target}' DITEMUKAN di kamus dan diset sebagai TARGET.")
 
        print("\n--- Input Populasi Awal ---")
        try:
            self.jumlah_individu = int(input("Masukkan jumlah populasi (misal 5): "))
        except ValueError:
            print("Input jumlah populasi harus angka!")
            return
 
        populasi_baru = []
        panjang_target = len(self.target)
        for i in range(1, self.jumlah_individu + 1):
            individu = input(f"Masukkan Individu ke-{i} (panjang harus {panjang_target} huruf): ").strip().upper()
            while len(individu) != panjang_target:
                print(f"Error: Panjang harus {panjang_target} huruf!")
                individu = input(f"Masukkan ulang Individu ke-{i}: ").strip().upper()
            populasi_baru.append(individu)
 
        self.populasi = populasi_baru
        print("Populasi awal berhasil disimpan!")
 
    # -----------------------------------------------------------
    # MENU 3: JALANKAN GA OTOMATIS -> diarahkan manual (menu 4-9)
    # -----------------------------------------------------------
    def jalankan_ga_otomatis(self):
        print("\nPeringatan: Sesuai instruksi, silakan jalankan menu satu per satu "
              "(Menu 4 -> 5 -> 6 -> 7 -> 8 -> 9) untuk input manual.")
 
    # -----------------------------------------------------------
    # MENU 4: TAMPILKAN POPULASI
    # -----------------------------------------------------------
    def tampilkan_populasi(self):
        print("\n--- [Menu 4] Tampilkan Populasi Awal ---")
        if not self.populasi:
            print("Populasi kosong! Silakan set kata dan isi populasi di Menu 2 dahulu.")
            return
        for nomor, individu in enumerate(self.populasi, start=1):
            print(f"Individu {nomor}: {individu}")
 
    # -----------------------------------------------------------
    # MENU 5: HASIL FITNESS
    # -----------------------------------------------------------
    def hasil_fitness(self):
        print(f"\n--- [Menu 5] Hasil Nilai Fitness (Target: {self.target}) ---")
        if not self.populasi:
            print("Populasi belum diinput! Masuk ke Menu 2 dahulu.")
            return
 
        self.nilai_fitness = [
            self.nilai_fitness_individu(individu, self.target) for individu in self.populasi
        ]
        for nomor, individu in enumerate(self.populasi, start=1):
            fit = self.nilai_fitness[nomor - 1]
            print(f"Individu {nomor}: {individu} | Fitness = {fit:.2f}")
 
    # -----------------------------------------------------------
    # MENU 6: SELEKSI ROULETTE
    # -----------------------------------------------------------
    def seleksi_roulette(self):
        print("\n--- [Menu 6] Seleksi Roulette Wheel ---")
        if not self.populasi:
            print("Populasi belum ada!")
            return
 
        self.nilai_fitness = [
            self.nilai_fitness_individu(individu, self.target) for individu in self.populasi
        ]
        total_fitness = sum(self.nilai_fitness)
 
        if total_fitness == 0:
            self.peluang = [1 / self.jumlah_individu] * self.jumlah_individu
        else:
            self.peluang = [fit / total_fitness for fit in self.nilai_fitness]
 
        self.batas_kumulatif = []
        kumulatif = 0.0
        print("\nTabel Interval Kumulatif Manual Anda:")
        for i, p in enumerate(self.peluang):
            batas_bawah = kumulatif
            kumulatif += p
            self.batas_kumulatif.append((batas_bawah, kumulatif))
            print(f"Individu {i+1} ({self.populasi[i]}) -> Probabilitas: {p:.4f} "
                  f"| Interval: [{batas_bawah:.4f}, {kumulatif:.4f})")
 
        print("\n--- Masukkan Nilai Acak R Anda ---")
        self.hasil_seleksi = []
        for i in range(1, self.jumlah_individu + 1):
            r = self._minta_input_r(i)
 
            indeks_terpilih = 0
            for idx, (bawah, atas) in enumerate(self.batas_kumulatif):
                if bawah <= r < atas:
                    indeks_terpilih = idx
                    break
 
            individu_terpilih = self.populasi[indeks_terpilih]
            self.hasil_seleksi.append(individu_terpilih)
            print(f"-> r = {r} masuk ke interval Individu {indeks_terpilih+1} "
                  f"[{self.batas_kumulatif[indeks_terpilih][0]:.4f}, {self.batas_kumulatif[indeks_terpilih][1]:.4f}). "
                  f"Terpilih: {individu_terpilih}\n")
 
        print("Hasil Akhir Seleksi (Calon Induk):", self.hasil_seleksi)
 
    @staticmethod
    def _minta_input_r(nomor_urut):
        while True:
            try:
                r = float(input(f"Masukkan nilai r ke-{nomor_urut} (antara 0.0 sampai 1.0, misal 0.25): "))
                if 0.0 <= r <= 1.0:
                    return r
                print("Nilai r harus di antara 0.0 dan 1.0!")
            except ValueError:
                print("Harus berupa angka desimal!")
 
    # -----------------------------------------------------------
    # MENU 7: CROSS OVER
    # -----------------------------------------------------------
    def cross_over(self):
        print("\n--- [Menu 7] Proses Cross Over ---")
        if not self.hasil_seleksi:
            print("Lakukan seleksi di Menu 6 terlebih dahulu!")
            return
 
        print(f"Induk yang tersedia dari Menu 6: {self.hasil_seleksi}")
        self.hasil_crossover = []
        panjang_target = len(self.target)
 
        nomor_pasangan = 1
        i = 0
        while i < len(self.hasil_seleksi) - 1:
            induk1 = self.hasil_seleksi[i]
            induk2 = self.hasil_seleksi[i + 1]
            print(f"\nPasangan {nomor_pasangan}: {induk1} x {induk2}")
 
            mau_crossover = input("Apakah terjadi crossover? (y/n): ").strip().lower()
            if mau_crossover == "y":
                try:
                    titik_potong = int(input(f"Masukkan titik potong (1 sampai {panjang_target-1}): "))
                    anak1 = induk1[:titik_potong] + induk2[titik_potong:]
                    anak2 = induk2[:titik_potong] + induk1[titik_potong:]
                    print(f"Hasil Crossover -> Anak: {anak1} dan {anak2}")
                except ValueError:
                    print("Input harus angka! Default tanpa crossover.")
                    anak1, anak2 = induk1, induk2
            else:
                anak1, anak2 = induk1, induk2
                print("Tidak terjadi crossover. Anak sama dengan induk.")
 
            self.hasil_crossover.extend([anak1, anak2])
            nomor_pasangan += 1
            i += 2
 
        if len(self.hasil_seleksi) % 2 != 0:
            individu_sisa = self.hasil_seleksi[-1]
            print(f"\nIndividu ganjil terakhir ({individu_sisa}) langsung lolos tanpa crossover.")
            self.hasil_crossover.append(individu_sisa)
 
        print("\nHasil Keturunan Crossover:", self.hasil_crossover)
 
    # -----------------------------------------------------------
    # MENU 8: MUTASI
    # -----------------------------------------------------------
    def mutasi(self):
        print("\n--- [Menu 8] Proses Mutasi ---")
        if not self.hasil_crossover:
            print("Lakukan crossover di Menu 7 terlebih dahulu!")
            return
 
        panjang_target = len(self.target)
        self.hasil_mutasi = []
 
        for nomor, individu in enumerate(self.hasil_crossover, start=1):
            print(f"\nKromosom Anak ke-{nomor}: {individu}")
            mau_mutasi = input("Apakah anak ini mengalami mutasi? (y/n): ").strip().lower()
 
            if mau_mutasi == "y":
                huruf_individu = list(individu)
                try:
                    posisi = int(input(f"Masukkan posisi karakter yang mutasi (1 sampai {panjang_target}): "))
                    huruf_baru = input("Masukkan huruf pengganti (1 huruf kapital): ").strip().upper()
 
                    huruf_lama = huruf_individu[posisi - 1]
                    huruf_individu[posisi - 1] = huruf_baru
                    individu_hasil = "".join(huruf_individu)
                    print(f"Hasil Mutasi: {individu} -> posisi {posisi} "
                          f"({huruf_lama}->{huruf_baru}) -> {individu_hasil}")
                except (ValueError, IndexError):
                    print("Input salah atau posisi tidak valid! Tidak ada perubahan.")
                    individu_hasil = individu
            else:
                individu_hasil = individu
                print("Tidak mengalami mutasi.")
 
            self.hasil_mutasi.append(individu_hasil)
 
        print("\nHasil Setelah Fase Mutasi:", self.hasil_mutasi)
 
    # -----------------------------------------------------------
    # MENU 9: GENERASI BARU
    # -----------------------------------------------------------
    def generasi_baru(self):
        print("\n--- [Menu 9] Evaluasi Populasi Generasi Baru ---")
        if not self.hasil_mutasi:
            print("Proses mutasi di Menu 8 belum selesai!")
            return
 
        populasi_baru = list(self.hasil_mutasi)
        for nomor, individu in enumerate(populasi_baru, start=1):
            fitness_baru = self.nilai_fitness_individu(individu, self.target)
            print(f"Individu Baru {nomor}: {individu} | Fitness Baru = {fitness_baru:.2f}")
 
        self.populasi = populasi_baru
        print("\n>> Populasi utama telah di-update dengan Generasi Baru!")
 
 
# ---------------------------------------------------------------
# PROGRAM UTAMA (MENU)
# ---------------------------------------------------------------
def main():
    ga = KamusGenetika(DAFTAR_KATA_DAERAH)
 
    aksi_menu = {
        "1": ga.tampilkan_kamus,
        "2": ga.cari_kata,
        "3": ga.jalankan_ga_otomatis,
        "4": ga.tampilkan_populasi,
        "5": ga.hasil_fitness,
        "6": ga.seleksi_roulette,
        "7": ga.cross_over,
        "8": ga.mutasi,
        "9": ga.generasi_baru,
    }
 
    while True:
        print("\n=== PROGRAM ALGORITMA GENETIKA ===")
        print("1. Tampilkan Kamus")
        print("2. Cari Kata")
        print("3. Jalankan Algoritma Genetika (Otomatis)")
        print("4. Tampilkan Populasi")
        print("5. Hasil Fitness")
        print("6. Seleksi Roulette")
        print("7. Cross Over")
        print("8. Mutasi")
        print("9. Generasi Baru")
        print("10. Keluar")
 
        pilihan = input("Pilih menu (1-10): ").strip()
 
        if pilihan == "10":
            print("Keluar dari program. Ewako!")
            break
        elif pilihan in aksi_menu:
            aksi_menu[pilihan]()
        else:
            print("Pilihan menu salah!")
 
 
if __name__ == "__main__":
    main()