# Araç Kiralama Sistemi

Müşteri, araç ve sözleşme bilgisinden kira bedelini, KDV'yi ve damga vergisini hesaplayan, sözleşme özetini ekrana yazan küçük bir Python programı. Türkiye ve 27 AB ülkesinin standart KDV oranlarını içerir.

**Durumu:** Prototip. Komut satırında çalışır, örnek bir müşteri ve araçla gelir. Web arayüzü ve veritabanı yoktur, girilen bilgileri kaydetmez.

## Kurulum

1. [Python](https://www.python.org/downloads/) 3.8 veya üstünü kurun. Windows'ta kurulum ekranında "Add Python to PATH" kutusunu işaretleyin.
2. Programın ZIP dosyasını bir klasöre çıkarın.
3. Çalıştırın:
   - **Windows:** `baslat.bat` dosyasına çift tıklayın.
   - **Mac ve Linux:** Klasörde terminal açıp `python3 main.py` yazın.

Başka bir paket kurmak gerekmez.

## Kendi bilgilerinizle deneme

`main.py` dosyasını bir metin düzenleyiciyle açın. Müşteri, araç, günlük fiyat ve tarih bilgilerini değiştirip kaydedin, sonra programı yeniden çalıştırın. Ülke kodu (`TR`, `DE`, `FR` gibi) uygulanacak KDV oranını belirler.

## Önemli not

Vergi oranları Aralık 2026'da kontrol edildi, sonradan değişebilir. Sözleşme metni hukuki inceleme görmemiş bir taslaktır. Gerçek bir kiralamada kullanmadan önce mali müşavirinize ve avukatınıza danışın.

---

## In English

A small Python command-line prototype that takes customer, vehicle and contract details, calculates the rental price, VAT and Turkish stamp duty, and prints a contract summary. It covers the standard VAT rates of Türkiye and the 27 EU countries. Program output is in Turkish.

Install Python 3.8 or later, unzip, then double-click `baslat.bat` on Windows or run `python3 main.py` on Mac and Linux. Edit `main.py` to try your own details. There is no web interface or database.

Tax rates were checked in December 2026 and may change. The contract text is a draft without legal review. Consult a tax adviser and a lawyer before real use.
