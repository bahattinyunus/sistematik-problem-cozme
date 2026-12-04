# Vaka 04: Uyarı Yorgunluğu (Alert Fatigue) ve Güvenlik Olayının Gözden Kaçması

- **Alan:** Güvenlik Operasyonları / Gözlemlenebilirlik ve Güvenilirlik
- **Kullanılan Araçlar:** [Hata Ağacı Analizi (FTA)](../01-kok-neden-analizi/hata-agaci-analizi-fta.md), [FMEA Risk Analizi](../03-karar-matrisleri/risk-analizi-ve-fmea.md), [Pareto İlkesi](../02-zihinsel-modeller/pareto-ve-kisitlar-teorisi.md), [Inversion](../02-zihinsel-modeller/tersine-muhendislik-inversion.md)

---

## 1. Tanımlama ve Çerçeveleme

**İlk Semptom:** Bir kimlik doğrulama servisine yönelik olağandışı token deneme saldırısı (credential stuffing) başlamasından **4 saat 20 dakika** sonra fark edildi. Oysa sistemde anomali alarmı teknik olarak tetiklenmişti.

**Gerçek Problem Tanımı:** On-call mühendislerine günde ortalama `190` düşük öncelikli veya sahte-pozitif (false positive) uyarı düştüğü için ekip gelen uyarıları otomatik olarak susturma alışkanlığı geliştirmiş ve kritik güvenlik uyarısı gürültü içinde kaybolmuştu.

---

## 2. Ayrıştırma ve Kök Neden (Pareto + FTA + Inversion)

### Pareto Analizi (Uyarı Gürültüsü)
Son 30 günün `5.700` alarmı incelendiğinde:
- Tüm alarmların **`%82`'sinin yalnızca 3 kuraldan** (geçici CPU sıçraması, test ortamı yeniden başlatmaları ve tekil 5xx spike'ları) üretildiği görüldü.
- Gerçek aksiyon gerektiren alarm oranı ise yalnızca **`%4`** idi.

### Hata Ağacı Analizi (FTA)
- **Tepe Olay:** Kritik Güvenlik Olayının 15 Dakika İçinde Müdahalesiz Kalması (`VEYA`)
  1. Uyarı hiç üretilmedi (`P = 0.01`)
  2. **(Gerçekleşen Dal)** Uyarı üretildi **`VE`** On-call kanalında gürültüye karıştı **`VE`** Otomatik koruma (rate-limit / WAF engeli) pasif moddaydı

### Inversion Sorusu
*"Bir güvenlik veya kesinti alarmını ekibin kesin olarak görmezden gelmesini nasıl sağlarız?"*
- Cevap: Aynı Slack/Pager kanalına hem bilgilendirme hem de acil durum uyarısı gönder, aksiyon gerektirmeyen alarmları haftalarca temizleme!

---

## 3. Hipotez ve Seçenek Üretimi

| Girişim | Şiddet / Etki | Efor | Karar |
| :--- | :---: | :---: | :--- |
| **Gürültülü `%82`'lik 3 alarmı kaldırmak veya yüksek eşiğe almak + Kritik güvenlikte otomatik rate-limit** | Çok Yüksek | Düşük | **Seçildi (Hemen)** |
| Yeni bir 7/24 SOC ekibi kurmak | Yüksek | Çok Yüksek | Ertelendi |
| Tüm alarmları kapatıp günde 1 e-posta özeti atmak | Tehlikeli | Düşük | Reddedildi |

---

## 4. Hızlı Prototipleme ve Doğrulama

1. Alarmlar iki ayrı kanala bölündü: **Sayfalanabilir Acil Durum (Actionable Only)** ve **Günlük Özet (Informational)**.
2. Pareto analizinde tespit edilen ilk 3 gürültü kuralı yeniden kalibre edildi (örneğin 30 saniyelik CPU artışı yerine `5 dakika sürekli >%90` + hata oranı korelasyonu).
3. Kimlik doğrulama uç noktasına IP + hesap bazlı uyarlanabilir hız sınırı (adaptive rate-limit) aktif edildi.
4. **2 Hafta Sonraki Ölçüm:**
   - Günlük acil uyarı sayısı: `190` → **`7`** (`%96` azalma)
   - Simüle edilen yetkisiz erişim testinde ortalama tespit/tepki süresi (MTTD): `260 dk` → **`4 dk`**

---

## 5. Standartlaştırma ve Kalıcı Önlemler

- [x] **Alarm Hijyeni Politikası:** Bir alarm 3 kez art arda aksiyon alınmadan kapatılırsa, kural ya düzeltilir ya da silinir.
- [x] **FMEA Kontrolü:** `Tespit Zorluğu (T) >= 7` olan her güvenlik senaryosunda pasif uyarı yerine otomatik devre kesici/hız sınırı zorunlu kılındı.
- [x] **Haftalık Pareto İncelemesi:** Her Pazartesi en çok çalan ilk 5 alarm gözden geçiriliyor.
