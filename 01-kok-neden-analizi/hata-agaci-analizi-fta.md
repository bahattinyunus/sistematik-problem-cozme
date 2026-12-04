# Hata Ağacı Analizi (Fault Tree Analysis — FTA)

**Hata Ağacı Analizi (FTA)**, tümdengelimci (yukarıdan aşağıya) bir analiz yöntemidir. İstenmeyen kritik bir **Tepe Olay (Top Event)** ile başlar ve bu olayı tetikleyebilecek tüm alt olay kombinasyonlarını **Boole mantık kapıları (`VE` / `VEYA`)** ile modeller.

Özellikle havacılık, otomotiv, otonom robotik ve yüksek erişilebilirlik gerektiren dağıtık sistemlerde **Tek Hata Noktası (SPOF)** tespiti ve nicel olasılık hesabı için kullanılır.

---

## Temel Mantık Kapıları ve Olasılık Matematiği

Bağımsız iki temel olay $A$ ve $B$ için olasılıklar $P(A)$ ve $P(B)$ olsun:

- **`VEYA` Kapısı (OR Gate):** Alt olaylardan **herhangi biri** gerçekleşirse üst olay gerçekleşir (seri bağımlılık / kırılganlık).
  $$P(A \cup B) = P(A) + P(B) - P(A) \cdot P(B)$$
- **`VE` Kapısı (AND Gate):** Alt olayların **tamamı aynı anda** gerçekleşirse üst olay gerçekleşir (yedeklilik / savunma katmanları).
  $$P(A \cap B) = P(A) \cdot P(B)$$

> **Mimari Ders:** Kritik güvenlik veya kesinti yollarını `VEYA` kapısından çıkarıp `VE` kapısına dönüştürmek (örneğin birincil sensör arızası **VE** yedek izleme arızası) tepe olay olasılığını katlanarak düşürür.

---

## Örnek: Otonom Mobil Robotta (AMR) Çarpışma Riski

```mermaid
flowchart TD
    TOP["Tepe Olay: Engel ile Çarpışma"] --> G1{{"VE Kapısı"}}
    G1 --> E1["Frenleme Başarısız"]
    G1 --> E2["Engel Tespit Edilemedi"]

    E1 --> G2{{"VEYA Kapısı"}}
    G2 --> B1["Hidrolik/Motor Fren Arızası (P=0.002)"]
    G2 --> B2["Acil Durdurma Rölesi Takılı (P=0.001)"]

    E2 --> G3{{"VE Kapısı"}}
    G3 --> S1["LiDAR Kör Nokta / Kirlenme (P=0.02)"]
    G3 --> S2["Derinlik Kamerası Yanlış Sınıflandırma (P=0.03)"]
```

### Örnek Sayısal Değerlendirme

- $P(\text{Engel Tespit Edilemedi}) = P(S_1) \times P(S_2) = 0.02 \times 0.03 = 0.0006$
- $P(\text{Frenleme Başarısız}) = 0.002 + 0.001 - (0.002 \times 0.001) \approx 0.002998$
- Yukarıdaki modelde tepe olayın gerçekleşmesi için iki kolun **VEYA** yerine **VE** ile bağlanıp bağlanmadığı kontrol edilmelidir: Eğer frenleme komutu hiç üretilmediyse (`Engel Tespit Edilemedi`) fren sağlam olsa bile çarpışma gerçekleşir! Bu durumda tepe kapı aslında **`VEYA` kapısı**dır:
  $$P(\text{Tepe Olay}) \approx 0.002998 + 0.0006 - (0.002998 \times 0.0006) \approx 0.003596$$

> FTA'nın en büyük gücü tam olarak budur: Diyagramı çizerken yanlış kurulan bir güvenlik varsayımını (`VE` sandığımız kapının gerçekte `VEYA` olması gibi) erken aşamada yakalar.

Bu ağacı otomatik hesaplamak ve SPOF adaylarını görmek için CLI kullanabilirsiniz:
```bash
python ../araclar/spc_cli.py fta ../araclar/ornekler/fta_ornegi.json
```

---

## Uygulama Adımları

1. **Tepe Olayı netleştirin:** Tek bir somut başarısızlık durumunu tanımlayın (örn. *"Veri kaybıyla sonuçlanan birincil veritabanı yazma hatası"*).
2. **İlk katmanı açın:** Bu olayın doğrudan nedenlerini listeleyin ve aralarındaki ilişkinin `VE` mi yoksa `VEYA` mı olduğunu belirleyin.
3. **Temel olaylara inin:** Daha fazla bölünemeyen donanım, yazılım veya süreç olaylarına kadar dallandırın.
4. **Minimal Kesme Kümelerini (Minimal Cut Sets) bulun:** Tepe olayı tek başına tetikleyebilen tekil olaylar (`VEYA` yolu üzerindeki tek yapraklar) acil SPOF riskidir.
5. **Savunma ekleyin:** Tekil kesme kümelerinin önüne bağımsız doğrulama/yedekleme (`VE` kapısı) ekleyin.

---

## Hızlı Şablon

```markdown
### Hata Ağacı Analizi — [Tepe Olay]

- **Tepe Olay:** ...
- **Kabul Edilebilir Hedef Olasılık / Risk Seviyesi:** ...

#### Ağaç Yapısı
- [Tepe Olay] <- (VE / VEYA)
  - [Ara Olay 1] <- (VE / VEYA)
    - [Temel Olay 1A] (Tahmini Olasılık: ...)
    - [Temel Olay 1B] (Tahmini Olasılık: ...)
  - [Ara Olay 2] <- (VE / VEYA)
    - [Temel Olay 2A] (Tahmini Olasılık: ...)

#### Tespit Edilen Tek Hata Noktaları (SPOF)
1. ...

#### Planlanan `VE` Kapısı (Savunma Katmanı) İyileştirmeleri
1. ...
```
