# İsviçre Peyniri Modeli (Swiss Cheese Model) ve Derinlemesine Savunma

Psikolog James Reason tarafından geliştirilen **İsviçre Peyniri Modeli**, karmaşık sosyo-teknik sistemlerde felaketlerin nadiren tek bir hatadan doğduğunu gösterir. Güvenilir bir sistemde tehlike ile kaza arasında birden fazla savunma katmanı (peynir dilimi) vardır; ancak her dilimde delikler (zayıf noktalar) bulunur. **Delikler tek bir anda aynı hizaya geldiğinde** kaza gerçekleşir.

---

## Aktif Hatalar vs. Gizli Koşullar (Latent Conditions)

| Kavram | Tanım | Örnek (Yanlış Veritabanı Silinmesi) |
| :--- | :--- | :--- |
| **Aktif Hata (Active Failure)** | Olay anında ön cephedeki kişinin/kodun yaptığı doğrudan hata | Mühendis üretim (prod) yerine hazırlık (staging) sandığı terminalde `DROP` çalıştırdı |
| **Gizli Koşul (Latent Condition)** | Aylardır sistemde bekleyen tasarım, izin veya süreç boşluğu | 1) Prod ve staging prompt renkleri/isimleri aynı<br/>2) Prod DB kullanıcısında `DROP` izni açık<br/>3) Onay/yedek kurtarma testi yok |

---

## Çok Katmanlı Savunma Diyagramı

```text
  Tehlike (Hatalı Komut / Bozuk Kod / Saldırı)
     |
     v
  [ Dilim 1: Geliştirici / IDE / Linter ]       --> Delik: Linter kuralı yok
     |
     v
  [ Dilim 2: PR İnceleme & Otomatik Test ]      --> Delik: Hızlı acil PR, test atlandı
     |
     v
  [ Dilim 3: Canary Dağıtım & Otomatik Rollback]--> Delik: Doğrudan %100 açıldı
     |
     v
  [ Dilim 4: Erişim Yetkisi (Least Privilege) ]  --> Delik: Herkeste admin yetkisi var
     |
     v
  [ Dilim 5: Anlık İzleme & Yedek Geri Dönüş ]  --> Delik: Alarm eşiği çok yüksek
     |
     v
  ==> OLAY / KESİNTİ (Delikler aynı hizaya geldi!)
```

---

## Savunma Katmanı Denetim Şablonu

Bir olay yaşandıktan sonra sadece tek bir deliği kapatmak yerine **en az 3 farklı dilimi** güçlendirin:

```markdown
### İsviçre Peyniri Savunma Analizi — [Olay Başlığı]

1. **Tehlike / Tetikleyici:** ...
2. **Delinen Savunma Katmanları:**
   - Katman 1 (Önleme — Tasarım / Yetki): Neden durduramadı? ...
   - Katman 2 (Test / Doğrulama — CI / Staging): Neden yakalayamadı? ...
   - Katman 3 (Sınırlama — Canary / Rate Limit): Etkisi neden yayılmaya devam etti? ...
   - Katman 4 (Tespit / Kurtarma — Alarm / Rollback): Neden geç fark edildi veya geç dönüldü? ...
3. **Kapatılacak Delikler (En Az 3 Katman):**
   - Önleme Deliği: ...
   - Yakalama Deliği: ...
   - Kurtarma Deliği: ...
```
