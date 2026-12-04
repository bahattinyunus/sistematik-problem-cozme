# Eisenhower Matrisi (Aciliyet vs. Önem)

Dwight D. Eisenhower'ın sözüyle: *"Önemli olan nadiren acildir; acil olan da nadiren önemlidir."* Bu matris, sürekli yangın söndürme modundan çıkıp **kök neden önleyici stratejik işlere** zaman ayırmanızı sağlar.

---

## 4 Kadran Yapısı

```text
                    ACİL (Zaman Baskısı Yüksek)        ACİL DEĞİL (Zaman Baskısı Düşük)
               +------------------------------------+------------------------------------+
  ÖNEMLİ       |  1. HEMEN YAP (Do)                 |  2. PLANLA (Schedule)              |
  (Hedefe      |  - Üretim kesintileri, SEV-1       |  - Kök neden önleme, otomasyon     |
   Doğrudan    |  - Güvenlik açıkları               |  - Mimari sadeleştirme, testler    |
   Katkı)      |  - Kritik müşteri taahhütleri      |  - Dokümantasyon ve eğitim         |
               +------------------------------------+------------------------------------+
  ÖNEMLİ DEĞİL |  3. DEVRET / OTOMATİZE ET (Delegate) |  4. ELE / REDDET (Eliminate)       |
  (Hedefe      |  - Rutin onaylar, raporlamalar     |  - Amaçsız toplantılar             |
   Katkısı     |  - Tekrarlayan manuel istekler     |  - Düşük değerli ince ayarlar      |
   Düşük)      |  - Yanlış eşikli gürültü alarmları |  - Kapsam dışı özellik istekleri   |
               +------------------------------------+------------------------------------+
```

---

## Mühendislik ve Operasyon İpuçları

1. **Kadran 1'i Küçültmenin Tek Yolu Kadran 2'dir:** Kök neden önleme (Kadran 2) işlerine haftalık sabit zaman (`%20–30`) ayırmazsanız, tüm haftanız Kadran 1'de kriz söndürmekle geçer.
2. **Kadran 3'teki Alarmları Susturun:** Aksiyon gerektirmeyen her bildirim/alarm bir süre sonra gerçek krizlerin gözden kaçmasına (alarm fatigue) yol açar.
3. **"Acil" Kelimesini Sorgulayın:** Başkasının aciliyeti, sizin önceliğiniz olmak zorunda değildir. Gerçek son tarih ve etki kanıtı isteyin.

---

## Haftalık Önceliklendirme Şablonu

```markdown
### Haftalık Eisenhower Planı — [Tarih Aralığı]

#### 1. Hemen Yap (Kritik & Acil — Max 3 İş)
- [ ] ...

#### 2. Planla (Önemli & Stratejik — Takvime Bloklanmış)
- [ ] ... (Örn: Salı 10:00–12:00 Kök neden otomasyonu)

#### 3. Devret / Otomatize Et
- [ ] ... -> [Sorumlu / Otomasyon Fikri]

#### 4. Bu Hafta Hayır Denilenler (Elimine Edilenler)
- [ ] ... (Neden ertelendi/reddedildi)
```
