"""
============================================================
KİRALAMA SÖZLEŞMESİ MODELİ
Rental Agreement Model
============================================================

HUKUKİ TASLAK - YORUM SATIRI OLARAK KİRALAMA SÖZLEŞMESİ
==========================================================

# ╔══════════════════════════════════════════════════════════╗
# ║          ARAÇ KİRALAMA SÖZLEŞMESİ TASLAK METNİ         ║
# ║      (TR Hukuku + AB Hukuku Uyumlu - İkili Versiyon)    ║
# ╚══════════════════════════════════════════════════════════╝
#
# MADDE 1 – TARAFLAR
# ------------------
# İşbu Sözleşme;
#   KİRAYA VEREN (Şirket): [ŞİRKET ADI], [ADRESİ], [VERGİ NO],
#   KİRACII (Müşteri)   : [MÜŞTERİ ADI SOYADI], [PASSAPORt/TC NO],
# arasında akdedilmiştir.
#
# YASAL DAYANAK (TR):
#   - Türk Borçlar Kanunu (6098 sayılı TBK) Madde 299-338 (Kira Sözleşmesi)
#   - Karayolları Trafik Kanunu (2918 sayılı KTK)
#   - Tüketicinin Korunması Hakkında Kanun (6502 sayılı TKHK)
#     → Tüketiciye verilen hizmetlerde aydınlatma yükümlülüğü
#
# YASAL DAYANAK (AB/EU):
#   - Regulation (EC) No 261/2004 – Yolcu hakları (referans)
#   - Directive 2011/83/EU – Consumer Rights Directive
#     → Madde 6: Bilgilendirme yükümlülükleri (uzaktan ve işyeri dışı sözleşmeler)
#   - Rome I Regulation (EC No 593/2008) – Sözleşmelere uygulanacak hukuk
#     → Taraflar hukuk seçimi yapabilir; seçim yoksa hizmetin ifa edildiği
#       ülke hukuku (Türk Hukuku) uygulanır.
#
# MADDE 2 – KİRALAMA KONUSU VE SÜRESİ
# -------------------------------------
# 2.1. Kiraya veren, aşağıda tanımlanan aracı kiracıya geçici kullanım
#      amacıyla teslim etmeyi taahhüt eder.
# 2.2. Araç Bilgileri:
#      - Marka/Model : [MARKA] [MODEL]
#      - Plaka       : [PLAKA]
#      - Yıl/Renk    : [YIL] / [RENK]
#      - Yakıt       : [YAKIT_TİPİ]
#      - KM Limiti   : Günlük [KM_LIMİTİ] km; aşım bedeli [AŞIM_BEDELİ] EUR/km
# 2.3. Kiralama Süresi:
#      - Başlangıç : [BASLANGİC_TARİHİ] [BASLANGİC_SAATİ]
#      - Bitiş     : [BİTİS_TARİHİ] [BİTİS_SAATİ]
#      - Teslim/İade Yeri: [TESLİM_YERİ]
#
# MADDE 3 – KİRA BEDELİ VE ÖDEME KOŞULLARI
# ------------------------------------------
# 3.1. Günlük Kira Bedeli : [GÜNLİK_FİYAT] EUR (KDV Hariç)
# 3.2. Toplam Net Bedel   : [TOPLAM_NET] EUR
# 3.3. Uygulanacak KDV    : %[KDV_ORANI] → [KDV_TUTARI] EUR
# 3.4. Damga Vergisi (TR) : %0,948 → [DAMGA_TUTARI] EUR  (varsa)
# 3.5. TOPLAM BRÜT TUTAR  : [BRUT_TOPLAM] EUR
# 3.6. Ödeme Yöntemi      : Kredi Kartı / EFT / Nakit
# 3.7. Depozito           : [DEPOZİTO] EUR (iade koşulları Madde 7'de)
#
# NOT: AB müşterileri için fiyat EUR cinsinden düzenlenmiştir.
#      TBK Madde 99 uyarınca döviz cinsinden düzenlenen sözleşmeler
#      geçerli olmakla birlikte, ödeme TL olarak da kabul edilir.
#      Kur: İşlem günü TCMB döviz alış kuru esas alınır.
#
# MADDE 4 – TESLİM VE İADE
# -------------------------
# 4.1. Araç, mutabık kalınan tarih/saatte eksiksiz belge ve
#      tam dolu yakıt tankı ile teslim edilir.
# 4.2. İade şartı: Araç aynı koşullarda (tam yakıt, hasarsız) iade edilir.
# 4.3. Geç iade: Her başlayan saat için günlük kira bedelinin 1/24'ü uygulanır.
# 4.4. Farklı noktaya iade (One-way): Ek ücrete tabidir; önceden yazılı onay gerekir.
#
# MADDE 5 – SİGORTA VE SORUMLULUK
# --------------------------------
# 5.1. Araç, zorunlu trafik sigortası (MTPL) kapsamındadır.
#      TR: 2918 sayılı KTK Madde 91 zorunlu mali mesuliyet sigortası
#      AB: Motor Insurance Directive 2009/103/EC uyumlu sigorta
# 5.2. CDW (Collision Damage Waiver): Kiracının talebi ile eklenebilir.
#      CDW, kiracının kusuru halinde hasarı [DEDÜKTİBEL] EUR'ya kadar sınırlar.
# 5.3. PAI (Personal Accident Insurance): Opsiyonel; kişisel kaza güvencesi.
# 5.4. Kiracı alkol/uyuşturucu etkisi altında araç kullanırsa sigorta geçersizdir.
#      (TR: KTK Madde 47 / AB: Directive 2006/126/EC Madde 13)
#
# MADDE 6 – YASAKLAR / KISITLAMALAR
# ----------------------------------
# 6.1. Araç, kira sözleşmesinde belirtilen sürücü(ler) dışında kullanılamaz.
# 6.2. Araç, rekabetçi yarış, rally veya benzeri etkinliklerde kullanılamaz.
# 6.3. Uluslararası seyahat (Türkiye dışına çıkış) ancak yazılı onay ile mümkündür.
#      Not: Yeşil Kart (Green Card) sistemi AB/EEA ülkelerinde geçerlidir.
#      Kaynak: Council of Bureaux (CoB) Green Card System
# 6.4. Alt kiralama kesinlikle yasaktır.
#
# MADDE 7 – DEPOZİTO
# -------------------
# 7.1. Depozito tutarı: [DEPOZİTO] EUR – kredi kartı ön provizyon veya nakit.
# 7.2. Araç hasarsız, yakıt dolu ve zamanında iade edilirse depozito iade edilir.
# 7.3. Eksiklikler veya trafik cezalarında depozito mahsup edilir.
#      TR: İdari para cezaları KTK Madde 115'e göre araç sahibine tescil edilir;
#          kiracıya rücu hakkı saklıdır.
#
# MADDE 8 – UYUŞMAZLIK ÇÖZÜMÜ VE YETKİLİ MAHKEME
# -------------------------------------------------
# 8.1. TR Müşteriler:
#      İşbu sözleşmeden doğan uyuşmazlıklarda İstanbul Mahkemeleri ve
#      İcra Daireleri yetkilidir. Tüketici uyuşmazlıklarında Tüketici
#      Hakem Heyeti (6502 sy. TKHK Madde 66-79) başvurusu önceliklidir.
# 8.2. AB Müşteriler:
#      Rome I (EC 593/2008) Madde 6 uyarınca tüketici sözleşmelerinde
#      tüketicinin mutat ikamet ettiği ülke mahkemesi yetkili olabilir.
#      Sözleşme dili: Türkçe ve İngilizce (İngilizce metin esas alınır).
# 8.3. Alternatif Uyuşmazlık Çözümü (ADR):
#      AB müşteriler için EU Online Dispute Resolution (ODR) platformu
#      kullanılabilir: https://ec.europa.eu/consumers/odr
#
# MADDE 9 – KİŞİSEL VERİLERİN KORUNMASI
# ----------------------------------------
# 9.1. TR: 6698 sayılı KVKK uyarınca kişisel veriler işlenmektedir.
#      Açık rıza metni EK-1'de yer almaktadır.
# 9.2. AB: GDPR (Regulation (EU) 2016/679) Madde 13/14 kapsamında
#      müşteri bilgilendirilmiştir. Veri işleme amacı: Sözleşme ifası.
#      Saklama süresi: Sözleşme bitiminden 5 yıl (vergi mevzuatı gereği).
#      Veri Sorumlusu: [ŞİRKET ADI], [ILETISIM BILGISI]
#
# MADDE 10 – MÜCBIR SEBEP (Force Majeure)
# ----------------------------------------
# 10.1. Doğal afet, pandemi, grev, harp hali veya resmi mercilerin
#       yasağı durumunda sözleşme askıya alınır; taraflar birbirine
#       tazminat talep edemez (TBK Madde 136 – Borcun İfasının İmkânsızlığı).
# 10.2. AB: Directive 2011/83/EU Madde 16(b) kapsamında, mücbir sebep
#       halinde cayma hakkı sınırlandırılabilir.
#
# MADDE 11 – İMZA
# ----------------
# Kiraya Veren: ________________________  Tarih: ______
# Kiracı      : ________________________  Tarih: ______
#
# EK-1: KVKK Aydınlatma Metni
# EK-2: Araç Teslim-Tesellüm Formu (hasar/km durumu)
# EK-3: Sigorta Poliçesi Özeti
#
============================================================
"""

from datetime import date, datetime
from modules.musteri import Musteri
from modules.arac import Arac
from modules.vergi_hesaplayici import VergiHesaplayici


class KiralamaSozlesmesi:
    """
    Araç kiralama sözleşmesini temsil eder.
    Vergi hesaplamalarını VergiHesaplayici modülünden alır.

    Parametreler
    ------------
    sozlesme_id      : str      - Benzersiz sözleşme numarası
    musteri          : Musteri  - Kiracı bilgileri
    arac             : Arac     - Kiralanan araç
    baslangic_tarihi : str      - YYYY-MM-DD formatında başlangıç
    bitis_tarihi     : str      - YYYY-MM-DD formatında bitiş
    teslim_yeri      : str      - Araç teslim yeri
    depozito_eur     : float    - Depozito tutarı (EUR)
    """

    def __init__(
        self,
        sozlesme_id: str,
        musteri: Musteri,
        arac: Arac,
        baslangic_tarihi: str,
        bitis_tarihi: str,
        teslim_yeri: str = "Merkez Ofis",
        depozito_eur: float = 500.0
    ):
        self.sozlesme_id = sozlesme_id
        self.musteri = musteri
        self.arac = arac
        self.baslangic = datetime.strptime(baslangic_tarihi, "%Y-%m-%d").date()
        self.bitis = datetime.strptime(bitis_tarihi, "%Y-%m-%d").date()
        self.teslim_yeri = teslim_yeri
        self.depozito_eur = depozito_eur
        self.olusturma_tarihi = date.today()

        # Gün sayısı hesapla
        self.gun_sayisi: int = (self.bitis - self.baslangic).days
        if self.gun_sayisi <= 0:
            raise ValueError("Bitiş tarihi, başlangıç tarihinden sonra olmalıdır.")

        # Net kiralama bedeli
        self.net_bedel: float = self.arac.kira_bedeli_hesapla(self.gun_sayisi)

        # Vergi hesapla – müşterinin ülkesine göre
        vergi_mod = VergiHesaplayici()
        self.vergi_sonucu = vergi_mod.hesapla(
            baz_fiyat=self.net_bedel,
            ulke=self.musteri.ulke
        )

    def sozlesme_yazdir(self) -> None:
        """
        Sözleşme özetini ekrana basar.
        Gerçek uygulamada PDF/DOCX'e dönüştürülebilir (ReportLab / python-docx).
        """
        v = self.vergi_sonucu
        print("=" * 62)
        print(f"  ARAÇ KİRALAMA SÖZLEŞMESİ  │  No: {self.sozlesme_id}")
        print(f"  Düzenleme Tarihi: {self.olusturma_tarihi}")
        print("=" * 62)
        print(f"  KİRACII      : {self.musteri.tam_ad} ({self.musteri.ulke})")
        print(f"  Pasaport     : {self.musteri.pasaport_no}")
        print(f"  Ehliyet      : {self.musteri.ehliyet_no}")
        print(f"  E-posta      : {self.musteri.email}")
        print(f"  Vergi Rejimi : {self.musteri.vergi_rejimi}")
        print("-" * 62)
        print(f"  ARAÇ         : {self.arac.tam_adi}")
        print(f"  Plaka        : {self.arac.plaka}")
        print(f"  Kategori     : {self.arac.kategori_adi}")
        print(f"  Yakıt        : {self.arac.yakit_tipi}")
        print(f"  Günlük KM    : {self.arac.km_limiti} km")
        print("-" * 62)
        print(f"  Başlangıç    : {self.baslangic}  →  Bitiş: {self.bitis}")
        print(f"  Süre         : {self.gun_sayisi} gün")
        print(f"  Teslim Yeri  : {self.teslim_yeri}")
        print("-" * 62)
        print(f"  Net Bedel    : {v.net_bedel:.2f} EUR")
        print(f"  KDV (%{int(v.kdv_orani * 100)})    : {v.kdv_tutari:.2f} EUR")
        if v.damga_vergisi > 0:
            print(f"  Damga Verg.  : {v.damga_vergisi:.2f} EUR")
        print(f"  Toplam Vergi : {v.toplam_vergi:.2f} EUR")
        print(f"  Depozito     : {self.depozito_eur:.2f} EUR")
        print(f"  ┌────────────────────────────────────────────────┐")
        print(f"  │  GENEL TOPLAM (Brüt) : {v.brut_bedel:>10.2f} EUR          │")
        print(f"  └────────────────────────────────────────────────┘")
        print("  HUKUKİ NOTLAR:")
        for not_ in v.notlar:
            print(f"    [!] {not_}")
        print("=" * 62)
        print()

    def __repr__(self) -> str:
        return (
            f"KiralamaSozlesmesi(id={self.sozlesme_id!r}, "
            f"musteri={self.musteri.tam_ad!r}, "
            f"arac={self.arac.tam_adi!r}, "
            f"brut={self.vergi_sonucu.brut_bedel:.2f} EUR)"
        )
