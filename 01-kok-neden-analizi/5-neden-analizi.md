# 5 Neden Analizi (5 Whys)

**5 Neden**, Sakichi Toyoda tarafından Toyota Üretim Sistemi'nde geliştirilen; görünen bir problemden başlayarak her yanıtın ardından **"Neden?"** sorusunu sorup sistemik kök kusura ulaşmayı amaçlayan bir kök neden analizi tekniğidir.

> Sayı "5" bir dogma değildir; bazı sorunlarda kök nedene 3 adımda, bazılarında 7 adımda ulaşılır. Kriter, **"Bunu önlersek sınıfındaki tüm gelecek hatalar da önlenir mi?"** sorusuna evet diyebilmektir.

---

## Uygulama Kuralları

1. **Suçlamadan uzak durun:** "Operatör yanlış butona bastı" yerine "Yanlış işlemin geri dönüşsüz çalışmasını engelleyen onay mekanizması yoktu" yaklaşımını benimseyin.
2. **Her basamağı kanıta bağlayın:** Varsayımlar yerine ölçüm, log veya olay kaydı kullanın.
3. **Gerektiğinde dallandırın:** Gerçek sistemlerde bir sonucun birden fazla eşzamanlı nedeni olabilir. Tek çizgiye sığmıyorsa dallanan 5 Neden veya [Balık Kılçığı](balik-kilcigi-ishikawa.md) kullanın.
4. **Süreç / Sistem katmanında durun:** Bireysel dikkatsizlikte değil; tasarım, test, gözlemlenebilirlik veya süreç eksikliğinde durun.

---

## Sık Yapılan Hatalar

| Hata Türü | Örnek Yanlış Çıktı | Doğru Düzeltme |
| :--- | :--- | :--- |
| **Erken Durma** | "Sunucu RAM'i doldu çünkü trafik arttı." (Durdu) | Trafik artışında bellek sınırının neden aşıldığını ve otomatik ölçeklemenin neden tetiklenmediğini sorgula. |
| **Kişiyi Suçlama** | "Geliştirici test yazmayı unuttu." | "Test kapsamı düşüklüğünü engelleyen otomatik CI kalite kapısı neden aktif değildi?" |
| **Tek Çizgi Yanılgısı** | İki bağımsız tetikleyiciyi zorla tek zincire bağlamak | `Dal A` ve `Dal B` olarak iki ayrı zincir açmak. |

---

## Örnek Uygulama (Ödeme Bildirimi Gecikmesi)

**Problem Tanımı:** `14 Kasım` günü `14:10–14:42` arasında sipariş onay e-postaları müşterilere 30+ dakika gecikmeli ulaştı.

1. **Neden** e-postalar gecikti?
   → Mesaj kuyruğundaki (`email_queue`) işçi süreçler (workers) mesajları tüketemedi ve kuyrukta 42.000 mesaj birikti.
2. **Neden** işçi süreçler mesajları tüketemedi?
   → İşçilerin tamamı harici SMTP sağlayıcısına açılan HTTP isteklerinde zaman aşımı (timeout) bekleyerek bloke oldu.
3. **Neden** işçiler bloke oldu?
   → SMTP istemci kütüphanesinde `timeout` değeri tanımlı değildi; varsayılan olarak sonsuz bekleme (veya OS TCP timeout ~127 sn) devredeydi.
4. **Neden** `timeout` olmadan canlı ortama çıkıldı?
   → Üçüncü parti entegrasyonlarında zorunlu `connect/read timeout` ve devre kesici (circuit breaker) kontrolü kod inceleme (PR) ve statik analiz listesinde yoktu.
5. **Neden** bu kontrol sistemde standart değil? (Kök Neden)
   → Harici ağ çağrıları için ortak bir HTTP/SMTP istemci sarmalayıcısı (wrapper) ve üretim öncesi kaos/gecikme testi (fault injection) standardı oluşturulmamış.

**Dallanan Ek Neden (Dal B):**
- SMTP sağlayıcısı o saatte hız sınırı (rate limit) uyguladı ve bizim sistemimizde geri çekilme (exponential backoff) yerine anında tekrar deneme (retry storm) vardı.

**Kalıcı Sistemik Önlemler:**
- Tüm harici çağrılar için varsayılan `timeout=5s` ve devre kesici içeren ortak istemci paketi zorunlu kılındı.
- Kuyruk gecikmesi (queue lag > 5 dk) için erken uyarı alarmı eklendi.

---

## Doldurulabilir 5 Neden Şablonu

```markdown
### 5 Neden Analizi — [Olay / Problem Başlığı]

- **Tarih:** YYYY-AA-GG
- **Analizi Yapan:** [İsim / Ekip]
- **Problem Tanımı (Ne, Nerede, Ne Zaman, Etki):** ...

#### Ana Zincir (Dal A)
1. **Neden?** ...
   - *Kanıt:* [Log / Metrik / Gözlem]
2. **Neden?** ...
   - *Kanıt:* ...
3. **Neden?** ...
   - *Kanıt:* ...
4. **Neden?** ...
   - *Kanıt:* ...
5. **Neden? (Kök Neden):** ...
   - *Kanıt:* ...

#### İkincil Zincir (Dal B — Gerekirse)
1. **Neden?** ...
2. **Neden?** ...

#### Doğrulama Testi
- [ ] Kök neden ortadan kaldırıldığında üstteki tüm nedenlerin tekrar oluşması engelleniyor mu?
- [ ] Kök neden insan hatası yerine sistem/süreç eksikliğine mi işaret ediyor?

#### Kalıcı Aksiyonlar
| Aksiyon | Tür (Önleme / Tespit / Azaltma) | Sorumlu | Hedef Tarih |
| :--- | :--- | :--- | :--- |
| ... | ... | ... | ... |
```
