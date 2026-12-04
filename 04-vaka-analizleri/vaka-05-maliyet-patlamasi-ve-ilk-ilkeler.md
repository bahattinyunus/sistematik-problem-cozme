# Vaka 05: Bulut ve Yapay Zekâ Altyapısında 4 Kat Maliyet Patlaması

- **Alan:** Stratejik Mimari / Maliyet Optimizasyonu (FinOps)
- **Kullanılan Araçlar:** [İlk İlkeler](../02-zihinsel-modeller/ilk-ilkeler-first-principles.md), [Pareto İlkesi](../02-zihinsel-modeller/pareto-ve-kisitlar-teorisi.md), [Fermi Tahmini](../02-zihinsel-modeller/ikinci-dereceden-dusunme-ve-fermi.md), [RICE Skorlaması](../03-karar-matrisleri/etki-efor-matrisi.md)

---

## 1. Tanımlama ve Çerçeveleme

**İlk Semptom:** Bir belge ve görsel sınıflandırma platformunda aktif müşteri sayısı `%40` artarken aylık bulut GPU ve veri tabanı faturası **4 katına** (`$4.200` → `$17.100`) fırladı. İlk analoji refleksi *"Daha ucuz spot GPU kiralayalım veya sağlayıcıyla indirim pazarlığı yapalım"* şeklindeydi.

**Gerçek Problem Tanımı:** İstek başına birim çıkarım (inference) maliyeti ölçekle düşmek yerine artıyor; çünkü her gelen istek, gerçek iş yükü ayrımı olmadan en pahalı GPU hattına yönlendiriliyor.

---

## 2. Ayrıştırma (İlk İlkeler + Pareto + Fermi)

### İlk İlkeler Sökümü
Mevcut varsayım: *"Her kullanıcı yüklemesi derin öğrenme GPU modeliyle işlenmek zorundadır."*
Gerçek verilere inildiğinde 3 temel gerçek ortaya çıktı:
1. Gelen dosyaların **`%38`'i tekrar eden** aynı şablon fatura/belgelerdi (içerik karması eşleşiyordu).
2. İsteklerin **`%41`'i** yalnızca boş sayfa, düşük çözünürlük veya metin içeren PDF'lerdi (CPU üzerinde `4 ms` kural/OCR ön filtresiyle çözülebiliyordu).
3. Gerçekten GPU gerektiren kalan **`%21`'lik** dilim ise sürekli açık tutulan 6 adet `A10G` makinesi yerine nicemlenmiş (INT8/FP16) daha küçük model ve kuyruklu otomatik ölçeklemeyle işlenebiliyordu.

### Pareto (80/20) ve Fermi Kontrolü
- **Pareto:** Maliyetin **`%84`'ü** tek bir senkron GPU çıkarım uç noktasından geliyordu.
- **Fermi Tahmini:**
  - Günlük yük: `50.000–150.000` istek ($\sqrt{5\times10^4 \cdot 1.5\times10^5} \approx 86.600$).
  - CPU ön-filtre + SHA-256 önbellek sonrası gerçek GPU çağrısı: $86.600 \times 0.21 \approx 18.200\text{ istek/gün}$.
  - Bu hacim tek bir otomatik ölçeklenen GPU havuzuyla rahatça karşılanabiliyordu.

---

## 3. Hipotez ve Seçenek Üretimi (RICE)

| Girişim | Erişim | Etki | Güven | Efor (Hafta) | RICE | Karar |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **SHA-256 İçerik Önbelleği + CPU Ön-Filtresi** | 1000 | 3.0 | 0.90 | 1.0 | **2700.0** | **1. Sırada (Hemen)** |
| **Kuyruk Tabanlı GPU Ölçekleme + INT8 Model** | 1000 | 2.0 | 0.80 | 2.0 | **800.0** | **2. Sırada** |
| **Başka Bulut Sağlayıcıya Tam Göç** | 1000 | 1.0 | 0.50 | 8.0 | **62.5** | **Ertelendi** |

---

## 4. Hızlı Prototipleme ve Doğrulama

1. Önce salt-okunur gölge trafik (shadow traffic) üzerinde SHA-256 önbellek ve CPU metin/boş-sayfa ayrıştırıcısı 72 saat test edildi; doğruluk kaybı `%0.2` altında kaldı.
2. Ardından canlı trafiğin `%20`'si kademeli olarak yeni yönlendiriciye aktarıldı; 1 hafta sonunda tüm trafiğe açıldı.
3. **Ölçülen Sonuç (30 Gün):**
   - Aylık fatura: `$17.100` → **`$3.750`** (**`%78` düşüş**)
   - Ortalama P95 yanıt süresi: `1.9 sn` → **`340 ms`**

---

## 5. Standartlaştırma ve Kalıcı Önlemler

- [x] **Birim Ekonomi Metriği:** Haftalık panoya "1.000 istek başına altyapı maliyeti" metriği ve bütçe anomali alarmı eklendi.
- [x] **Mimari Kapı:** Yeni her AI/veri uç noktası yayına çıkmadan önce Fermi kapasite hesabı ve önbellek stratejisi zorunlu kılındı.
- [x] **Pre-Mortem:** Trafik 5 kat arttığında maliyetin doğrusal mı yoksa sabit mi kaldığı çeyreklik yük testlerinde doğrulanıyor.
