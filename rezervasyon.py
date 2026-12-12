"""Rezervasyon sinifi, giriş/çikiş, iptal, arama ve gelir raporlari modülü."""

from odalar import oda_ara, oda_raporu_yazdir

INDIRIM_ESIK_GECE = 5
INDIRIM_ORANI = 0.10


class Rezervasyon:
    """Bir müşterinin oda konaklama kaydini ve durumunu temsil eder."""

    def __init__(
        self, rez_no, musteri_adi, oda_no, gece_sayisi, toplam_tutar, giris_gecelik_ucret=None
    ):
        self.rez_no = rez_no
        self.musteri_adi = musteri_adi
        self.oda_no = oda_no
        self.gece_sayisi = gece_sayisi
        self.toplam_tutar = toplam_tutar
        self.giris_gecelik_ucret = giris_gecelik_ucret
        self.durum = "Aktif"  # "Aktif", "Cikis Yapildi" veya "Iptal Edildi"

    def gece_uzat(self, ek_gece, gecelik_ucret):
        """Aktif rezervasyonun gece sayisini ve toplam tutarini artirir."""
        if self.durum != "Aktif":
            return False
        if ek_gece <= 0:
            return False

        baz_ucret = (
            self.giris_gecelik_ucret
            if self.giris_gecelik_ucret is not None
            else gecelik_ucret
        )
        self.gece_sayisi += ek_gece
        _, _, yeni_net = ucret_hesapla(baz_ucret, self.gece_sayisi)
        self.toplam_tutar = yeni_net
        return True

    def ozet_yazdir(self):
        """Rezervasyon detaylarini tek satirda ekrana yazdirir."""
        print(
            f"Rez #{self.rez_no:<3} | Musteri: {self.musteri_adi:<20} | "
            f"Oda: {self.oda_no:<4} | Gece: {self.gece_sayisi:<2} | "
            f"Tutar: {self.toplam_tutar:>7.2f} TL | Durum: {self.durum}"
        )


def ucret_hesapla(gecelik_ucret, gece_sayisi):
    """Gece sayisina göre ara toplam, indirim ve net tutari hesaplar."""
    ara_toplam = gecelik_ucret * gece_sayisi
    if gece_sayisi >= INDIRIM_ESIK_GECE:
        indirim_tutari = ara_toplam * INDIRIM_ORANI
    else:
        indirim_tutari = 0.0

    net_tutar = round(ara_toplam - indirim_tutari, 2)
    return round(ara_toplam, 2), round(indirim_tutari, 2), net_tutar


def check_in_yap(oda_listesi, rezervasyon_sozlugu, musteri_adi, oda_no, gece_sayisi):
    """Boş odaya müşteri girişi yapar ve sözlüğe yeni rezervasyon ekler."""
    temiz_ad = musteri_adi.strip()
    if len(temiz_ad) < 2:
        print("Hata: Musteri adi en az 2 karakter olmalidir.")
        return False

    oda = oda_ara(oda_listesi, oda_no)
    if oda is None:
        print("Hata: Belirtilen oda numarasi bulunamadi.")
        return False

    if oda.dolu_mu:
        print(f"Uyari: Oda {oda.oda_no} su anda dolu.")
        return False

    if gece_sayisi <= 0:
        print("Hata: Gece sayisi en az 1 olmalidir.")
        return False

    ara_toplam, indirim_tutari, net_tutar = ucret_hesapla(oda.gecelik_ucret, gece_sayisi)
    yeni_no = max(rezervasyon_sozlugu.keys(), default=0) + 1
    yeni_rez = Rezervasyon(
        yeni_no,
        temiz_ad,
        oda.oda_no,
        gece_sayisi,
        net_tutar,
        giris_gecelik_ucret=oda.gecelik_ucret,
    )

    oda.dolu_mu = True
    rezervasyon_sozlugu[yeni_no] = yeni_rez

    print("\n--- CHECK-IN MAKBUZU ---")
    print("Rezervasyon No :", yeni_no)
    print("Musteri        :", temiz_ad)
    print("Oda No / Tip   :", oda.oda_no, "-", oda.oda_tipi)
    print("Gece Sayisi    :", gece_sayisi)
    print(f"Ara Toplam     : {ara_toplam:.2f} TL")
    print(f"Indirim        : {indirim_tutari:.2f} TL")
    print(f"Odenecek Tutar : {net_tutar:.2f} TL")
    return True


def oda_aktif_rezervasyonunu_bul(rezervasyon_sozlugu, oda_no):
    """Belirtilen odadaki aktif rezervasyon nesnesini döndürür."""
    hedef_no = oda_no.strip().upper()
    for rez in rezervasyon_sozlugu.values():
        if rez.oda_no.upper() == hedef_no and rez.durum == "Aktif":
            return rez
    return None


def check_out_yap(oda_listesi, rezervasyon_sozlugu, oda_no):
    """Dolu odadaki aktif rezervasyonu kapatir ve odayi boşa çikarir."""
    oda = oda_ara(oda_listesi, oda_no)
    if oda is None:
        print("Hata: Belirtilen oda numarasi bulunamadi.")
        return False

    if not oda.dolu_mu:
        print(f"Uyari: Oda {oda.oda_no} zaten bos.")
        return False

    aktif_rez = oda_aktif_rezervasyonunu_bul(rezervasyon_sozlugu, oda.oda_no)
    if aktif_rez is not None:
        aktif_rez.durum = "Cikis Yapildi"
        oda.dolu_mu = False
        print(
            f"Check-out tamamlandi: {aktif_rez.musteri_adi} cikis yapti, "
            f"Oda {oda.oda_no} tekrar bos."
        )
        return True

    oda.dolu_mu = False
    print(f"Oda {oda.oda_no} bos duruma getirildi.")
    return True


def rezervasyon_iptal_et(oda_listesi, rezervasyon_sozlugu, rez_no):
    """Numarasi verilen aktif rezervasyonu iptal eder ve odayı boşa çıkarır."""
    rez = rezervasyon_sozlugu.get(rez_no)
    if rez is None:
        print("Hata: Bu numarada bir rezervasyon bulunamadi.")
        return False

    if rez.durum != "Aktif":
        print(f"Uyari: Rezervasyon #{rez_no} aktif degil (Durum: {rez.durum}).")
        return False

    rez.durum = "Iptal Edildi"
    oda = oda_ara(oda_listesi, rez.oda_no)
    if oda is not None:
        oda.dolu_mu = False

    print(f"Basarili: Rezervasyon #{rez_no} iptal edildi ve Oda {rez.oda_no} bosa cikti.")
    return True


def konaklama_suresi_uzat(oda_listesi, rezervasyon_sozlugu, oda_no, ek_gece):
    """Aktif bir odadaki müşterinin kalacağı gece sayısını artırır."""
    oda = oda_ara(oda_listesi, oda_no)
    if oda is None:
        print("Hata: Oda bulunamadi.")
        return False

    aktif_rez = oda_aktif_rezervasyonunu_bul(rezervasyon_sozlugu, oda.oda_no)
    if aktif_rez is None:
        print(f"Uyari: Oda {oda.oda_no} icin aktif rezervasyon bulunamadi.")
        return False

    if not aktif_rez.gece_uzat(ek_gece, oda.gecelik_ucret):
        print("Hata: Ek gece sayisi 0'dan buyuk olmalidir.")
        return False

    print(
        f"Basarili: Oda {oda.oda_no} yeni gece sayisi: {aktif_rez.gece_sayisi} | "
        f"Guncel Tutar: {aktif_rez.toplam_tutar:.2f} TL"
    )
    return True


def rezervasyonlari_listele(rezervasyon_sozlugu, sadece_aktif=False):
    """Tüm rezervasyonlari veya yalnizca aktif olanlari listeler."""
    if len(rezervasyon_sozlugu) == 0:
        print("Henuz kayitli rezervasyon bulunmuyor.")
        return

    gosterilen = 0
    for rez in rezervasyon_sozlugu.values():
        if sadece_aktif and rez.durum != "Aktif":
            continue
        rez.ozet_yazdir()
        gosterilen += 1

    if gosterilen == 0:
        print("Gosterilecek uygun rezervasyon bulunamadi.")


def musteri_ile_rezervasyon_ara(rezervasyon_sozlugu, aranan_ad):
    """Müşteri adinin bir parçasina göre eşleşen rezervasyonlari listeler."""
    hedef = aranan_ad.strip().lower()
    if len(hedef) == 0:
        print("Hata: Arama metni bos olamaz.")
        return

    bulunan = 0
    print(f"\n--- '{aranan_ad.strip()}' ARAMA SONUCLARI ---")
    for rez in rezervasyon_sozlugu.values():
        if hedef in rez.musteri_adi.lower():
            rez.ozet_yazdir()
            bulunan += 1

    if bulunan == 0:
        print("Eslesen rezervasyon kaydi bulunamadi.")


def gelir_ozeti_hesapla(rezervasyon_sozlugu):
    """İptal edilenler hariç toplam ciro ve durum bazli sayilari döndürür."""
    toplam_ciro = 0.0
    aktif_sayisi = 0
    cikis_sayisi = 0
    iptal_sayisi = 0

    for rez in rezervasyon_sozlugu.values():
        if rez.durum == "Aktif":
            aktif_sayisi += 1
            toplam_ciro += rez.toplam_tutar
        elif rez.durum == "Cikis Yapildi":
            cikis_sayisi += 1
            toplam_ciro += rez.toplam_tutar
        elif rez.durum == "Iptal Edildi":
            iptal_sayisi += 1

    return round(toplam_ciro, 2), aktif_sayisi, cikis_sayisi, iptal_sayisi


def gunluk_rapor_yazdir(oda_listesi, rezervasyon_sozlugu):
    """Oda özetini ve rezervasyon/ciro istatistiklerini birlikte yazdirir."""
    oda_raporu_yazdir(oda_listesi)
    toplam_ciro, aktif_sayisi, cikis_sayisi, iptal_sayisi = gelir_ozeti_hesapla(
        rezervasyon_sozlugu
    )

    print("\n--- REZERVASYON VE CIRO OZETI ---")
    print("Aktif Rezervasyon :", aktif_sayisi)
    print("Cikis Yapilan Kayit :", cikis_sayisi)
    print("Iptal Edilen Kayit  :", iptal_sayisi)
    print(f"Toplam Ciro         : {toplam_ciro:.2f} TL")