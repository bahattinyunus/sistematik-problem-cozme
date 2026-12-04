# Vaka 06: Veri Hattında Sessiz Bozulma ve Haftalar Sonra Fark Edilen Yanlış Raporlar

- **Alan:** Veri Mühendisliği / Analitik ve ML Güvenilirliği
- **Kullanılan Araçlar:** [İsviçre Peyniri Modeli](../01-kok-neden-analizi/isvicre-peyniri-modeli.md), [FMEA Risk Analizi](../03-karar-matrisleri/risk-analizi-ve-fmea.md), [Bayesci Düşünme](../02-zihinsel-modeller/bayesci-guncelleme-ve-olasiksal-dusunme.md)

---

## 1. Tanımlama ve Çerçeveleme

**İlk Semptom:** Finans ekibi aylık kapanışta fatura toplamlarının muhasebe kayıtlarıyla `%11` tutarsız olduğunu fark etti. Veri boru hattı (ETL/ELT) görevleri **son 24 gün boyunca teknik olarak "Başarılı (Yeşil)"** görünmüştü; tek bir hata logu veya çökme alarmı yoktu.

**Gerçek Problem Tanımı:** Yukarı akış (upstream) sipariş servisinde bir para birimi alanı (`amount_minor_units`) sessizce kuruş yerine TL göndermeye başladığı halde veri hattı hiçbir anlamsal doğrulama yapmadan veriyi yazmış ve hatalı çıktıyı 3 hafta boyunca yaymış.

---

## 2. Ayrıştırma (İsviçre Peyniri + FMEA)

### Delinen 4 Savunma Katmanı
1. **Dilim 1 (Üretici Servis — Sözleşme):** API ve olay şemasında (`JSON`) birim veya versiyon zorunluluğu yoktu.
2. **Dilim 2 (Veri Alımı — Ingestion):** Veri hattı yalnızca `HTTP 200` ve geçerli JSON olup olmadığına baktı; alan aralığı (`min/max`) veya dağılım kayması kontrol edilmedi.
3. **Dilim 3 (Dönüşüm — DBT/SQL):** İşlem başarılı satır sayısı `> 0` ise yeşil geçti; ortalama işlem tutarındaki `100x` düşüşü veya dağılım değişimini kıyaslamadı.
4. **Dilim 4 (Tüketim / Rapor):** Muhasebe mutabakatı günlük değil, yalnızca ay sonunda yapılıyordu.

### FMEA Tespiti
- `S (Şiddet) = 9` (Finansal raporlama hatası)
- `O (Olasılık) = 4` (Sık şema değişikliği)
- `T (Tespit Zorluğu) = 10` (Sistem yeşil görünüyor, müşteri/finans bulana kadar fark edilmiyor!)
- **RPN = `9 × 4 × 10 = 360` (Kritik!)**

---

## 3. Hipotez ve Seçenek Üretimi

| Seçenek | Tespit Zorluğunu (T) Düşürme | Maliyet / Efor | Karar |
| :--- | :--- | :---: | :--- |
| **Seçenek A:** Tüm değişikliklerde manuel ekip onayı istemek | Düşük (insan yine kaçırır) | Yüksek sürtünme | Reddedildi |
| **Seçenek B:** Şema Sözleşmesi (Data Contract) + Otomatik Dağılım Kapısı + Günlük Mutabakat | `T = 10` → **`T = 2`** (RPN `360` → `36`) | Orta (1.5 hafta) | **Seçildi** |

---

## 4. Hızlı Prototipleme ve Doğrulama

1. Kritik finans olaylarına versiyonlu `JSON Schema` doğrulaması ve birim alanı (`currency`, `scale`) eklendi.
2. Veri ambarı boru hattına 3 otomatik veri kalitesi testi kondu:
   - Null / negatif tutar testi
   - Önceki 7 günün medyan tutarına göre `±%35` anomali kapısı (devre kesici: hatalı parti canlı tabloya yazılmadan karantinaya alınır)
   - Gece yarısı otomatik kaynak-hedef satır ve toplam tutar mutabakatı
3. **Doğrulama:** Hazırlık ortamında kasıtlı `100x` birim hatası enjekte edildi; boru hattı **45 saniye içinde** partiyi karantinaya alıp alarm üretti.

---

## 5. Standartlaştırma ve Kalıcı Önlemler

- [x] **Veri Sözleşmesi (Data Contract):** Üretici ve tüketici ekipler arasında CI'da doğrulanan şema testi zorunlu kılındı.
- [x] **"Yeşil Ama Bozuk" Yasağı:** Hiçbir ETL görevi anlamsal doğrulama (satır sayısı + temel toplam kontrolü) geçmeden başarılı sayılmıyor.
- [x] **Geriye Dönük Düzeltme (Backfill) Runbook'u:** 24 günlük veri izole edilip yeniden işlendi; mutabakat açığı `%0.00`'a indirildi.
