"""
============================================================
VERGİ HESAPLAYICI MODÜLÜ
Tax Calculator Module - AB / TR Karşılaştırmalı
============================================================

YASAL DAYANAK VE REFERANSLAR:
-------------------------------

🇹🇷 TÜRKİYE (TR):
  - Katma Değer Vergisi Kanunu (3065 sayılı Kanun)
  - Araç kiralama hizmetleri: %20 KDV (2024 itibarıyla)
    (Önceki oran: %18 → 2023'te %20'ye yükseltildi)
  - Motorlu Taşıtlar Vergisi (MTV): Araç sahibine uygulanır,
    kiracıya yansıtılmaz; ancak kiralama bedeline dahil edilebilir.
  - ÖTV (Özel Tüketim Vergisi): Kiralama hizmetinde uygulanmaz.
    Sadece araç satışında uygulanır.
  - Damga Vergisi: Kira sözleşmelerinde toplam kira bedeli üzerinden
    binde 1,89 (488 sayılı Damga Vergisi Kanunu, Tablo I/A-2, 2026)

🇪🇺 AVRUPA BİRLİĞİ (AB/EU):
  - Council Directive 2006/112/EC (VAT Directive - KDV Yönergesi)
  - Araç kiralama, hizmet sunumunun gerçekleştiği yerde
    vergilendirilir (Madde 44 / 45).
  - Standart KDV oranları ülkeden ülkeye değişir:
    Almanya (DE): %19
    Fransa (FR):  %20
    İtalya (IT):  %22
    İspanya (ES): %21
    Hollanda (NL): %21
    Polonya (PL): %23
    (Kaynak: European Commission VAT Rates, 2026)
  - Yabancı müşterilere hizmet ihracatında "reverse charge"
    mekanizması uygulanabilir (B2B işlemler için).
  - AB'de araç kiralamada ek ücret olarak "Airport Surcharge"
    ve çevre vergisi (CO2 tax) bulunabilir.

NOT: Bu modül eğitim/prototip amaçlıdır. Gerçek uygulamada
     güncel vergi dairesi tebliğlerine ve beyannamelerine
     göre hareket ediniz.
============================================================
"""

from dataclasses import dataclass, field
from typing import Dict


# -----------------------------------------------------------------
# KDV ORANLARI VERİ TABANI
# Kaynak: European Commission – VAT Rates (2026)
#         + TR Gelir İdaresi Başkanlığı (GİB) oranları
# -----------------------------------------------------------------
KDV_ORANLARI: Dict[str, float] = {
    # Türkiye
    "TR": 0.20,   # %20 - Araç kiralama hizmetleri (2023+ güncel oran)

    # AB Üye Devletleri (standart KDV oranı)
    "DE": 0.19,   # Almanya
    "FR": 0.20,   # Fransa
    "IT": 0.22,   # İtalya
    "ES": 0.21,   # İspanya
    "NL": 0.21,   # Hollanda
    "PL": 0.23,   # Polonya
    "PT": 0.23,   # Portekiz
    "BE": 0.21,   # Belçika
    "AT": 0.20,   # Avusturya
    "SE": 0.25,   # İsveç
    "DK": 0.25,   # Danimarka
    "FI": 0.255,  # Finlandiya
    "GR": 0.24,   # Yunanistan
    "HU": 0.27,   # Macaristan (AB'nin en yüksek KDV'si)
    "CZ": 0.21,   # Çek Cumhuriyeti
    "RO": 0.21,   # Romanya
    "BG": 0.20,   # Bulgaristan
    "HR": 0.25,   # Hırvatistan
    "SK": 0.23,   # Slovakya
    "SI": 0.22,   # Slovenya
    "IE": 0.23,   # İrlanda
    "LU": 0.17,   # Lüksemburg (AB'nin en düşük KDV'si)
    "CY": 0.19,   # Kıbrıs
    "MT": 0.18,   # Malta
    "LV": 0.21,   # Letonya
    "LT": 0.21,   # Litvanya
    "EE": 0.24,   # Estonya

    # AB dışı / Varsayılan
    "DEFAULT": 0.20,
}

# Damga Vergisi oranı (Türkiye - 488 sayılı Kanun, Tablo I/A-2, 2026)
# Kira sözleşmelerinde binde 1,89 uygulanır (genel sözleşme oranı binde 9,48'dir).
TR_DAMGA_VERGISI_ORANI: float = 0.00189


@dataclass
class VergiSonucu:
    """
    Vergi hesaplama sonucunu yapısal olarak tutar.

    Alanlar
    -------
    ulke            : str   - Ülke kodu
    net_bedel       : float - KDV öncesi tutar (EUR)
    kdv_orani       : float - Uygulanan KDV oranı (ondalık)
    kdv_tutari      : float - Hesaplanan KDV (EUR)
    damga_vergisi   : float - Damga vergisi (sadece TR, EUR)
    toplam_vergi    : float - Tüm vergilerin toplamı (EUR)
    brut_bedel      : float - Tüm vergiler dahil toplam (EUR)
    notlar          : list  - Hukuki/vergisel açıklama notları
    """
    ulke: str
    net_bedel: float
    kdv_orani: float
    kdv_tutari: float
    damga_vergisi: float
    toplam_vergi: float
    brut_bedel: float
    notlar: list = field(default_factory=list)


class VergiHesaplayici:
    """
    AB ve TR vergi rejimlerine göre kiralama bedelini hesaplar.

    Kullanım
    --------
    >>> hesaplayici = VergiHesaplayici()
    >>> sonuc = hesaplayici.hesapla(baz_fiyat=595.0, ulke="TR")
    >>> print(sonuc.brut_bedel)
    """

    def hesapla(self, baz_fiyat: float, ulke: str) -> VergiSonucu:
        """
        Verilen ülke koduna göre tüm vergileri hesaplayarak
        VergiSonucu nesnesi döndürür.

        Parametreler
        ------------
        baz_fiyat : float - Net kiralama bedeli (vergisiz, EUR)
        ulke      : str   - ISO 3166-1 alpha-2 ülke kodu

        Döndürür
        --------
        VergiSonucu
        """
        ulke = ulke.upper()
        kdv_orani = KDV_ORANLARI.get(ulke, KDV_ORANLARI["DEFAULT"])
        kdv_tutari = round(baz_fiyat * kdv_orani, 2)
        notlar = []

        # -------------------------------------------------------
        # TÜRK VERGİ REJİMİ ÖZEL HESAPLAMASI
        # -------------------------------------------------------
        damga_vergisi = 0.0
        if ulke == "TR":
            # 3065 sayılı KDV Kanunu – Araç kiralama %20 oranına tabidir.
            # Damga vergisi: 488 sayılı Kanun Ek-1, I/A-2.
            # Kira sözleşmeleri: mukavele süresine göre toplam kira bedeli
            # üzerinden binde 1,89 oranında damga vergisi alınır.
            damga_vergisi = round(baz_fiyat * TR_DAMGA_VERGISI_ORANI, 2)
            notlar.append(
                "TR: KDV %20 (3065 sy. Kanun). "
                "Damga Vergisi: binde 1,89 (488 sy. Kanun, Tablo I/A-2)."
            )
            notlar.append(
                "TR: MTV araç sahibine ait olup fiyata dahil edilmiştir."
            )
            notlar.append(
                "TR: ÖTV yalnızca araç alım-satımında uygulanır; kiralamada geçerli değildir."
            )
        # -------------------------------------------------------
        # AB VERGİ REJİMİ ÖZEL HESAPLAMASI
        # -------------------------------------------------------
        elif ulke in KDV_ORANLARI:
            notlar.append(
                f"AB ({ulke}): KDV %{kdv_orani * 100:g} "
                f"(Council Directive 2006/112/EC – Madde 44/45)."
            )
            notlar.append(
                "AB: Araç kiralama 'use and enjoyment' kuralına tabi olabilir; "
                "hizmetin sunulduğu yer vergilendirme kriteridir."
            )
            if ulke != "TR":
                notlar.append(
                    "AB: B2B işlemlerde alıcı ülkede 'reverse charge' mekanizması "
                    "uygulanabilir (Madde 196)."
                )
        else:
            notlar.append(
                f"Bilinmeyen ülke ({ulke}). Varsayılan KDV oranı (%20) uygulandı."
            )

        toplam_vergi = round(kdv_tutari + damga_vergisi, 2)
        brut_bedel = round(baz_fiyat + toplam_vergi, 2)

        return VergiSonucu(
            ulke=ulke,
            net_bedel=baz_fiyat,
            kdv_orani=kdv_orani,
            kdv_tutari=kdv_tutari,
            damga_vergisi=damga_vergisi,
            toplam_vergi=toplam_vergi,
            brut_bedel=brut_bedel,
            notlar=notlar
        )

    def karsilastirmali_rapor(self, baz_fiyat: float, ulke_musteri: str) -> None:
        """
        TR ve müşterinin ülkesi için karşılaştırmalı rapor yazdırır.

        Parametreler
        ------------
        baz_fiyat    : float - Net kiralama bedeli (EUR)
        ulke_musteri : str   - Müşterinin ülkesi (ISO kodu)
        """
        sonuc = self.hesapla(baz_fiyat, ulke_musteri)

        print(f"\n  Ülke/Rejim   : {sonuc.ulke}")
        print(f"  Net Bedel    : {sonuc.net_bedel:.2f} EUR")
        print(f"  KDV Oranı    : %{sonuc.kdv_orani * 100:g}")
        print(f"  KDV Tutarı   : {sonuc.kdv_tutari:.2f} EUR")
        if sonuc.damga_vergisi > 0:
            print(f"  Damga Vergisi: {sonuc.damga_vergisi:.2f} EUR")
        print(f"  Toplam Vergi : {sonuc.toplam_vergi:.2f} EUR")
        print(f"  BRÜT TOPLAM  : {sonuc.brut_bedel:.2f} EUR")
        print("  Notlar:")
        for not_ in sonuc.notlar:
            print(f"    [!] {not_}")
        print()
