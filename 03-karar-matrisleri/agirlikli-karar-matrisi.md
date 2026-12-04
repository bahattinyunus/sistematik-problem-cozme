# Ağırlıklı Karar Matrisi (Çok Kriterli Karar Analizi — MCDA)

**Tip 1 (geri dönüşü zor)** mimari, teknoloji veya tedarikçi kararlarında yalnızca sezgiye veya en gürültülü fikre güvenmek tehlikelidir. Ağırlıklı Karar Matrisi, tüm seçenekleri ortak ve önceden belirlenmiş kriterlere göre puanlar.

---

## Uygulama Adımları

1. **Kriterleri ve Ağırlıkları Seçeneklerden Önce Belirleyin:** Seçenekleri gördükten sonra ağırlık yazarsanız, gizlice favori seçeneğinize göre kriter uydurma (post-hoc rationalization) tuzağına düşersiniz.
2. **Ağırlıkları Normalize Edin:** Kriter ağırlıkları toplamı `1.0` (`%100`) olacak şekilde ölçeklenir.
3. **1–5 veya 1–10 Skalasında Puanlayın:** Her puanın ne anlama geldiğini önceden tanımlayın (örn. `1 = Kabul edilemez`, `3 = Yeterli`, `5 = Mükemmel`).
4. **Ağırlıklı Toplamı Hesaplayın:**
   $$\text{Toplam Skor}_j = \sum_{i=1}^{n} w_i \cdot s_{ij}$$
5. **Hassasiyet Testi (Sensitivity Check) Yapın:** 1. ve 2. seçenek arasındaki fark `%5`'ten küçükse, en tartışmalı kriterin ağırlığını `±%20` oynatarak sıralamanın değişip değişmediğini kontrol edin.

---

## Örnek: Mesaj Kuyruğu / Olay Akışı Altyapısı Seçimi

| Kriter | Ağırlık | Kafka / Redpanda | RabbitMQ | PostgreSQL Tabanlı Kuyruk |
| :--- | :---: | :---: | :---: | :---: |
| **Operasyonel Sadelik (Mevcut Ekip)** | `%30` | 2 (`0.60`) | 4 (`1.20`) | **5 (`1.50`)** |
| **Yüksek Hacim / Tekrar Oynatma (Replay)** | `%25` | **5 (`1.25`)** | 3 (`0.75`) | 2 (`0.50`) |
| **Düşük Gecikme ve Yönlendirme Esnekliği** | `%20` | 4 (`0.80`) | **5 (`1.00`)** | 3 (`0.60`) |
| **Maliyet (Altyapı + Bakım)** | `%15` | 2 (`0.30`) | 4 (`0.60`) | **5 (`0.75`)** |
| **Gözlemlenebilirlik ve Ekosistem** | `%10` | **5 (`0.50`)** | 4 (`0.40`) | 3 (`0.30`) |
| **Ağırlıklı Toplam (Max 5.00)** | `%100` | **3.45** | **3.95** | **3.65** |

> **Yorum:** Kısa ve orta vadede mevcut ekip kapasitesi için **RabbitMQ (`3.95`)** öne çıkıyor; ancak `3.65` ile ikinci sıradaki PostgreSQL kuyruğu arasında `0.30` (`%7.6`) fark var. Eğer günlük olay hacmi 100M+ üzerine çıkacaksa "Yüksek Hacim" ağırlığı artar ve sonuç değişebilir.

Bu hesabı otomatik çalıştırmak ve hassasiyet uyarısı görmek için:
```bash
python ../araclar/spc_cli.py karar ../araclar/ornekler/karar_ornegi.json
```

---

## Boş Karar Matrisi Şablonu

```markdown
### Karar Matrisi — [Karar Başlığı]

- **Karar Sahibi:** ...
- **Tarih:** YYYY-AA-GG
- **Karar Türü:** Tip 1 (Zor Geri Dönüş) / Tip 2 (Kolay Geri Dönüş)

| Kriter | Ağırlık (%) | Seçenek A | Seçenek B | Seçenek C |
| :--- | :---: | :---: | :---: | :---: |
| Kriter 1 | ...% | ... | ... | ... |
| Kriter 2 | ...% | ... | ... | ... |
| Kriter 3 | ...% | ... | ... | ... |
| **Toplam** | **100%** | **...** | **...** | **...** |

- **Seçilen Opsiyon ve Gerekçe:** ...
- **Hassasiyet Kontrolü:** Hangi varsayım değişirse 2. seçenek öne geçer? ...
```
