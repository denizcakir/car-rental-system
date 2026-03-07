"""
============================================================
MÜŞTERİ MODELİ
Customer Model
============================================================
AB üyesi ülkeler listesi EU_ULKELER değişkeninde tutulur.
Müşterinin ülkesine göre hangi vergi rejimine tabi olduğu
bu modül tarafından belirlenir.
============================================================
"""

# AB (Avrupa Birliği) üyesi ülke kodları - ISO 3166-1 alpha-2
# Kaynak: EUR-Lex, Council Directive 2006/112/EC (VAT Directive)
EU_ULKELER = {
    "AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "ES",
    "FI", "FR", "GR", "HR", "HU", "IE", "IT", "LT", "LU",
    "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK"
}


class Musteri:
    """
    Kiralama yapacak müşteriyi temsil eder.

    Parametreler
    ------------
    musteri_id  : str  - Benzersiz müşteri kimliği
    ad          : str  - Ad
    soyad       : str  - Soyad
    ulke        : str  - ISO 3166-1 alpha-2 ülke kodu (örn: "TR", "DE")
    pasaport_no : str  - Pasaport numarası
    ehliyet_no  : str  - Sürücü belgesi numarası
    email       : str  - E-posta adresi
    """

    def __init__(
        self,
        musteri_id: str,
        ad: str,
        soyad: str,
        ulke: str,
        pasaport_no: str,
        ehliyet_no: str,
        email: str
    ):
        self.musteri_id = musteri_id
        self.ad = ad
        self.soyad = soyad
        self.ulke = ulke.upper()
        self.pasaport_no = pasaport_no
        self.ehliyet_no = ehliyet_no
        self.email = email

    @property
    def tam_ad(self) -> str:
        """Ad ve soyadı birleştirir."""
        return f"{self.ad} {self.soyad}"

    @property
    def ab_vatandasi_mi(self) -> bool:
        """
        Müşterinin AB üyesi bir ülkeden olup olmadığını kontrol eder.
        Bu bilgi vergi rejimini belirlemekte kullanılır.
        """
        return self.ulke in EU_ULKELER

    @property
    def vergi_rejimi(self) -> str:
        """
        Müşterinin tabi olduğu vergi rejimini döndürür.

        AB müşterisi    → "AB_KDV"  (EU VAT Directive 2006/112/EC)
        TR müşterisi    → "TR_KDV"  (3065 sayılı KDV Kanunu)
        Diğer ülkeler   → "ULUSLAR_ARASI"
        """
        if self.ulke == "TR":
            return "TR_KDV"
        elif self.ab_vatandasi_mi:
            return "AB_KDV"
        else:
            return "ULUSLAR_ARASI"

    def __repr__(self) -> str:
        return (
            f"Musteri(id={self.musteri_id!r}, "
            f"ad={self.tam_ad!r}, "
            f"ulke={self.ulke!r}, "
            f"rejim={self.vergi_rejimi!r})"
        )
