# Suçlamasız Olay Sonrası İnceleme (Blameless Postmortem) Şablonu

Bir olay yaşandıktan sonra temel amaç **"Kim hata yaptı?"** sorusunu sormak değil, **"İyi niyetli bir mühendisin bu hatayı yapmasına sistem nasıl izin verdi?"** sorusunu yanıtlamaktır.

Bu şablonu doğrudan kopyalayabilir veya CLI üzerinden üretebilirsiniz:
```bash
python ../araclar/spc_cli.py sablon postmortem --baslik "Olay Başlığı" --cikti olay-raporu.md
```

---

## Şablon

```markdown
# Olay Sonrası İnceleme: [Kısa ve Net Olay Başlığı]

- **Olay Kodu:** INC-YYYY-NNN
- **Tarih:** YYYY-AA-GG
- **Önem Derecesi:** SEV-1 / SEV-2 / SEV-3
- **Olay Yöneticisi (IC):** [İsim]
- **Katılımcılar:** [İsimler / Ekipler]
- **Durum:** Taslak / İncelendi / Aksiyonlar Takip Ediliyor

---

## 1. Yönetici Özeti (3–5 Cümle)
[Ne oldu, kim etkilendi, ne kadar sürdü, nasıl çözüldü ve temel kök neden neydi?]

## 2. Etki Metrikleri
| Metrik | Değer |
| :--- | :--- |
| **Tespit Süresi (MTTD)** | ... dakika |
| **Müdahale ve Çözüm Süresi (MTTR)** | ... dakika |
| **Etkilenen Kullanıcı / İstek Oranı** | %... (~... kullanıcı) |
| **SLA / SLO Bütçe Tüketimi** | %... |
| **Finansal / Operasyonel Etki** | ... |

## 3. Zaman Çizelgesi (UTC+3)
| Saat | Olay / Aksiyon | Kaynak |
| :--- | :--- | :--- |
| `14:02` | Değişiklik / Tetikleyici gerçekleşti (`commit abc123`) | CI/CD |
| `14:09` | İlk anomali müşteriler/alarmlar tarafından fark edildi | İzleme / Destek |
| `14:14` | Olay kanalı açıldı, triyaj başladı | On-call |
| `14:26` | Geçici azaltma uygulandı (geri alma / özellik bayrağı kapatma) | Mühendislik |
| `14:35` | Metrikler normale döndü, olay kapatıldı | İzleme |

## 4. Kök Neden Analizi (5 Neden / Balık Kılçığı Özeti)
- **Tetikleyici:** ...
- **Kök Neden 1 (Teknik):** ...
- **Kök Neden 2 (Süreç / Test / Alarm):** ...

## 5. Değerlendirme
### Ne İyi Gitti?
- ...
### Ne Şansa Kaldı veya Zorlaştı?
- ...
### Tespit ve Müdahale Gecikmesi Neden Oluştu?
- ...

## 6. Kalıcı Aksiyon Planı
> Sorumlusu ve hedef tarihi olmayan aksiyonlar rapordan çıkarılmalıdır.

| ID | Aksiyon | Tür (Önleme / Tespit / Azaltma) | Sorumlu | Hedef Tarih | Durum |
| :--- | :--- | :--- | :--- | :--- | :--- |
| ACT-01 | ... | Önleme | ... | YYYY-AA-GG | Açık |
| ACT-02 | ... | Tespit | ... | YYYY-AA-GG | Açık |
| ACT-03 | ... | Azaltma | ... | YYYY-AA-GG | Açık |
```
