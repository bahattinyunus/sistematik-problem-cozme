# Katkıda Bulunma Rehberi

Bu depo; yazılım mimarisi, otonom sistemler, operasyon ve organizasyon yönetimi alanlarında uygulanabilir problem çözme pratiklerini bir araya getiren açık bir bilgi tabanı ve araç setidir. Katkılarınız memnuniyetle karşılanır.

## Katkı Türleri

1. **Yeni Vaka Analizi:** Gerçekçi veya anonimleştirilmiş bir kriz/mühendislik vakasını [Vaka Şablonu](04-vaka-analizleri/vaka-sablonu.md) yapısına uygun şekilde `04-vaka-analizleri/` altına ekleyin.
2. **Zihinsel Model veya Karar Çerçevesi:** Uygulama adımları, örnek senaryo ve doldurulabilir şablon içerecek şekilde ilgili klasöre (`01-kok-neden-analizi/`, `02-zihinsel-modeller/` veya `03-karar-matrisleri/`) ekleyin.
3. **CLI Araç Geliştirmeleri:** `araclar/spc_cli.py` için yeni analiz komutları veya mevcut komutlara iyileştirmeler ekleyin; dış bağımlılık eklemeden yalnızca Python standart kütüphanesini kullanın.

## Standartlar ve Kalite Kuralları

- **Kodlama (Encoding):** Tüm dosyalar **UTF-8 (BOM'suz)** ve LF/temiz satır sonlarıyla kaydedilmelidir. UTF-16 veya BOM içeren dosyalar kabul edilmez.
- **Markdown Biçimi:**
  - Açılan her kod bloğu (```` ``` ````) kapatılmalıdır.
  - Başlık hiyerarşisi (`#`, `##`, `###`) tutarlı olmalıdır.
  - Göreli bağlantılar hedef dosya ve `#anchor` başlıklarıyla birebir eşleşmelidir.
- **İçerik Kalitesi:** Soyut tanımlar yerine mekanizma, kullanım eşiği, somut örnek ve doldurulabilir şablon sunun.
- **Test Kapsamı:** `araclar/` altında yapılan her kod değişikliği için `araclar/tests/test_spc_cli.py` içinde birim testi ekleyin.

## Göndermeden Önce Doğrulama

Pull Request açmadan önce depo kök dizininde aşağıdaki iki komutu çalıştırın:

```bash
python araclar/spc_cli.py dogrula
python -m unittest discover -s araclar/tests -v
```

Her iki komut da sıfır hata koduyla tamamlanmalıdır.

## İletişim ve Lisans

Depoya yapılan tüm katkılar [MIT Lisansı](LICENSE) kapsamında değerlendirilir.
