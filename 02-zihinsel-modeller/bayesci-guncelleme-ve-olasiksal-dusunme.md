# Bayesci Güncelleme, Olasılıksal Düşünme ve Beklenen Değer (EV)

Kesinlik arayışı, belirsizlik altında kötü kararlara yol açar. İki temel olasılıksal araç karar kalitesini dramatik biçimde artırır: yeni kanıt geldikçe inancımızı matematiksel olarak güncelleyen **Bayes Teoremi** ve belirsiz getirileri karşılaştıran **Beklenen Değer (Expected Value — EV)**.

---

## 1. Bayes Teoremi ve Taban Oranı Yanılgısı (Base Rate Fallacy)

$$P(H \mid E) = \frac{P(E \mid H) \cdot P(H)}{P(E \mid H) \cdot P(H) + P(E \mid \neg H) \cdot P(\neg H)}$$

- **$P(H)$ (Öncelik / Base Rate):** Kanıt görmeden önce hipotezin gerçekleşme olasılığı.
- **$P(E \mid H)$ (Duyarlılık / Sensitivity):** Hipotez doğruysa alarmın/kanıtın görünme olasılığı.
- **$P(E \mid \neg H)$ (Yanlış Pozitif / False Positive):** Hipotez yanlışken alarmın sahte çalma olasılığı.

### Kritik Mühendislik Örneği: Sahte Güvenlik Alarmı Tuzağı
Bir sistemde gerçek saldırı oranı (öncelik) `%1` (`0.01`), alarmın gerçek saldırıyı yakalama oranı `%95` (`0.95`) ve normal günde yanlış alarm oranı `%5` (`0.05`) olsun. Alarm çaldığında gerçekten saldırı altında olma ihtimaliniz kaçtır?

- Sezgisel yanlış cevap: *"%95!"*
- Gerçek Bayesci hesap:
  $$P(\text{Saldırı} \mid \text{Alarm}) = \frac{0.95 \times 0.01}{0.95 \times 0.01 + 0.05 \times 0.99} = \frac{0.0095}{0.0590} \approx \mathbf{\%16.10}$$

> **Ders:** Taban oranı düşük (`%1`) olaylarda yanlış pozitif oranı (`%5`) bile alarmların `%84`'ünün sahte çıkmasına ve [Uyarı Yorgunluğuna](../04-vaka-analizleri/vaka-04-guvenlik-ve-erisim-krizi.md) yol açar!

CLI ile anında hesaplamak için:
```bash
python ../araclar/spc_cli.py bayes --oncelik 0.01 --duyarlilik 0.95 --yanlis-pozitif 0.05
```

---

## 2. Beklenen Değer (EV) ve Asimetrik Kararlar

Bir kararın olası sonuçları $V_i$ ve gerçekleşme olasılıkları $p_i$ ($\sum p_i = 1$) ise:
$$\text{EV} = \sum_{i=1}^{n} p_i \cdot V_i$$

| Seçenek | İyi Senaryo | Kötü Senaryo | EV | Asimetri Yorumu |
| :--- | :--- | :--- | :---: | :--- |
| **Seçenek A (Muhafazakâr)** | `%80` ihtimalle `+20` birim | `%20` ihtimalle `-10` birim | **`+14`** | Düşük risk, istikrarlı getiri |
| **Seçenek B (Asimetrik Deney)** | `%30` ihtimalle `+100` birim | `%70` ihtimalle `-10` birim | **`+23`** | Başarısız olsa bile kayıp sınırlı (`-10`), başarısı büyük |
| **Seçenek C (Felaket Riskli)** | `%95` ihtimalle `+15` birim | `%5` ihtimalle `-500` birim | **`-10.75`** | Çoğu zaman kazandırır ama tek kuyruk riski sistemi batırır! |

> **Kural:** EV yüksek olsa bile **iflas / geri dönüşsüz yıkım (ruin)** içeren seçenekler elenmelidir.

CLI ile Beklenen Değer karşılaştırması için:
```bash
python ../araclar/spc_cli.py ev ../araclar/ornekler/ev_ornegi.json
```
