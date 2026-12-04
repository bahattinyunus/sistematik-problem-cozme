# Sistem Düşüncesi, Geri Bildirim Döngüleri ve Kaldıraç Noktaları

Doğrusal düşünce *"A → B'ye sebep olur"* der. **Sistem Düşüncesi** ise *"A → B'yi, B → C'yi etkiler; C ise gecikmeli olarak tekrar A'yı büyütür veya bastırır"* gerçeğini görür. Bir sistemin davranışını belirleyen şey tekil parçalar değil, parçalar arasındaki **geri bildirim döngüleri (feedback loops)** ve **gecikmelerdir (delays)**.

---

## 1. İki Temel Döngü Türü ve Gecikme Etkisi

- **Güçlendirici Döngü (Reinforcing — `R`):** Değişimi aynı yönde katlar (kartopu etkisi). Örneğin: *Teknik borç artar → geliştirme yavaşlar → zaman baskısı artar → daha çok geçici yama yapılır → teknik borç daha da artar.*
- **Dengeleyici Döngü (Balancing — `B`):** Sistemi bir hedefe doğru dengeler (termostat etkisi). Örneğin: *Kuyruk uzar → otomatik ölçekleyici yeni pod açar → kuyruk kısalır.*
- **Gecikme (Delay) Tehlikesi:** Dengeleyici döngüde ölçüm veya etki gecikmesi varsa sistem hedefi aşar (overshoot) ve salınıma (oscillation) girer — tıpkı duş musluğunu sıcak su geç geldiği için sonuna kadar açıp haşlanmak gibi.

---

## 2. Örnek Sistem Arketipi: Semptomlara Kayma (Shifting the Burden)

```mermaid
flowchart LR
    P["Temel Problem:<br/>Kırılgan Dağıtık Mimari"] -->|"Semptom üretir"| S["Görünen Semptom:<br/>Haftalık Üretim Kesintisi"]
    S -->|"B1: Hızlı yama baskısı"| Y["Semptomatik Çözüm:<br/>Gece Restart & Hotfix"]
    Y -->|"Geçici rahatlama"| S
    Y -->|"R1: Yan etki — Mimari yatırım ertelenir"| K["Temel Çözüm İhmali:<br/>Kapsamlı Test & Yeniden Tasarım"]
    K -->|"B2: Gecikmeli kalıcı iyileşme"| P
```

---

## 3. Dört Temel Sistem Arketipi ve Müdahale Stratejisi

| Arketip | Belirtisi | Kriz / Mühendislik Örneği | Çıkış Stratejisi |
| :--- | :--- | :--- | :--- |
| **Semptomlara Kayma** | Kısa vadeli yama bağımlılık yaratır, kök çözüm hep ertelenir | "Restart atalım geçsin" diyerek bellek sızıntısını aylarca çözmemek | Kısa vadeli yamayı geçici sınırla; temel çözüme bütçe ve tarih kilitle |
| **Başarı Başarıyı Çeker** | İlk avantajlı olan kaynakları tekeline alır | Tüm kıdemli mühendislerin tek bir popüler ürüne toplanıp kritik altyapının bakımsız kalması | Kaynak tahsisini sıfır toplamlı yarıştan çıkar; altyapı için sabit kota ayır |
| **Ortakların Trajedisi** | Herkes kendi yerel çıkarını maksimize ederken ortak kaynak çöker | Her mikroservisin aynı merkezi veritabanına sınırsız cron/rapor sorgusu atması | Ortak kaynağa kota, hız sınırı (rate limit) ve kullanım görünürlüğü koy |
| **Büyümenin Sınırları** | Başlangıçtaki hızlı ivme bir görünmez tavana çarpıp durur | Yeni geliştirici işe alındıkça onboarding ve PR inceleme darboğazının hızı sıfırlaması | Büyümeyi itmeyi bırak; sınırlayan kısıtı ([ToC](../02-zihinsel-modeller/pareto-ve-kisitlar-teorisi.md)) bul ve kaldır |

---

## 4. Donella Meadows'un 12 Kaldıraç Noktası (Özeti)

En düşük etkiden en yüksek etkiye doğru sisteme müdahale noktaları:

| Seviye | Kaldıraç Noktası | Etki Gücü | Örnek |
| :---: | :--- | :---: | :--- |
| 12 | Sabitler, parametreler, sayılar | Düşük | Sunucu timeout'unu `5sn`'den `8sn`'ye çıkarmak |
| 10 | Stok ve akış yapısının tasarımı | Orta | Kuyruk ve geri basınç (backpressure) mekanizması eklemek |
| 9 | Gecikmelerin uzunluğu | Orta-Yüksek | Tespit süresini (MTTD) 2 saatten 2 dakikaya indirmek |
| 6 | Bilgi akışlarının yapısı | Yüksek | Hata maliyetini ve lead time'ı doğrudan karar verici ekibe görünür kılmak |
| 5 | Sistemin kuralları ve teşvikler | Çok Yüksek | "Kapalı ticket sayısı" yerine "sıfır tekrarlayan kesinti"yi ödüllendirmek |
| 2–1 | Sistemin amacı ve zihniyet paradigması | En Yüksek | "Özellik fabrikası" zihniyetinden "güvenilir değer akışı" paradigmasına geçmek |
