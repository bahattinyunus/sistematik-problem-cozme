# Balık Kılçığı Diyagramı (Ishikawa / Neden-Sonuç Analizi)

Kaoru Ishikawa tarafından geliştirilen **Balık Kılçığı (Fishbone) Diyagramı**, tek bir sonuca (balığın başı) etki eden tüm olası nedenleri ana kategorilere (kılçıklara) ayırarak görünür kılan bir kök neden tarama aracıdır.

**Ne zaman tercih edilmeli?** Problem karmaşık olduğunda, birden fazla ekip veya katman (yazılım, donanım, süreç, insan) etkileştiğinde ve 5 Neden tek başına dar kaldığında kullanılır.

---

## Kategori Çerçeveleri

### 1. Üretim / Operasyon (Klasik 6M)
- **Man (İnsan):** Eğitim, yorgunluk, bilgi aktarımı, rol belirsizliği
- **Machine (Makine/Ekipman):** Donanım arızası, kalibrasyon, kapasite sınırı
- **Method (Yöntem/Süreç):** Prosedür eksikliği, onay adımları, standart dışı işleyiş
- **Material (Malzeme/Girdi):** Ham madde kalitesi, tedarik tutarsızlığı
- **Measurement (Ölçüm):** Sensör doğruluğu, metrik körlüğü, yanlış alarm eşikleri
- **Mother Nature / Milieu (Çevre):** Sıcaklık, nem, ağ gürültüsü, dış bağımlılıklar

### 2. Yazılım ve Otonom Sistemler Uyarlaması (6K)
1. **İnsan ve Organizasyon:** Bilgi silosu, görev devri (handoff), on-call yükü
2. **Süreç ve Yönetişim:** Kod inceleme, değişiklik yönetimi, sürüm takvimi
3. **Uygulama ve Mimari:** Yarış durumları (race condition), zaman aşımı, bağımlılıklar
4. **Veri ve Konfigürasyon:** Şema kayması, bozuk varsayılanlar, önbellek tutarsızlığı
5. **Altyapı ve Donanım:** Ağ gecikmesi, disk I/O, sensör gürültüsü, kaynak sınırı
6. **Dış Etkenler:** Üçüncü parti API kesintileri, ani trafik artışı, fiziksel ortam

---

## Mermaid Şablonu

```mermaid
flowchart LR
    subgraph Nedenler
        I["İnsan / Organizasyon"]
        S["Süreç"]
        T["Teknoloji / Mimari"]
        V["Veri / Konfigürasyon"]
        A["Altyapı / Donanım"]
        D["Dış Etkenler"]
    end

    I --> K["SONUÇ: İstenmeyen Problem"]
    S --> K
    T --> K
    V --> K
    A --> K
    D --> K
```

---

## Örnek Uygulama: Canlı Sürüm Sonrası Yüksek Hata Oranı

```text
  İnsan / Organizasyon             Süreç                        Teknoloji / Mimari
   ├── On-call devir notu eksik     ├── Canary dağıtım yok       ├── Bağlantı havuzu sınırı düşük
   └── Tek kişi onaylı PR           └── Geri alma (rollback)     └── Yeni önbellek anahtarı çakışması
                                         tatbikatı yapılmamış
        \                               |                               /
         \                              |                              /
  ===========================================================================> [ Sürüm v2.14 Sonrası %12 5xx Hatası ]
         /                              |                              \
        /                               |                               \
   ├── Üretim verisiyle test yok    ├── Tek bölge (AZ) bağımlı   ├── Üçüncü parti kimlik API'si yavaş
   └── Ortam değişkeni eski         └── Disk IOPS limiti         └── Trafik kampanyası eşzamanlı
  Veri / Konfigürasyon             Altyapı / Donanım             Dış Etkenler
```

---

## Uygulama Adımları

1. **Balığın başına** somut, ölçülebilir problem cümlesini yazın (örn. *"Sipariş servisinde P99 gecikmesi 400ms'den 3.2sn'ye çıktı"*).
2. **6 ana kategoriyi** çizin ve ekiple her kategori altında beyin fırtınası yapın.
3. Her alt kılçık için **"Neden?"** sorusunu 2-3 kat derinleştirin.
4. En olası **2-3 aday kök nedeni** kırmızı/yıldız ile işaretleyin ve verilerle (log/metrik/test) doğrulayın.
5. Doğrulanan nedenleri [5 Neden Analizi](5-neden-analizi.md) veya [FMEA Risk Matrisi](../03-karar-matrisleri/risk-analizi-ve-fmea.md) ile aksiyona dönüştürün.

---

## Hızlı Metin Şablonu

```markdown
### Balık Kılçığı Analizi — [Problem Özeti]

- **Sonuç (Balığın Başı):** ...
- **İnsan / Organizasyon:** [Neden 1], [Neden 2]
- **Süreç:** [Neden 1], [Neden 2]
- **Teknoloji / Mimari:** [Neden 1], [Neden 2]
- **Veri / Konfigürasyon:** [Neden 1], [Neden 2]
- **Altyapı / Donanım:** [Neden 1], [Neden 2]
- **Dış Etkenler:** [Neden 1], [Neden 2]
- **Kanıtla Doğrulanan En Kritik 3 Neden:**
  1. ...
  2. ...
  3. ...
```
