# Vaka 03: Büyüyen Mühendislik Ekibinde Teslimat Darboğazı

- **Alan:** Organizasyon Yönetimi / Mühendislik Süreçleri
- **Kullanılan Araçlar:** [Kısıtlar Teorisi (ToC)](../02-zihinsel-modeller/pareto-ve-kisitlar-teorisi.md), [İkinci Dereceden Düşünme](../02-zihinsel-modeller/ikinci-dereceden-dusunme-ve-fermi.md), [RICE Skorlaması](../03-karar-matrisleri/etki-efor-matrisi.md)

---

## 1. Tanımlama ve Çerçeveleme

**İlk Semptom:** Bir yazılım ekibi 6 ayda 8 kişiden 16 kişiye çıkarıldı; ancak yeni özelliklerin canlıya çıkma süresi (`Lead Time`) hızlanmak yerine **4 günden 13 güne** çıktı ve hata geri dönüşleri arttı.

**Gerçek Problem Tanımı:** Kod yazma kapasitesi iki katına çıkmasına rağmen, değişikliklerin entegre edilip onaylandığı ortak akış aşamaları aynı oranda ölçeklenmediği için sistemde devasa bir bekleyen iş (**Envanter / WIP**) birikti.

---

## 2. Ayrıştırma (Kısıtlar Teorisi + İkinci Dereceden Düşünme)

### Değer Akışı (Value Stream) Ölçümü
Son 60 işin verisi çıkarıldığında zaman dağılımı şu şekildeydi:

| Aşama | Aktif Çalışma Süresi | Bekleme Süresi | Durum |
| :--- | :---: | :---: | :--- |
| Geliştirme (Coding) | 1.8 gün | 0.4 gün | Kısıt değil |
| **Kod İnceleme (PR Review)** | 0.3 gün | **5.6 gün** | **KISIT 1 (Darboğaz)** |
| **Ortak QA / Staging Ortamı** | 0.5 gün | **4.2 gün** | **KISIT 2** |
| Canlı Dağıtım | 0.1 gün | 0.1 gün | Kısıt değil |

### İkinci Dereceden Düşünme Tespiti
- Geliştirici sayısı arttığında herkes paralel yeni iş başlattı (`28` açık PR).
- PR beklerken geliştiriciler boş durmamak için **ikinci/üçüncü göreve** geçti → Bağlam değiştirme (context switching) arttı.
- Bekleyen PR'lar birleştikçe dev **merge çakışmaları** oluştu; çakışmalar review süresini daha da uzattı (kendi kendini besleyen kısır döngü).

---

## 3. Hipotez ve Seçenek Üretimi (RICE Önceliklendirmesi)

| Girişim | Erişim | Etki | Güven | Efor (Hafta) | RICE | Karar |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **PR boyut limiti (< 300 satır) + Ekip başı WIP limiti** | 16 | 3.0 | 0.90 | 0.5 | **86.4** | **1. Sırada (Hemen)** |
| **Otomatik stil/lint + PR başına geçici önizleme (ephemeral) ortamı** | 16 | 2.0 | 0.85 | 1.5 | **18.1** | **2. Sırada** |
| **İki yeni QA mühendisi işe almak** | 16 | 2.0 | 0.60 | 12.0 | **1.6** | **Ertelendi** |

---

## 4. Hızlı Prototipleme ve Doğrulama (3 Haftalık Deney)

Kısıtlar Teorisi'nin 5 adımı uygulandı:
1. **Tanımla:** Kısıt `PR Review` ve `Tek Staging Ortamı`.
2. **Sömür:** Kıdemli mühendislerin stil, format ve basit null kontrollerine harcadığı review zamanı otomatik CI kontrollerine devredildi; her sabah ilk 30 dakika "yeni kod yazmadan önce bekleyen PR'ları eritme" kuralı kondu.
3. **Tabi Kıl:** Geliştirici başına aktif iş/PR limiti (`WIP = 2`) getirildi; yeni işe başlamadan önce açık PR kapatma şartı kondu.
4. **Yükselt:** Tek ortak staging ortamı yerine PR başına otomatik izole test ortamı (preview environment) kuruldu.

**3 Hafta Sonundaki Ölçüm:**
- Ortalama Lead Time: `13.0 gün` → **`3.4 gün`** (`%74` iyileşme)
- Açık PR kuyruğu: `28` → **`6`**
- Üretim geri alma oranı: `%11` → **`%3`**

---

## 5. Standartlaştırma ve Kalıcı Önlemler

- [x] **CI Kapısı:** `> 400` satırlık PR'lar otomatik olarak "bölme önerisi" uyarısı alıyor.
- [x] **SLA Kuralı:** Açılan her PR'a en geç 4 iş saati içinde ilk inceleme veriliyor.
- [x] **Aylık Akış Metriği:** Ekip yalnızca yazılan satır/story point'i değil, **Lead Time ve WIP** metriklerini takip ediyor.
