# Vaka 01: Yüksek Trafikte Dağıtık Sistem Gecikme Krizi ve Bağlantı Havuzu Tükenmesi

- **Alan:** Dağıtık Backend Sistemleri / Yüksek Erişilebilirlik
- **Kullanılan Araçlar:** [5 Neden Analizi](../01-kok-neden-analizi/5-neden-analizi.md), [Kısıtlar Teorisi](../02-zihinsel-modeller/pareto-ve-kisitlar-teorisi.md), [Ağırlıklı Karar Matrisi](../03-karar-matrisleri/agirlikli-karar-matrisi.md)

---

## 1. Tanımlama ve Çerçeveleme

**İlk Semptom:** Kampanya saatlerinde sipariş API'si (`order-service`) üzerindeki P99 yanıt süresi `180 ms`'den `14.5 sn`'ye fırladı ve isteklerin `%24`'ü `504 Gateway Timeout` döndürmeye başladı. İlk refleks olarak uygulama pod sayısı 8'den 24'e çıkarıldı; ancak **pod sayısı arttıkça sistem daha da hızlı çöktü.**

**Gerçek Problem Tanımı:** Trafik normalin 2.5 katına çıktığında `order-service`, alt katmandaki PostgreSQL veritabanıyla olan bağlantı havuzunu tüketiyor ve eklenen her yeni uygulama örneği veritabanı üzerindeki kilit/bağlantı rekabetini katlıyor.

---

## 2. Ayrıştırma ve Kök Neden (First Principles + 5 Neden + ToC)

### Kısıtlar Teorisi Bakışı
Ekip uygulama CPU'suna bakıp pod artırmıştı; oysa sistemin kısıtı uygulama CPU'su (`%32`) değil, **PostgreSQL aktif bağlantı ve satır kilidi kapasitesiydi**. Pod sayısını 3 katına çıkarmak darboğazı çözmedi, aksine darboğazın önündeki kuyruğu ve bağlantı yükünü 3 katına çıkardı.

### 5 Neden Zinciri
1. **Neden** `order-service` `504` verdi?
   → İstek iş parçacıkları veritabanı havuzundan (`pool_size=20`) bağlantı alabilmek için `10 sn` bekleyip zaman aşımına uğradı.
2. **Neden** bağlantı havuzu tükendi?
   → Bağlantıların önemli bir kısmı aktif sorgu çalıştırmak yerine `idle in transaction` durumunda bekliyordu.
3. **Neden** bağlantılar transaction açıkken bekliyordu?
   → Sipariş oluşturma transaction'ı **içinde** harici bir kargo fiyat API'sine senkron HTTP çağrısı yapılıyordu; kargo API'si yavaşladığında (`4 sn`), veritabanı bağlantısı kilitli kalıyordu.
4. **Neden** harici çağrı yavaşladığında sistem kademeli çöktü?
   → İstemci tarafında `retry` politikası **exponential backoff + jitter olmadan** anında 3 kez tekrar deniyordu (Retry Storm) ve tüm bağlantıları kilitliyordu.
5. **Neden (Kök Neden)** bu anti-desen canlıya geçti?
   → Veritabanı transaction sınırları içinde harici ağ çağrısı yapılmasını yasaklayan mimari kural, statik analiz veya entegrasyon gecikme testi (chaos latency) CI kapısında yoktu.

---

## 3. Hipotez ve Seçenek Üretimi

En az 3 farklı çözüm seçeneği tasarlandı ve puanlandı:

| Kriter | Ağırlık | Seçenek A: Sadece DB Sunucusunu Büyütmek | Seçenek B: Transaction Dışına Çıkarma + Devre Kesici | Seçenek C: Tam Event-Driven Kafka Mimarisine Geçiş |
| :--- | :---: | :---: | :---: | :---: |
| **Kök Nedeni Çözme Gücü** | `%35` | 1 | **5** | 5 |
| **Uygulama Hızı (Süre)** | `%25` | **5** | 4 | 1 |
| **Operasyonel Risk / Sadelik** | `%25` | 4 | **5** | 2 |
| **Maliyet Verimliliği** | `%15` | 2 | **5** | 3 |
| **Ağırlıklı Skor (Max 5.0)** | `%100` | **2.90** | **4.75** | **2.95** |

**Seçilen Hipotez:** **Seçenek B** (İlk İlkeler + Ockham'ın Usturası ile en sade ve kök nedeni doğrudan çözen yol).

---

## 4. Hızlı Prototipleme ve Doğrulama

1. Kargo fiyat sorgusu veritabanı transaction bloğunun **dışına** alındı ve sonucu kısa süreli (`60 sn`) önbelleğe yazıldı.
2. Harici istemciye `1.5 sn` read timeout, jitter'lı max 1 retry ve devre kesici (circuit breaker) eklendi.
3. Kargo servisinin `5 sn` yapay gecikmeyle yanıt verdiği yük testinde:
   - Eski mimari `18 sn` içinde `%100` havuz doluluğuna ulaşıp çöktü.
   - Yeni mimaride P99 gecikmesi fallback fiyat tablosuyla `210 ms` altında kaldı, DB bağlantı kullanımı `%28`'i geçmedi.

---

## 5. Standartlaştırma ve Kalıcı Önlemler

- [x] **Bağlantı Havuzlayıcı (PgBouncer):** Transaction pooling modunda devreye alındı.
- [x] **Mimari Kural (Linter / PR Kontrol Listesi):** `@Transactional` blokları içinde harici HTTP/gRPC çağrısı yasaklandı.
- [x] **Alarm:** `idle_in_transaction > 2s` ve `pool_wait_count > 10` için erken uyarı eklendi.
- [x] **Periyodik Tatbikat:** Ayda bir hazırlık (staging) ortamında `toxiproxy` ile bağımlılık gecikme testi otomatikleştirildi.
