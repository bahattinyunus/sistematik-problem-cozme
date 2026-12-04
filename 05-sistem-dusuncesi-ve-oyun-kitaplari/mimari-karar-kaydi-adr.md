# Mimari Karar Kaydı (Architecture Decision Record — ADR)

Kritik bir teknik veya stratejik karar alındıktan 6 ay sonra ekibe yeni katılan (veya eski kararı unutan) biri mutlaka şunu sorar: **"Bunu neden bu kadar garip/böyle kurmuşuz?"** Eğer kararın *bağlamı ve elenen alternatifleri* yazılı değilse ekip ya eski hatayı tekrarlar ya da gereksiz yere sistemi baştan yazar.

**ADR**, önemli bir kararı (`Tip 1` veya yüksek etkili `Tip 2`) tek sayfada, bağlamı ve sonuçlarıyla birlikte versiyon kontrolünde saklayan hafif bir kayıt formatıdır.

---

## ADR Yaşam Döngüsü

`Önerildi (Proposed)` → `Kabul Edildi (Accepted)` → *(İleride gerekirse)* `Değiştirildi / Geçersiz Kılındı (Superseded by ADR-NNN)`

> **Altın Kural:** Eski bir ADR asla silinmez veya üzerine yazılmaz; yeni bir ADR açılarak eskisinin durumu güncellenir. Böylece sistemin karar tarihi korunur.

---

## Örnek ADR: Asenkron Olay İşleme İçin RabbitMQ Seçimi

- **ADR No:** ADR-004
- **Tarih:** 2026-11-18
- **Durum:** Kabul Edildi
- **Bağlam:** Sipariş sonrası e-posta, fatura PDF üretimi ve stok güncelleme işlemleri senkron HTTP içinde yapıldığı için yoğun saatlerde zaman aşımı yaşanıyor.
- **Karar:** Mevcut 6 kişilik backend ekibi için asenkron iş kuyruğu olarak **RabbitMQ** kullanılacak.
- **Elenen Alternatifler:**
  - *Kafka:* Yüksek replay gücü var ancak mevcut hacimde (`~400 msg/sn`) operasyonel karmaşıklığı ve bakım maliyeti yüksek ([Ağırlıklı Karar Matrisi](../03-karar-matrisleri/agirlikli-karar-matrisi.md): `3.45` vs `3.95`).
  - *PostgreSQL SKIP LOCKED:* İlk kurulum çok kolay fakat bildirim yönlendirme/dead-letter esnekliği sınırlı.
- **Olumlu/Olumsuz Sonuçlar:**
  - (+) API P99 yanıt süresi `1.4 sn`'den `140 ms`'ye düşecek.
  - (-) Ayrı bir broker kümesi izleme ve yedekleme sorumluluğu eklenecek.
- **Yeniden Değerlendirme Eşiği:** Günlük mesaj hacmi `50 milyon` üzerine çıkarsa veya uzun süreli olay tekrar oynatma (replay) zorunlu olursa karar gözden geçirilecek.

---

## Doldurulabilir ADR Şablonu

CLI ile oluşturmak için:
```bash
python ../araclar/spc_cli.py sablon adr --baslik "Önbellek Katmanı Stratejisi"
```

```markdown
# ADR-NNN: [Karar Başlığı]

- **Tarih:** YYYY-AA-GG
- **Durum:** Önerildi / Kabul Edildi / Geçersiz (ADR-XXX ile)
- **Karar Sahibi (DRI):** [İsim / Rol]

## 1. Bağlam ve Problem
[Hangi kısıtlar, metrikler ve iş gereksinimleri altında bu karar alınıyor?]

## 2. Alınan Karar
[Seçilen yaklaşım — net ve uygulanabilir ifadelerle.]

## 3. Değerlendirilen Alternatifler
- **Seçenek A:** ... (Neden seçildi / elendi?)
- **Seçenek B:** ... (Neden elendi?)

## 4. Sonuçlar ve Ödünleşmeler (Trade-offs)
- **Olumlu:** ...
- **Olumsuz / Yeni Riskler:** ...

## 5. Yeniden Değerlendirme Eşiği (Trigger)
[Hangi ölçüm veya koşul değişirse bu ADR tekrar açılır?]
```
