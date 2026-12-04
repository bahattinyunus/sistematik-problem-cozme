# Vaka 02: Otonom Mobil Robotta (AMR) Periyodik Konum Sapması ve Acil Duruş Krizi

- **Alan:** Otonom Sistemler / Robotik Navigasyon
- **Kullanılan Araçlar:** [İlk İlkeler](../02-zihinsel-modeller/ilk-ilkeler-first-principles.md), [Balık Kılçığı (Ishikawa)](../01-kok-neden-analizi/balik-kilcigi-ishikawa.md), [Hata Ağacı Analizi (FTA)](../01-kok-neden-analizi/hata-agaci-analizi-fta.md)

---

## 1. Tanımlama ve Çerçeveleme

**İlk Semptom:** Depo içi otonom taşıma robotları (AMR), yüksek hızla dönüş yaptıkları koridorlarda haftada 3–4 kez aniden **"Lokalizasyon Kaybı — Acil Durdurma"** hatasına düşüyordu. İlk varsayım *"LiDAR sensörü arızalı veya tozlanıyor"* yönündeydi; ancak sensörler temizlenip değiştirildiğinde de sorun devam etti.

**Gerçek Problem Tanımı:** Robot `> 0.8 rad/sn` açısal hızla dönerken sensör füzyon (EKF) konum belirsizliği eşiği aşıyor ve güvenlik katmanı robotu durduruyor.

---

## 2. Ayrıştırma (Balık Kılçığı + İlk İlkeler + FTA)

### Balık Kılçığı Taraması (6K)
- **Sensör / Donanım:** Tekerlek enkoderi kayması, LiDAR tarama hızı (`10 Hz`), IMU eksen hizası
- **Veri / Konfigürasyon:** Zaman damgası senkronizasyonu (`clock skew`), kovaryans matrisi katsayıları
- **Yazılım / Mimari:** EKF güncelleme döngüsü, dönüş sırasında hareket telafisi (deskewing) eksikliği
- **Çevre:** Parlak epoksi zemin (tekerlek mikro kayması)

### İlk İlkeler Analizi
Fiziksel gerçeğe inildi:
- LiDAR bir tam `360°` taramayı `100 ms`'de (`10 Hz`) tamamlar.
- Robot `1.0 rad/sn` hızla dönerken tek bir tarama içinde **`0.1 rad` (`~5.7°`)** döner!
- 10 metre uzaktaki bir duvar noktası tarama başında ve sonunda yaklaşık **`1 metre`** kaymış görünür.
- Eğer yazılım nokta bulutunu IMU/odometri ile zaman içinde geri sarmadan (**motion deskewing**) haritayla eşleştirirse, duvarlar "bükülmüş" görünür ve lokalizasyon sıçrar.

### Hata Ağacı Analizi (FTA) Özeti
- **Tepe Olay:** Lokalizasyon Kaybı → **`VEYA`**
  1. LiDAR veri kopması (`P` düşük)
  2. **(Doğrulanan Yol)** Yüksek dönüş hızı **`VE`** Motion Deskewing kapalı **`VE`** IMU/LiDAR zaman damgası `> 25 ms` kaymış

---

## 3. Hipotez ve Seçenek Üretimi

| Seçenek | Açıklama | Donanım Maliyeti | Süre | Risk |
| :--- | :--- | :---: | :---: | :--- |
| **Seçenek 1** | Tüm filodaki LiDAR'ları `40 Hz` pahalı modellerle değiştirmek | Çok Yüksek | 8 hafta | Tedarik bağımlılığı |
| **Seçenek 2** | Dönüşlerde hızı `%60` kısıtlamak | Sıfır | 1 gün | Depo taşıma verimi `%22` düşer |
| **Seçenek 3** | **PTP/Donanım zaman senkronizasyonu + IMU destekli nokta bulutu deskewing** | Düşük | 1.5 hafta | Yazılım entegrasyon testi gerekir |

**Seçilen Hipotez:** **Seçenek 3** (Donanım değiştirmek yerine fiziksel zaman/hareket modelini düzeltmek).

---

## 4. Hızlı Prototipleme ve Doğrulama

1. Önce kaydedilmiş gerçek saha `rosbag` verileri üzerinde offline simülasyon çalıştırıldı: IMU ve LiDAR arasındaki `38 ms` sabit gecikme ofseti ölçüldü ve kalibre edildi.
2. Ardından tek bir test robotunda dönüş hızı `1.2 rad/sn` olarak 500 tur test edildi.
3. **Ölçülen Sonuç:** Lokalizasyon kovaryans hatası `%82` azaldı; 500 dönüş turunda **0 acil duruş** yaşandı.

---

## 5. Standartlaştırma ve Kalıcı Önlemler

- [x] **Zaman Senkronizasyonu Kontrolü:** Robot açılış ön-kontrolüne (pre-flight check) sensör zaman kayması `< 5 ms` doğrulaması eklendi.
- [x] **Otomatik Kalibrasyon Pipeline'ı:** Her montaj sonrası 2 dakikalık sekiz çizme (figure-8) kalibrasyon prosedürü standartlaştırıldı.
- [x] **Regresyon Testi:** Yüksek dönüşlü `rosbag` kayıtları CI simülasyon test paketine eklendi.
