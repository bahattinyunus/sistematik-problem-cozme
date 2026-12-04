# Risk Analizi ve Hata Türü ve Etkileri Analizi (FMEA)

Risk yönetimi, sorun çıktıktan sonra kahramanlık yapmak değil; sistem canlıya çıkmadan veya değişiklik uygulanmadan önce **en tehlikeli hata modlarını nicel olarak sıralayıp önlem almaktır**.

---

## 1. Hızlı 5×5 Olasılık × Etki Matrisi

| Olasılık \ Etki | 1 (Çok Düşük) | 2 (Düşük) | 3 (Orta) | 4 (Yüksek) | 5 (Felaket) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **5 (Çok Yüksek)** | 5 | 10 | 15 | **20** | **25** |
| **4 (Yüksek)** | 4 | 8 | 12 | **16** | **20** |
| **3 (Orta)** | 3 | 6 | 9 | 12 | **15** |
| **2 (Düşük)** | 2 | 4 | 6 | 8 | 10 |
| **1 (Nadir)** | 1 | 2 | 3 | 4 | 5 |

- **15–25 (Kritik):** Çözülmeden canlıya çıkılamaz; acil tasarım değişikliği gerekir.
- **8–12 (Yüksek):** Somut azaltma planı ve izleme alarmı zorunludur.
- **1–6 (Düşük/Orta):** Kabul edilebilir veya rutin takibe alınır.

---

## 2. FMEA — Hata Türü ve Etkileri Analizi (RPN)

FMEA, klasik olasılık-etki analizine **Tespit Edilebilirlik (Detectability)** boyutunu ekler. Çünkü kolay fark edilen bir hata ile sessizce veriyi bozan hata aynı tehlikede değildir.

$$\text{RPN (Risk Öncelik Sayısı)} = \text{Şiddet (S)} \times \text{Olasılık (O)} \times \text{Tespit Zorluğu (T)}$$

Her boyut **1 ile 10** arasında puanlanır (`RPN` aralığı: `1 – 1000`):
- **Şiddet (S):** `1` = Etkisiz, `10` = Güvenlik ihlali / veri kaybı / tam kesinti
- **Olasılık (O):** `1` = Neredeyse imkânsız, `10` = Çok sık tekrarlanır
- **Tespit Zorluğu (T):** `1` = Otomatik test/alarm anında yakalar, `10` = Müşteri şikayet edene kadar fark edilmez

### RPN Aksiyon Eşikleri

| RPN Aralığı | Risk Seviyesi | Zorunlu Aksiyon |
| :---: | :--- | :--- |
| `200 – 1000` | **Kritik** | Dağıtım/üretim durdurulur; tasarım değişikliği ile S, O veya T düşürülür. |
| `100 – 199` | **Yüksek** | Mevcut sprint/döngü içinde önleyici kontrol ve alarm eklenir. |
| `40 – 99` | **Orta** | İzleme altına alınır, sonraki iyileştirme döngüsüne planlanır. |
| `1 – 39` | **Düşük** | Mevcut kontroller yeterlidir; periyodik gözden geçirilir. |

> **Önemli Not:** RPN düşük olsa bile **Şiddet (`S >= 9`)** yüksekse (örneğin veri silinmesi veya fiziksel güvenlik), o madde mutlaka ayrıca ele alınmalıdır.

CLI ile FMEA hesaplamak için:
```bash
python ../araclar/spc_cli.py fmea ../araclar/ornekler/fmea_ornegi.json
```

---

## FMEA Çalışma Şablonu

```markdown
| Bileşen / Adım | Hata Türü | Etkisi | Şiddet (S) | Olasılık (O) | Tespit Zorluğu (T) | RPN (S×O×T) | Önleyici / Tespit Edici Aksiyon | Yeni RPN |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- | :---: |
| ... | ... | ... | ... | ... | ... | ... | ... | ... |
```
