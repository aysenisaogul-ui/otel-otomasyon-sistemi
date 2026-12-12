"""Otel Otomasyon Sistemi resepsiyon menüsü ve ana çalişma dosyasi."""

from odalar import (
    GECERLI_ODA_TIPLERI,
    Oda,
    oda_ekle,
    oda_tiplerini_yazdir,
    oda_ucretini_degistir,
    odalari_listele,
)
from rezervasyon import (
    check_in_yap,
    check_out_yap,
    gunluk_rapor_yazdir,
    konaklama_suresi_uzat,
    musteri_ile_rezervasyon_ara,
    rezervasyon_iptal_et,
    rezervasyonlari_listele,
)


def baslangic_verisi_olustur():
    """Başlangıç için örnek otel odalarini ve boş rezervasyon sözlüğünü kurar."""

    oda_listesi = [
        Oda("101", GECERLI_ODA_TIPLERI[0], 1500),
        Oda("102", GECERLI_ODA_TIPLERI[1], 2200),
        Oda("103", GECERLI_ODA_TIPLERI[0], 1500),
        Oda("104", GECERLI_ODA_TIPLERI[1], 2200),  # Yeni oda eklendi
        Oda("201", GECERLI_ODA_TIPLERI[2], 3200),
        Oda("202", GECERLI_ODA_TIPLERI[2], 3200),
        Oda("301", GECERLI_ODA_TIPLERI[3], 4500),
    ]
    rezervasyon_sozlugu = {}
    return oda_listesi, rezervasyon_sozlugu


def pozitif_tam_sayi_al(mesaj):
    """Kullanicidan 0'dan büyük geçerli bir tamsayi girdisi alir."""
    while True:
        girdi = input(mesaj).strip()
        if girdi.isdigit():
            sayi = int(girdi)
            if sayi > 0:
                return sayi
        print("Lutfen 0'dan buyuk gecerli bir tam sayi giriniz.")


def pozitif_ucret_al(mesaj):
    """Kullanicidan geçerli pozitif gecelik ücret (tam veya ondalikli) alir."""
    while True:
        girdi = input(mesaj).strip().replace(",", ".")
        parcalar = girdi.split(".")
        if len(parcalar) == 1 and parcalar[0].isdigit():
            deger = float(girdi)
            if deger > 0:
                return deger
        elif len(parcalar) == 2 and parcalar[0].isdigit() and parcalar[1].isdigit():
            deger = float(girdi)
            if deger > 0:
                return deger
        print("Lutfen 0'dan buyuk gecerli bir ucret giriniz (ornek: 2500).")


def oda_tipi_sec():
    """Kullaniciya oda tiplerini gösterir ve seçilen oda tipini döndürür."""
    oda_tiplerini_yazdir()
    while True:
        secim = input("Oda tipi numarasini secin: ").strip()
        if secim.isdigit():
            indeks = int(secim) - 1
            if 0 <= indeks < len(GECERLI_ODA_TIPLERI):
                return GECERLI_ODA_TIPLERI[indeks]
        print("Gecersiz oda tipi secimi. Listedeki numaralardan birini girin.")


def onay_al(mesaj):
    """Kullanıcıdan 'e' veya 'h' şeklinde onay alır."""
    while True:
        cevap = input(f"{mesaj} (e/h): ").strip().lower()
        if cevap == "e":
            return True
        if cevap == "h":
            return False
        print("Lutfen 'e' (evet) veya 'h' (hayir) giriniz.")


def menuyu_yazdir():
    """Resepsiyon ana menü seçeneklerini ekrana yazdırır."""
    print("\n================ OTEL OTOMASYON SISTEMI ================")
    print("1. Tum Odalari Listele")
    print("2. Bos Odalari Listele")
    print("3. Oda Tipine Gore Filtrele")
    print("4. Yeni Oda Ekle")
    print("5. Oda Ucreti Guncelle")
    print("6. Musteri Girisi (Check-in)")
    print("7. Musteri Cikisi (Check-out)")
    print("8. Konaklama Suresini Uzat")
    print("9. Rezervasyon Iptal Et")
    print("10. Aktif Rezervasyonlari Listele")
    print("11. Tum Rezervasyon Gecmisini Listele")
    print("12. Musteri Adina Gore Rezervasyon Ara")
    print("13. Gunluk Rapor ve Ciro Ozeti")
    print("0. Cikis")


def menuyu_calistir():
    """Resepsiyon işlemlerini yöneten ana uygulama döngüsünü çalıştırır."""
    oda_listesi, rezervasyon_sozlugu = baslangic_verisi_olustur()

    while True:
        menuyu_yazdir()
        secim = input("Seciminiz: ").strip()

        if secim == "1":
            odalari_listele(oda_listesi, sadece_bos=False)
        elif secim == "2":
            odalari_listele(oda_listesi, sadece_bos=True)
        elif secim == "3":
            secilen_tip = oda_tipi_sec()
            odalari_listele(oda_listesi, sadece_bos=False, filtre_tip=secilen_tip)
        elif secim == "4":
            oda_no = input("Yeni Oda Numarasi: ").strip()
            secilen_tip = oda_tipi_sec()
            ucret = pozitif_ucret_al("Gecelik Ucret (TL): ")
            oda_ekle(oda_listesi, oda_no, secilen_tip, ucret)
        elif secim == "5":
            oda_no = input("Ucreti Degisecek Oda No: ").strip()
            yeni_ucret = pozitif_ucret_al("Yeni Gecelik Ucret (TL): ")
            oda_ucretini_degistir(oda_listesi, oda_no, yeni_ucret)
        elif secim == "6":
            musteri_adi = input("Musteri Adi Soyadi: ").strip().title()
            oda_no = input("Oda Numarasi: ").strip()
            gece_sayisi = pozitif_tam_sayi_al("Kalinacak Gece Sayisi: ")
            check_in_yap(oda_listesi, rezervasyon_sozlugu, musteri_adi, oda_no, gece_sayisi)
        elif secim == "7":
            oda_no = input("Cikis Yapilacak Oda Numarasi: ").strip()
            check_out_yap(oda_listesi, rezervasyon_sozlugu, oda_no)
        elif secim == "8":
            oda_no = input("Suresi Uzatilacak Oda No: ").strip()
            ek_gece = pozitif_tam_sayi_al("Eklenecek Gece Sayisi: ")
            konaklama_suresi_uzat(oda_listesi, rezervasyon_sozlugu, oda_no, ek_gece)
        elif secim == "9":
            rez_no = pozitif_tam_sayi_al("Iptal Edilecek Rezervasyon No: ")
            if onay_al(f"#{rez_no} nolu rezervasyonu iptal etmek istediginize emin misiniz?"):
                rezervasyon_iptal_et(oda_listesi, rezervasyon_sozlugu, rez_no)
            else:
                print("Iptal islemi vazgecildi.")
        elif secim == "10":
            rezervasyonlari_listele(rezervasyon_sozlugu, sadece_aktif=True)
        elif secim == "11":
            rezervasyonlari_listele(rezervasyon_sozlugu, sadece_aktif=False)
        elif secim == "12":
            aranan_ad = input("Aranacak Musteri Adi: ").strip()
            musteri_ile_rezervasyon_ara(rezervasyon_sozlugu, aranan_ad)
        elif secim == "13":
            gunluk_rapor_yazdir(oda_listesi, rezervasyon_sozlugu)
        elif secim == "0":
            print("Otel otomasyonundan cikis yapildi. Iyi calismalar!")
            break
        else:
            print("Gecersiz secim! Lutfen 0 ile 13 arasinda bir numara girin.")


if __name__ == "__main__":
    menuyu_calistir()