"""Otel oda sınıfı, oda kayıtları, filtreleme ve küme özetleri modülü."""

ODATIPI_STANDART_TEK = "Standart Tek Kisilik"
ODATIPI_STANDART_CIFT = "Standart Cift Kisilik"
ODATIPI_DELUXE = "Deluxe"
ODATIPI_SUIT = "Suit"

GECERLI_ODA_TIPLERI = [
    ODATIPI_STANDART_TEK,
    ODATIPI_STANDART_CIFT,
    ODATIPI_DELUXE,
    ODATIPI_SUIT,
]


class Oda:
    """Bir otel odasının temel niteliklerini ve durumunu tutar."""

    def __init__(self, oda_no, oda_tipi, gecelik_ucret, dolu_mu=False):
        self.oda_no = oda_no
        self.oda_tipi = oda_tipi
        self.gecelik_ucret = gecelik_ucret
        self.dolu_mu = dolu_mu

    def durum_metni(self):
        """Odanın anlık durumunu metin olarak döndürür."""
        return "Dolu" if self.dolu_mu else "Bos"

    def ucret_guncelle(self, yeni_ucret):
        """Odanın gecelik ücretini geçerli bir değerle günceller."""
        if yeni_ucret <= 0:
            return False
        self.gecelik_ucret = yeni_ucret
        return True

    def bilgi_yazdir(self):
        """Oda bilgilerini okunakli formatta ekrana yazdirir."""
        print(
            f"Oda {self.oda_no:<4} | Tip: {self.oda_tipi:<22} | "
            f"Ucret: {self.gecelik_ucret:>7.2f} TL | Durum: {self.durum_metni()}"
        )


def oda_ara(oda_listesi, aranan_no):
    """Verilen oda numarasina sahip Oda nesnesini bulur; yoksa None döner."""
    temiz_no = aranan_no.strip().upper()
    for oda in oda_listesi:
        if oda.oda_no.upper() == temiz_no:
            return oda
    return None


def oda_no_gecerli_mi(oda_no):
    """Oda numarasinin boş olmadiğini ve harf/rakam içerdiğini kontrol eder."""
    temiz = oda_no.strip()
    if len(temiz) == 0:
        return False
    return temiz.isalnum()


def oda_ekle(oda_listesi, oda_no, oda_tipi, gecelik_ucret):
    """Yeni bir odayi listeye ekler; ayni numara veya geçersiz tip varsa eklemez."""
    temiz_no = oda_no.strip().upper()
    if not oda_no_gecerli_mi(temiz_no):
        print("Hata: Oda numarasi yalnizca harf ve rakamlardan olusmalidir.")
        return False

    if oda_tipi not in GECERLI_ODA_TIPLERI:
        print("Hata: Gecersiz oda tipi secildi.")
        return False

    if oda_ara(oda_listesi, temiz_no) is not None:
        print(f"Hata: '{temiz_no}' numarali oda zaten kayitli.")
        return False

    if gecelik_ucret <= 0:
        print("Hata: Gecelik ucret 0'dan buyuk olmalidir.")
        return False

    yeni_oda = Oda(temiz_no, oda_tipi, gecelik_ucret, dolu_mu=False)
    oda_listesi.append(yeni_oda)
    print(f"Basarili: Oda {temiz_no} ({oda_tipi}) sisteme eklendi.")
    return True


def oda_ucretini_degistir(oda_listesi, oda_no, yeni_ucret):
    """Var olan bir odanin gecelik ücretini değiştirir."""
    oda = oda_ara(oda_listesi, oda_no)
    if oda is None:
        print("Hata: Belirtilen oda bulunamadi.")
        return False

    if not oda.ucret_guncelle(yeni_ucret):
        print("Hata: Yeni ucret 0'dan buyuk olmalidir.")
        return False

    print(f"Basarili: Oda {oda.oda_no} ucreti {yeni_ucret:.2f} TL olarak guncellendi.")
    return True


def odalari_listele(oda_listesi, sadece_bos=False, filtre_tip=None):
    """Odalari tümü, yalnizca boş olanlar veya oda tipine göre listeler."""
    if len(oda_listesi) == 0:
        print("Kayitli oda bulunamadi.")
        return

    eslesen_sayisi = 0
    for oda in oda_listesi:
        if sadece_bos and oda.dolu_mu:
            continue
        if filtre_tip is not None and oda.oda_tipi.lower() != filtre_tip.lower():
            continue
        oda.bilgi_yazdir()
        eslesen_sayisi += 1

    if eslesen_sayisi == 0:
        print("Secilen kosullara uygun oda bulunamadi.")


def oda_tiplerini_yazdir():
    """Geçerli oda tiplerini numaralı şekilde ekrana yazdırır."""
    print("\n--- GECERLI ODA TIPLERI ---")
    for sira, tip in enumerate(GECERLI_ODA_TIPLERI, start=1):
        print(f"{sira}. {tip}")


def bos_ve_dolu_kume_ozeti(oda_listesi):
    """Boş ve dolu oda numaralarini küme (set) olarak döndürür."""
    bos_odalar = set()
    dolu_odalar = set()

    for oda in oda_listesi:
        if oda.dolu_mu:
            dolu_odalar.add(oda.oda_no)
        else:
            bos_odalar.add(oda.oda_no)

    return bos_odalar, dolu_odalar


def doluluk_yuzdesi_hesapla(oda_listesi):
    """Otelin anlik doluluk yüzdesini hesaplar."""
    toplam = len(oda_listesi)
    if toplam == 0:
        return 0.0

    _, dolu_odalar = bos_ve_dolu_kume_ozeti(oda_listesi)
    oran = (len(dolu_odalar) / toplam) * 100
    return round(oran, 1)


def oda_raporu_yazdir(oda_listesi):
    """Oda sayilarini, kümelerini ve doluluk oranini yazdirir."""
    bos_odalar, dolu_odalar = bos_ve_dolu_kume_ozeti(oda_listesi)
    tum_odalar = bos_odalar.union(dolu_odalar)
    oran = doluluk_yuzdesi_hesapla(oda_listesi)

    print("\n--- ODA DURUM OZETI ---")
    print("Toplam Oda Sayisi :", len(tum_odalar))
    print("Bos Oda Sayisi    :", len(bos_odalar), "| Numaralar:", bos_odalar)
    print("Dolu Oda Sayisi   :", len(dolu_odalar), "| Numaralar:", dolu_odalar)
    print(f"Doluluk Orani     : %{oran}")