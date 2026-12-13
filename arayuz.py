"""Otel Otomasyon Sistemi icin renklendirilmis tkinter masaustu arayuzu."""

import tkinter as tk
from tkinter import messagebox, ttk

from odalar import (
    GECERLI_ODA_TIPLERI,
    Oda,
    oda_ara,
    oda_no_gecerli_mi,
)
from rezervasyon import (
    check_in_yap,
    check_out_yap,
    gelir_ozeti_hesapla,
    konaklama_suresi_uzat,
    rezervasyon_iptal_et,
    ucret_hesapla,
)

TEMA = {
    "bg": "#0F172A",
    "panel": "#1E293B",
    "panel_alt": "#162032",
    "fg": "#F8FAFC",
    "muted": "#94A3B8",
    "border": "#334155",
    "accent": "#2563EB",
    "accent_hover": "#1D4ED8",
    "success": "#10B981",
    "warning": "#F59E0B",
    "danger": "#EF4444",
    "row_alt": "#172236",
    "secim": "#1E3A8A",
}


def baslangic_verisi_olustur():
    oda_listesi = [
        Oda("101", GECERLI_ODA_TIPLERI[0], 1500),
        Oda("102", GECERLI_ODA_TIPLERI[1], 2200),
        Oda("103", GECERLI_ODA_TIPLERI[0], 1500),
        Oda("201", GECERLI_ODA_TIPLERI[2], 3200),
        Oda("202", GECERLI_ODA_TIPLERI[2], 3200),
        Oda("301", GECERLI_ODA_TIPLERI[3], 4500),
    ]
    return oda_listesi, {}


class OtelArayuzUygulamasi:
    def __init__(self, pencere):
        self.pencere = pencere
        self.pencere.title("Otel Otomasyon Sistemi")
        self.pencere.geometry("1100x700")
        self.pencere.minsize(940, 600)
        self.pencere.configure(bg=TEMA["bg"])

        self.oda_listesi, self.rezervasyon_sozlugu = baslangic_verisi_olustur()

        self._stil_ayarla()
        self._ust_ozet_cubugu_olustur()
        self._sekmeleri_olustur()
        self._odalar_sekmesini_kur()
        self._rezervasyon_sekmesini_kur()
        self._rapor_sekmesini_kur()
        self._tum_verileri_yenile()

    def _stil_ayarla(self):
        stil = ttk.Style(self.pencere)
        stil.theme_use("clam")

        stil.configure(".", background=TEMA["bg"], foreground=TEMA["fg"], font=("Segoe UI", 10))
        stil.configure("TFrame", background=TEMA["bg"])
        stil.configure("Kart.TFrame", background=TEMA["panel"], relief="flat")
        stil.configure(
            "TLabelframe",
            background=TEMA["panel"],
            foreground="#93C5FD",
            bordercolor=TEMA["border"],
            borderwidth=1,
        )
        stil.configure(
            "TLabelframe.Label",
            background=TEMA["panel"],
            foreground="#93C5FD",
            font=("Segoe UI", 10, "bold"),
        )
        stil.configure("TLabel", background=TEMA["panel"], foreground=TEMA["fg"])
        stil.configure("Ust.TLabel", background=TEMA["panel_alt"], foreground=TEMA["fg"])
        stil.configure("Baslik.TLabel", background=TEMA["panel_alt"], foreground="#60A5FA", font=("Segoe UI", 15, "bold"))

        stil.configure(
            "TEntry",
            fieldbackground=TEMA["panel_alt"],
            foreground=TEMA["fg"],
            insertcolor=TEMA["fg"],
            bordercolor=TEMA["border"],
        )
        stil.configure(
            "TCombobox",
            fieldbackground=TEMA["panel_alt"],
            foreground=TEMA["fg"],
            selectbackground=TEMA["secim"],
            selectforeground=TEMA["fg"],
            bordercolor=TEMA["border"],
        )
        stil.map(
            "TCombobox",
            fieldbackground=[("readonly", TEMA["panel_alt"])],
            foreground=[("readonly", TEMA["fg"])],
        )

        stil.configure(
            "TButton",
            background=TEMA["accent"],
            foreground="#FFFFFF",
            borderwidth=0,
            padding=(10, 6),
            font=("Segoe UI", 9, "bold"),
        )
        stil.map(
            "TButton",
            background=[("active", TEMA["accent_hover"]), ("pressed", "#1E40AF")],
        )

        stil.configure("Yesil.TButton", background="#059669", foreground="#FFFFFF")
        stil.map("Yesil.TButton", background=[("active", "#047857")])

        stil.configure("Turuncu.TButton", background="#D97706", foreground="#FFFFFF")
        stil.map("Turuncu.TButton", background=[("active", "#B45309")])

        stil.configure("Kirmizi.TButton", background="#DC2626", foreground="#FFFFFF")
        stil.map("Kirmizi.TButton", background=[("active", "#B91C1C")])

        stil.configure("TCheckbutton", background=TEMA["panel"], foreground=TEMA["fg"])
        stil.map("TCheckbutton", background=[("active", TEMA["panel"])])

        stil.configure("TNotebook", background=TEMA["bg"], borderwidth=0)
        stil.configure(
            "TNotebook.Tab",
            background=TEMA["panel_alt"],
            foreground=TEMA["muted"],
            padding=(14, 8),
            font=("Segoe UI", 10, "bold"),
        )
        stil.map(
            "TNotebook.Tab",
            background=[("selected", TEMA["accent"])],
            foreground=[("selected", "#FFFFFF")],
        )

        stil.configure(
            "Treeview",
            background=TEMA["panel"],
            foreground=TEMA["fg"],
            fieldbackground=TEMA["panel"],
            bordercolor=TEMA["border"],
            rowheight=28,
            font=("Segoe UI", 9),
        )
        stil.configure(
            "Treeview.Heading",
            background=TEMA["panel_alt"],
            foreground="#93C5FD",
            relief="flat",
            font=("Segoe UI", 9, "bold"),
        )
        stil.map("Treeview", background=[("selected", TEMA["secim"])], foreground=[("selected", "#FFFFFF")])

    def _ust_ozet_cubugu_olustur(self):
        ust_cerceve = tk.Frame(self.pencere, bg=TEMA["panel_alt"], padx=14, pady=10, highlightbackground=TEMA["border"], highlightthickness=1)
        ust_cerceve.pack(fill="x", padx=12, pady=(12, 6))

        ttk.Label(ust_cerceve, text="OTEL OTOMASYON SISTEMI", style="Baslik.TLabel").pack(side="left")

        self.ozet_etiketi = ttk.Label(ust_cerceve, text="", style="Ust.TLabel", font=("Segoe UI", 10, "bold"))
        self.ozet_etiketi.pack(side="right")

    def _sekmeleri_olustur(self):
        self.sekmeler = ttk.Notebook(self.pencere)
        self.sekmeler.pack(fill="both", expand=True, padx=12, pady=(4, 12))

        self.oda_sekmesi = ttk.Frame(self.sekmeler, padding=10)
        self.rez_sekmesi = ttk.Frame(self.sekmeler, padding=10)
        self.rapor_sekmesi = ttk.Frame(self.sekmeler, padding=10)

        self.sekmeler.add(self.oda_sekmesi, text="Odalar ve Oda Ekleme")
        self.sekmeler.add(self.rez_sekmesi, text="Check-in / Check-out / Rezervasyonlar")
        self.sekmeler.add(self.rapor_sekmesi, text="Gelir ve Doluluk Raporu")

    # ---------------- ODALAR SEKMESI ----------------
    def _odalar_sekmesini_kur(self):
        sol_panel = ttk.LabelFrame(self.oda_sekmesi, text="Yeni Oda Ekle / Ucret Guncelle", padding=12)
        sol_panel.pack(side="left", fill="y", padx=(0, 10))

        ttk.Label(sol_panel, text="Oda Numarasi:").grid(row=0, column=0, sticky="w", pady=5)
        self.yeni_oda_no_var = tk.StringVar()
        ttk.Entry(sol_panel, textvariable=self.yeni_oda_no_var, width=24).grid(row=0, column=1, pady=5)

        ttk.Label(sol_panel, text="Oda Tipi:").grid(row=1, column=0, sticky="w", pady=5)
        self.yeni_oda_tip_var = tk.StringVar(value=GECERLI_ODA_TIPLERI[0])
        ttk.Combobox(
            sol_panel,
            textvariable=self.yeni_oda_tip_var,
            values=GECERLI_ODA_TIPLERI,
            state="readonly",
            width=21,
        ).grid(row=1, column=1, pady=5)

        ttk.Label(sol_panel, text="Gecelik Ucret (TL):").grid(row=2, column=0, sticky="w", pady=5)
        self.yeni_oda_ucret_var = tk.StringVar()
        ttk.Entry(sol_panel, textvariable=self.yeni_oda_ucret_var, width=24).grid(row=2, column=1, pady=5)

        ttk.Button(sol_panel, text="Yeni Oda Ekle", style="Yesil.TButton", command=self.yeni_oda_ekle_olayi).grid(
            row=3, column=0, columnspan=2, sticky="ew", pady=(12, 4)
        )
        ttk.Button(sol_panel, text="Secili / Girilen Odanin Ucretini Guncelle", command=self.ucret_guncelle_olayi).grid(
            row=4, column=0, columnspan=2, sticky="ew", pady=4
        )

        sag_panel = ttk.Frame(self.oda_sekmesi)
        sag_panel.pack(side="right", fill="both", expand=True)

        filtre_bar = ttk.LabelFrame(sag_panel, text="Filtreler", padding=8)
        filtre_bar.pack(fill="x", pady=(0, 8))

        ttk.Label(filtre_bar, text="Tip Filtresi:").pack(side="left", padx=(0, 4))
        self.filtre_tip_var = tk.StringVar(value="Tumu")
        filtre_combo = ttk.Combobox(
            filtre_bar,
            textvariable=self.filtre_tip_var,
            values=["Tumu"] + GECERLI_ODA_TIPLERI,
            state="readonly",
            width=20,
        )
        filtre_combo.pack(side="left", padx=(0, 10))
        filtre_combo.bind("<<ComboboxSelected>>", lambda _e: self._odalari_tabloya_yaz())

        self.sadece_bos_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(
            filtre_bar,
            text="Sadece Bos Odalar",
            variable=self.sadece_bos_var,
            command=self._odalari_tabloya_yaz,
        ).pack(side="left", padx=(0, 8))

        ttk.Button(filtre_bar, text="Listeyi Yenile", command=self._odalari_tabloya_yaz).pack(side="right")

        sutunlar = ("oda_no", "oda_tipi", "ucret", "durum")
        self.oda_tablosu = ttk.Treeview(sag_panel, columns=sutunlar, show="headings", height=17)
        self.oda_tablosu.heading("oda_no", text="Oda No")
        self.oda_tablosu.heading("oda_tipi", text="Oda Tipi")
        self.oda_tablosu.heading("ucret", text="Gecelik Ucret (TL)")
        self.oda_tablosu.heading("durum", text="Durum")

        self.oda_tablosu.column("oda_no", width=100, anchor="center")
        self.oda_tablosu.column("oda_tipi", width=220, anchor="w")
        self.oda_tablosu.column("ucret", width=150, anchor="e")
        self.oda_tablosu.column("durum", width=120, anchor="center")

        self.oda_tablosu.tag_configure("bos", foreground="#34D399")
        self.oda_tablosu.tag_configure("dolu", foreground="#F87171")

        self.oda_tablosu.pack(fill="both", expand=True)
        self.oda_tablosu.bind("<<TreeviewSelect>>", self._oda_satir_secildi)

    def _oda_satir_secildi(self, _event):
        secili = self.oda_tablosu.selection()
        if not secili:
            return
        degerler = self.oda_tablosu.item(secili[0], "values")
        if degerler:
            self.yeni_oda_no_var.set(degerler[0])
            self.yeni_oda_tip_var.set(degerler[1])
            self.yeni_oda_ucret_var.set(str(degerler[2]))
            self.checkin_oda_var.set(degerler[0])
            self.islem_oda_var.set(degerler[0])

    def _ucret_ayristir(self, metin):
        temiz = metin.strip().replace(",", ".")
        try:
            deger = float(temiz)
            return deger if deger > 0 else None
        except ValueError:
            return None

    def yeni_oda_ekle_olayi(self):
        oda_no = self.yeni_oda_no_var.get().strip().upper()
        oda_tipi = self.yeni_oda_tip_var.get().strip()
        ucret = self._ucret_ayristir(self.yeni_oda_ucret_var.get())

        if not oda_no_gecerli_mi(oda_no):
            messagebox.showwarning("Hatali Giris", "Oda numarasi yalnizca harf ve rakamlardan olusmalidir.")
            return
        if oda_tipi not in GECERLI_ODA_TIPLERI:
            messagebox.showwarning("Hatali Giris", "Gecerli bir oda tipi seciniz.")
            return
        if oda_ara(self.oda_listesi, oda_no) is not None:
            messagebox.showwarning("Kayit Mevcut", f"'{oda_no}' numarali oda zaten kayitli.")
            return
        if ucret is None:
            messagebox.showwarning("Hatali Giris", "Gecelik ucret 0'dan buyuk gecerli bir sayi olmalidir.")
            return

        self.oda_listesi.append(Oda(oda_no, oda_tipi, ucret, dolu_mu=False))
        self.yeni_oda_no_var.set("")
        self.yeni_oda_ucret_var.set("")
        self._tum_verileri_yenile()
        messagebox.showinfo("Basarili", f"Oda {oda_no} ({oda_tipi}) sisteme eklendi.")

    def ucret_guncelle_olayi(self):
        oda_no = self.yeni_oda_no_var.get().strip().upper()
        yeni_ucret = self._ucret_ayristir(self.yeni_oda_ucret_var.get())

        oda = oda_ara(self.oda_listesi, oda_no)
        if oda is None:
            messagebox.showerror("Bulunamadi", "Belirtilen oda numarasi bulunamadi.")
            return
        if yeni_ucret is None or not oda.ucret_guncelle(yeni_ucret):
            messagebox.showwarning("Hatali Giris", "Yeni ucret 0'dan buyuk gecerli bir sayi olmalidir.")
            return

        self._tum_verileri_yenile()
        messagebox.showinfo("Basarili", f"Oda {oda.oda_no} ucreti {yeni_ucret:.2f} TL olarak guncellendi.")

    def _odalari_tabloya_yaz(self):
        for kayit in self.oda_tablosu.get_children():
            self.oda_tablosu.delete(kayit)

        secili_tip = self.filtre_tip_var.get()
        sadece_bos = self.sadece_bos_var.get()

        for oda in self.oda_listesi:
            if sadece_bos and oda.dolu_mu:
                continue
            if secili_tip != "Tumu" and oda.oda_tipi != secili_tip:
                continue
            etiket = "dolu" if oda.dolu_mu else "bos"
            self.oda_tablosu.insert(
                "",
                "end",
                values=(oda.oda_no, oda.oda_tipi, f"{oda.gecelik_ucret:.2f}", oda.durum_metni()),
                tags=(etiket,),
            )

    # ---------------- REZERVASYON SEKMESI ----------------
    def _rezervasyon_sekmesini_kur(self):
        ust_grid = ttk.Frame(self.rez_sekmesi)
        ust_grid.pack(fill="x", pady=(0, 10))

        checkin_kutu = ttk.LabelFrame(ust_grid, text="Musteri Girisi (Check-in)", padding=10)
        checkin_kutu.pack(side="left", fill="both", expand=True, padx=(0, 8))

        ttk.Label(checkin_kutu, text="Musteri Adi Soyadi:").grid(row=0, column=0, sticky="w", pady=3)
        self.checkin_ad_var = tk.StringVar()
        ttk.Entry(checkin_kutu, textvariable=self.checkin_ad_var, width=24).grid(row=0, column=1, pady=3)

        ttk.Label(checkin_kutu, text="Oda Numarasi:").grid(row=1, column=0, sticky="w", pady=3)
        self.checkin_oda_var = tk.StringVar()
        ttk.Entry(checkin_kutu, textvariable=self.checkin_oda_var, width=24).grid(row=1, column=1, pady=3)

        ttk.Label(checkin_kutu, text="Gece Sayisi:").grid(row=2, column=0, sticky="w", pady=3)
        self.checkin_gece_var = tk.StringVar(value="1")
        ttk.Entry(checkin_kutu, textvariable=self.checkin_gece_var, width=24).grid(row=2, column=1, pady=3)

        ttk.Button(checkin_kutu, text="Check-in Yap", style="Yesil.TButton", command=self.checkin_olayi).grid(
            row=3, column=0, columnspan=2, sticky="ew", pady=(8, 0)
        )

        islem_kutu = ttk.LabelFrame(ust_grid, text="Check-out / Sure Uzatma / Iptal", padding=10)
        islem_kutu.pack(side="right", fill="both", expand=True)

        ttk.Label(islem_kutu, text="Oda No (Check-out / Uzatma):").grid(row=0, column=0, sticky="w", pady=3)
        self.islem_oda_var = tk.StringVar()
        ttk.Entry(islem_kutu, textvariable=self.islem_oda_var, width=20).grid(row=0, column=1, pady=3)

        ttk.Label(islem_kutu, text="Ek Gece Sayisi:").grid(row=1, column=0, sticky="w", pady=3)
        self.ek_gece_var = tk.StringVar(value="1")
        ttk.Entry(islem_kutu, textvariable=self.ek_gece_var, width=20).grid(row=1, column=1, pady=3)

        buton_satir = ttk.Frame(islem_kutu)
        buton_satir.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(8, 0))
        ttk.Button(buton_satir, text="Check-out Yap", style="Turuncu.TButton", command=self.checkout_olayi).pack(
            side="left", expand=True, fill="x", padx=(0, 3)
        )
        ttk.Button(buton_satir, text="Sure Uzat", command=self.sure_uzat_olayi).pack(
            side="left", expand=True, fill="x", padx=3
        )
        ttk.Button(buton_satir, text="Secili Rez. Iptal", style="Kirmizi.TButton", command=self.iptal_olayi).pack(
            side="left", expand=True, fill="x", padx=(3, 0)
        )

        arama_satir = ttk.LabelFrame(self.rez_sekmesi, text="Rezervasyon Arama ve Filtre", padding=8)
        arama_satir.pack(fill="x", pady=(0, 6))

        ttk.Label(arama_satir, text="Musteri Ara:").pack(side="left", padx=(0, 4))
        self.arama_ad_var = tk.StringVar()
        arama_girdi = ttk.Entry(arama_satir, textvariable=self.arama_ad_var, width=24)
        arama_girdi.pack(side="left", padx=(0, 6))
        arama_girdi.bind("<KeyRelease>", lambda _e: self._rezervasyonlari_tabloya_yaz())

        self.sadece_aktif_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(
            arama_satir,
            text="Sadece Aktif Rezervasyonlar",
            variable=self.sadece_aktif_var,
            command=self._rezervasyonlari_tabloya_yaz,
        ).pack(side="left", padx=(6, 0))

        rez_sutunlar = ("rez_no", "musteri", "oda_no", "gece", "tutar", "durum")
        self.rez_tablosu = ttk.Treeview(self.rez_sekmesi, columns=rez_sutunlar, show="headings", height=11)
        self.rez_tablosu.heading("rez_no", text="Rez No")
        self.rez_tablosu.heading("musteri", text="Musteri Adi")
        self.rez_tablosu.heading("oda_no", text="Oda No")
        self.rez_tablosu.heading("gece", text="Gece")
        self.rez_tablosu.heading("tutar", text="Toplam Tutar (TL)")
        self.rez_tablosu.heading("durum", text="Durum")

        self.rez_tablosu.column("rez_no", width=80, anchor="center")
        self.rez_tablosu.column("musteri", width=240, anchor="w")
        self.rez_tablosu.column("oda_no", width=90, anchor="center")
        self.rez_tablosu.column("gece", width=80, anchor="center")
        self.rez_tablosu.column("tutar", width=140, anchor="e")
        self.rez_tablosu.column("durum", width=130, anchor="center")

        self.rez_tablosu.tag_configure("Aktif", foreground="#34D399")
        self.rez_tablosu.tag_configure("Cikis Yapildi", foreground="#93C5FD")
        self.rez_tablosu.tag_configure("Iptal Edildi", foreground="#F87171")

        self.rez_tablosu.pack(fill="both", expand=True)

    def _pozitif_tam_sayi(self, metin):
        temiz = metin.strip()
        if not temiz.isdigit():
            return None
        deger = int(temiz)
        return deger if deger > 0 else None

    def checkin_olayi(self):
        ad = self.checkin_ad_var.get().strip().title()
        oda_no = self.checkin_oda_var.get().strip().upper()
        gece = self._pozitif_tam_sayi(self.checkin_gece_var.get())

        if len(ad) < 2:
            messagebox.showwarning("Hatali Giris", "Musteri adi en az 2 karakter olmalidir.")
            return
        oda = oda_ara(self.oda_listesi, oda_no)
        if oda is None:
            messagebox.showerror("Bulunamadi", "Belirtilen oda numarasi bulunamadi.")
            return
        if oda.dolu_mu:
            messagebox.showwarning("Oda Dolu", f"Oda {oda.oda_no} su anda dolu.")
            return
        if gece is None:
            messagebox.showwarning("Hatali Giris", "Gece sayisi en az 1 tam sayi olmalidir.")
            return

        ara_toplam, indirim, net_tutar = ucret_hesapla(oda.gecelik_ucret, gece)
        check_in_yap(self.oda_listesi, self.rezervasyon_sozlugu, ad, oda.oda_no, gece)

        self.checkin_ad_var.set("")
        self._tum_verileri_yenile()
        messagebox.showinfo(
            "Check-in Tamamlandi",
            f"Oda: {oda.oda_no} ({oda.oda_tipi})\n"
            f"Musteri: {ad}\n"
            f"Gece: {gece}\n"
            f"Ara Toplam: {ara_toplam:.2f} TL\n"
            f"Indirim: {indirim:.2f} TL\n"
            f"Odenecek Tutar: {net_tutar:.2f} TL",
        )

    def checkout_olayi(self):
        oda_no = self.islem_oda_var.get().strip().upper()
        oda = oda_ara(self.oda_listesi, oda_no)
        if oda is None:
            messagebox.showerror("Bulunamadi", "Belirtilen oda numarasi bulunamadi.")
            return
        if not oda.dolu_mu:
            messagebox.showwarning("Oda Bos", f"Oda {oda.oda_no} zaten bos.")
            return

        check_out_yap(self.oda_listesi, self.rezervasyon_sozlugu, oda.oda_no)
        self._tum_verileri_yenile()
        messagebox.showinfo("Check-out", f"Oda {oda.oda_no} icin cikis islemi tamamlandi.")

    def sure_uzat_olayi(self):
        oda_no = self.islem_oda_var.get().strip().upper()
        ek_gece = self._pozitif_tam_sayi(self.ek_gece_var.get())

        oda = oda_ara(self.oda_listesi, oda_no)
        if oda is None:
            messagebox.showerror("Bulunamadi", "Belirtilen oda numarasi bulunamadi.")
            return
        if ek_gece is None:
            messagebox.showwarning("Hatali Giris", "Ek gece sayisi 0'dan buyuk tam sayi olmalidir.")
            return

        if not konaklama_suresi_uzat(self.oda_listesi, self.rezervasyon_sozlugu, oda.oda_no, ek_gece):
            messagebox.showwarning("Islem Yapilamadi", f"Oda {oda.oda_no} icin aktif rezervasyon bulunamadi.")
            return

        self._tum_verileri_yenile()
        messagebox.showinfo("Sure Uzatildi", f"Oda {oda.oda_no} konaklama suresi {ek_gece} gece uzatildi.")

    def iptal_olayi(self):
        secili = self.rez_tablosu.selection()
        if not secili:
            messagebox.showwarning("Secim Yok", "Lutfen tablodan iptal edilecek bir rezervasyon secin.")
            return

        degerler = self.rez_tablosu.item(secili[0], "values")
        rez_no = int(degerler[0])
        if not messagebox.askyesno("Iptal Onayi", f"#{rez_no} nolu rezervasyonu iptal etmek istiyor musunuz?"):
            return

        if rezervasyon_iptal_et(self.oda_listesi, self.rezervasyon_sozlugu, rez_no):
            self._tum_verileri_yenile()
            messagebox.showinfo("Iptal Edildi", f"Rezervasyon #{rez_no} iptal edildi.")
        else:
            messagebox.showwarning("Islem Yapilamadi", f"Rezervasyon #{rez_no} aktif degil veya bulunamadi.")

    def _rezervasyonlari_tabloya_yaz(self):
        for kayit in self.rez_tablosu.get_children():
            self.rez_tablosu.delete(kayit)

        hedef_ad = self.arama_ad_var.get().strip().lower()
        sadece_aktif = self.sadece_aktif_var.get()

        for rez in self.rezervasyon_sozlugu.values():
            if sadece_aktif and rez.durum != "Aktif":
                continue
            if hedef_ad and hedef_ad not in rez.musteri_adi.lower():
                continue
            self.rez_tablosu.insert(
                "",
                "end",
                values=(
                    rez.rez_no,
                    rez.musteri_adi,
                    rez.oda_no,
                    rez.gece_sayisi,
                    f"{rez.toplam_tutar:.2f}",
                    rez.durum,
                ),
                tags=(rez.durum,),
            )

    # ---------------- RAPOR SEKMESI ----------------
    def _rapor_sekmesini_kur(self):
        kart = ttk.LabelFrame(self.rapor_sekmesi, text="Gunluk Doluluk ve Ciro Ozeti", padding=16)
        kart.pack(fill="both", expand=True)

        self.rapor_metni = tk.Text(
            kart,
            height=16,
            font=("Consolas", 11),
            state="disabled",
            bg=TEMA["panel_alt"],
            fg="#E2E8F0",
            insertbackground=TEMA["fg"],
            relief="flat",
            padx=14,
            pady=12,
            highlightbackground=TEMA["border"],
            highlightthickness=1,
        )
        self.rapor_metni.pack(fill="both", expand=True, pady=(0, 10))

        ttk.Button(kart, text="Raporu Guncelle", command=self._raporu_guncelle).pack(anchor="e")

    def _raporu_guncelle(self):
        toplam_oda = len(self.oda_listesi)
        dolu_oda = sum(1 for oda in self.oda_listesi if oda.dolu_mu)
        bos_oda = toplam_oda - dolu_oda
        doluluk_orani = round((dolu_oda / toplam_oda) * 100, 1) if toplam_oda > 0 else 0.0

        toplam_ciro, aktif_sayisi, cikis_sayisi, iptal_sayisi = gelir_ozeti_hesapla(self.rezervasyon_sozlugu)

        self.ozet_etiketi.config(
            text=f"Toplam Oda: {toplam_oda} | Bos: {bos_oda} | Dolu: {dolu_oda} | Doluluk: %{doluluk_orani} | Ciro: {toplam_ciro:.2f} TL"
        )

        icerik = (
            "=== ODA DURUM OZETI ===\n"
            f"Toplam Oda Sayisi : {toplam_oda}\n"
            f"Bos Oda Sayisi    : {bos_oda}\n"
            f"Dolu Oda Sayisi   : {dolu_oda}\n"
            f"Doluluk Orani     : %{doluluk_orani}\n\n"
            "=== REZERVASYON VE CIRO OZETI ===\n"
            f"Aktif Rezervasyon : {aktif_sayisi}\n"
            f"Cikis Yapilan Kayit : {cikis_sayisi}\n"
            f"Iptal Edilen Kayit  : {iptal_sayisi}\n"
            f"Toplam Ciro         : {toplam_ciro:.2f} TL\n"
        )

        self.rapor_metni.config(state="normal")
        self.rapor_metni.delete("1.0", "end")
        self.rapor_metni.insert("1.0", icerik)
        self.rapor_metni.config(state="disabled")

    def _tum_verileri_yenile(self):
        self._odalari_tabloya_yaz()
        self._rezervasyonlari_tabloya_yaz()
        self._raporu_guncelle()


def arayuzu_baslat():
    pencere = tk.Tk()
    OtelArayuzUygulamasi(pencere)
    pencere.mainloop()


if __name__ == "__main__":
    arayuzu_baslat()