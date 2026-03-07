"""
============================================================
ARAÇ MODELİ
Vehicle Model
============================================================
Araç kategorileri ACRISS kodlama sistemine göre tanımlanmıştır.
Kaynak: ACRISS Car Classification Code (ISO/TS 14791'e paralel)
============================================================
"""

# ACRISS'e göre araç kategorileri ve açıklamaları
ARAC_KATEGORILERI = {
    "A": "Mini",
    "B": "Orta Sınıf (Economy)",
    "C": "Kompakt",
    "D": "Standart",
    "E": "Büyük (Full-size)",
    "F": "Premium",
    "G": "SUV / 4x4",
    "H": "Van / Minibüs",
    "L": "Lüks",
    "S": "Spor"
}


class Arac:
    """
    Kiralanabilir bir aracı temsil eder.

    Parametreler
    ------------
    plaka           : str   - Araç plakası
    marka           : str   - Araç markası
    model           : str   - Araç modeli
    yil             : int   - Üretim yılı
    kategori        : str   - ACRISS kategori kodu (A-S)
    gunluk_fiyat_eur: float - Günlük kiralama bedeli (EUR)
    km_limiti       : int   - Günlük km limiti
    yakit_tipi      : str   - Yakıt tipi (Benzin/Dizel/Hybrid/Elektrik)
    musait_mi       : bool  - Araç müsait mi?
    """

    def __init__(
        self,
        plaka: str,
        marka: str,
        model: str,
        yil: int,
        kategori: str,
        gunluk_fiyat_eur: float,
        km_limiti: int = 300,
        yakit_tipi: str = "Benzin",
        musait_mi: bool = True
    ):
        self.plaka = plaka
        self.marka = marka
        self.model = model
        self.yil = yil
        self.kategori = kategori.upper()
        self.gunluk_fiyat_eur = gunluk_fiyat_eur
        self.km_limiti = km_limiti
        self.yakit_tipi = yakit_tipi
        self.musait_mi = musait_mi

    @property
    def kategori_adi(self) -> str:
        """ACRISS koduna göre kategori adını döndürür."""
        return ARAC_KATEGORILERI.get(self.kategori, "Bilinmeyen Kategori")

    @property
    def tam_adi(self) -> str:
        """Araç tam adını döndürür."""
        return f"{self.yil} {self.marka} {self.model}"

    def kira_bedeli_hesapla(self, gun_sayisi: int) -> float:
        """
        Belirtilen gün sayısı için toplam baz kiralama bedelini hesaplar.
        KDV/vergi dahil değildir; ham (net) bedeldir.

        Parametreler
        ------------
        gun_sayisi : int - Kiralama süresi (gün)

        Döndürür
        --------
        float - Toplam net bedel (EUR)
        """
        if gun_sayisi <= 0:
            raise ValueError("Gün sayısı 0'dan büyük olmalıdır.")
        return round(self.gunluk_fiyat_eur * gun_sayisi, 2)

    def __repr__(self) -> str:
        return (
            f"Arac(plaka={self.plaka!r}, "
            f"tam_adi={self.tam_adi!r}, "
            f"kategori={self.kategori_adi!r}, "
            f"gunluk={self.gunluk_fiyat_eur} EUR)"
        )
