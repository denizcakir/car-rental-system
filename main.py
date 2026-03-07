"""
============================================================
ARAÇ KİRALAMA SİSTEMİ - ANA GİRİŞ NOKTASI
Car Rental System - Main Entry Point
============================================================
Yazar / Author : Kilo Code (Universal Master Architect)
Versiyon       : 1.0.0
Tarih          : 2026-03-07
Standartlar    : ISO 9001, ISO 31000, EU Directive 2006/112/EC,
                 Türk KDV Kanunu (3065 sayılı Kanun)
============================================================
"""

from modules.musteri import Musteri
from modules.arac import Arac
from modules.kiralama import KiralamaSozlesmesi
from modules.vergi_hesaplayici import VergiHesaplayici

def main():
    """
    Sistemin ana akış fonksiyonu.
    Demo amaçlı örnek bir kiralama senaryosu çalıştırır.
    """

    print("=" * 60)
    print("   ARAÇ KİRALAMA SİSTEMİ v1.0 - AB/TR VERGİ MODÜLÜ")
    print("=" * 60)

    # --- 1. MÜŞTERİ OLUŞTUR ---
    musteri_tr = Musteri(
        musteri_id="TR-001",
        ad="Ahmet",
        soyad="Yılmaz",
        ulke="TR",
        pasaport_no="A12345678",
        ehliyet_no="06AB123456",
        email="ahmet.yilmaz@email.com"
    )

    musteri_ab = Musteri(
        musteri_id="EU-001",
        ad="Hans",
        soyad="Müller",
        ulke="DE",  # Almanya - AB üyesi
        pasaport_no="C98765432",
        ehliyet_no="DE-M-123456",
        email="hans.mueller@email.de"
    )

    # --- 2. ARAÇ OLUŞTUR ---
    arac = Arac(
        plaka="34 ABC 123",
        marka="Toyota",
        model="Corolla",
        yil=2023,
        kategori="B",           # B = Orta Sınıf
        gunluk_fiyat_eur=85.0,  # EUR cinsinden baz fiyat
        km_limiti=300,
        yakit_tipi="Hybrid"
    )

    # --- 3. VERGİ HESAPLA (TR ve AB için karşılaştırmalı) ---
    vergi_mod = VergiHesaplayici()

    print("\n[*] VERGI KARSILASTIRMA TABLOSU")
    print("-" * 60)
    vergi_mod.karsilastirmali_rapor(
        baz_fiyat=arac.gunluk_fiyat_eur * 7,  # 7 günlük kiralama
        ulke_musteri="TR"
    )
    vergi_mod.karsilastirmali_rapor(
        baz_fiyat=arac.gunluk_fiyat_eur * 7,
        ulke_musteri="DE"
    )

    # --- 4. KİRALAMA SÖZLEŞMESİ OLUŞTUR (TR müşteri) ---
    print("\n[+] SOZLESME OLUSTURULUYOR (TR Musteri)...")
    sozlesme_tr = KiralamaSozlesmesi(
        sozlesme_id="KIRA-2026-001",
        musteri=musteri_tr,
        arac=arac,
        baslangic_tarihi="2026-03-10",
        bitis_tarihi="2026-03-17",
        teslim_yeri="İstanbul Havalimanı"
    )
    sozlesme_tr.sozlesme_yazdir()

    print("\n[+] SOZLESME OLUSTURULUYOR (AB/DE Musteri)...")
    sozlesme_ab = KiralamaSozlesmesi(
        sozlesme_id="KIRA-2026-002",
        musteri=musteri_ab,
        arac=arac,
        baslangic_tarihi="2026-03-10",
        bitis_tarihi="2026-03-17",
        teslim_yeri="İstanbul Havalimanı"
    )
    sozlesme_ab.sozlesme_yazdir()


if __name__ == "__main__":
    main()
