# Vaka 07: B2B Üründe Kapsam Kayması ve Teknik Borç Kilitlenmesi

- **Alan:** Ürün Stratejisi / Organizasyonel Sistem Dinamiği
- **Kullanılan Araçlar:** [Cynefin Çerçevesi](../05-sistem-dusuncesi-ve-oyun-kitaplari/cynefin-karar-cercevesi.md), [Sistem Düşüncesi](../05-sistem-dusuncesi-ve-oyun-kitaplari/sistem-dusuncesi-ve-donguler.md), [RICE Skorlaması](../03-karar-matrisleri/etki-efor-matrisi.md), [RACI Matrisi](../03-karar-matrisleri/raci-ve-rapidi-sorumluluk-matrisi.md)

---

## 1. Tanımlama ve Çerçeveleme

**İlk Semptom:** Bir B2B SaaS ekibi son 6 ayda büyük müşterilerin tekil özel taleplerini ("sadece şu müşteri için özel rapor/entegrasyon") yetiştirmekten ana ürün yol haritasındaki hiçbir stratejik özelliği çıkaramadı; hata sayısı katlandı ve iki kıdemli geliştirici tükenmişlik (burnout) nedeniyle ayrılma noktasına geldi.

**Gerçek Problem Tanımı:** Her özel müşteri talebi için ana kod tabanına `if/else` istisnaları eklendikçe sistem karmaşıklığı üstel büyüdü; yeni özellik geliştirme maliyeti arttığı için ekip daha da fazla "hızlı istisna yaması" yapmak zorunda kaldı.

---

## 2. Ayrıştırma (Sistem Düşüncesi + Cynefin + RACI)

### Sistem Arketipi Tespiti: Semptomlara Kayma (Shifting the Burden)
- **Kısa Vadeli Yama:** Müşteriyi memnun etmek için ana koda özel dallanma/yama eklemek (`R` döngüsüyle teknik borcu büyütüyor).
- **Ertelenen Kök Çözüm:** Modüler eklenti/konfigürasyon arayüzü ve net kapsam kapısı (Scope Gate) kurmak.

### Cynefin Teşhisi
- Ekip **Karmaşık (Complex)** ve **Çetrefilli (Complicated)** ürün işlerini, satış ekibinin aciliyet baskısıyla **Kaotik** "hemen yarın yapalım" modunda yönetiyordu; üstelik "hayır" veya "sıraya al" kararını verecek tek bir karar sahibi (**`D` / `A` rolü**) yoktu.

---

## 3. Hipotez ve Seçenek Üretimi (RICE + Yönetişim)

1. **Kapasite Bütçesi (%70 / %20 / %10 Kuralı):** Sprint kapasitesinin `%20`'si dokunulmaz biçimde teknik borç ve sadeleştirmeye, `%70`'i çekirdek ürüne, en fazla `%10`'u acil müşteri düzeltmelerine ayrıldı.
2. **RICE + Tek Karar Sahibi (RAPID):** Tüm yeni müşteri istekleri tek bir ürün yöneticisi (`D`) tarafından RICE ile puanlandı; tek müşteriye yarayan işler otomatik olarak eklenti/webhook kapsamına itildi.
3. **ADR Zorunluluğu:** Ana koda müşteri-özel `if` eklemek yasaklandı; her istisna için [ADR](../05-sistem-dusuncesi-ve-oyun-kitaplari/mimari-karar-kaydi-adr.md) şartı getirildi.

---

## 4. Hızlı Prototipleme ve Doğrulama (2 Çeyrek / 12 Hafta)

- İlk 4 haftada en çok hata üreten 3 özel müşteri modülü ana koddan ayrılıp genel amaçlı bir webhook/konfigürasyon motoruna taşındı.
- Özel talep geliştirme eforu için müşteri başına ek sözleşme/RICE eşiği uygulandı; 14 talepten yalnızca 3 tanesi genel ürüne değer kattığı için çekirdeğe alındı.
- **12 Hafta Sonundaki Ölçüm:**
  - Çekirdek yol haritası teslimat oranı: `%18` → **`%82`**
  - Müşteri kaynaklı regresyon hataları: haftalık `11` → **`2`**
  - Yeni özellik geliştirme ortalama süresi: `3.5 hafta` → **`6 gün`**

---

## 5. Standartlaştırma ve Kalıcı Önlemler

- [x] **Sürdürülebilir Kapasite Sözleşmesi:** `%20` teknik iyileştirme kotası her çeyrek planlamasında korunuyor.
- [x] **Genel Amaçlılık Testi:** *"Bu özelliği gelecek 10 müşteri daha kullanacak mı?"* sorusuna hayır yanıtı alınan işler çekirdeğe alınmıyor.
- [x] **RACI Netliği:** Kapsam değişikliklerinde karar sahibi (`A/D`) ve girdi verenler (`C/I`) yazılı hale getirildi.
