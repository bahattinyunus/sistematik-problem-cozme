# Kriz Tatbikatı (GameDay) ve Kaos Mühendisliği

Yedekli (redundant) bir sistem kurmak kolaydır; ancak gerçekten kriz anında devreye girip girmediğini **yalnızca kontrollü arıza enjeksiyonuyla** bilebilirsiniz. Test edilmemiş bir yedekleme veya geri alma (rollback) planı, kriz anında muhtemelen çalışmayacaktır.

> **GameDay:** Gerçek müşterilere zarar vermeden, kontrollü patlama yarıçapıyla (blast radius) sisteme planlı arıza verilerek teknik dayanıklılığın ve ekip reflekslerinin sınandığı tatbikattır.

---

## 5 Adımlı Kaos Tatbikatı Akışı

1. **Kararlı Durum (Steady State) Hipotezi Kurun:** Sistemin normal sağlığını gösteren 2–3 ölçülebilir metrik seçin (örn. *Sipariş başarı oranı `>= %99.9` ve P99 `< 300 ms`*).
2. **Patlama Yarıçapını Sınırlayın:** Deneyi önce hazırlık (staging) veya üretimin yalnızca `%1`'lik izole canary diliminde başlatın.
3. **Acil Durdurma (Abort) Kriterini Belirleyin:** Hangi eşik aşılırsa tek komutla arıza enjeksiyonu durdurulacak? (Örn. `5xx > %2` olursa anında durdur).
4. **Arızayı Enjekte Edin ve Gözlemleyin:**
   - Harici API'ye `+4 sn` gecikme verin.
   - Önbellek (Redis) düğümünü kapatın.
   - Bir veritabanı okuma replikasını devreden çıkarın.
5. **Bulguları Kalıcı Aksiyonlara Dönüştürün:** Tatbikat sonunda beklenen alarm çalmadıysa veya devre kesici açılmadıysa [Postmortem Şablonu](../01-kok-neden-analizi/postmortem-sablonu.md) ile aksiyon açın.

---

## Örnek GameDay Senaryo Tablosu

| Senaryo | Enjekte Edilen Arıza | Beklenen Sistem Davranışı | Abort Eşiği |
| :--- | :--- | :--- | :--- |
| **GD-01: Ödeme API Yavaşlaması** | Ödeme ağ geçidine `5 sn` yapay gecikme | Devre kesici `1.5 sn` timeout sonrası açılır; sipariş kuyruğa alınır | Sipariş API 5xx oranı `> %1` |
| **GD-02: Önbellek Çöküşü** | Redis örneğinin kapatılması | İstekler tek seferlik korumayla (singleflight) DB'ye düşer; DB CPU `< %75` kalır | DB CPU `> %85` (30 sn) |
| **GD-03: On-Call Devir Testi** | Hazırlık ortamında sentetik SEV-2 alarmı | On-call mühendis 10 dk içinde triyaj kanalını açar ve runbook'u bulur | — (Eğitim tatbikatı) |

---

## Hızlı GameDay Plan Şablonu

CLI ile oluşturmak için:
```bash
python ../araclar/spc_cli.py sablon gameday --baslik "Redis Kesintisi Tatbikatı"
```

```markdown
# GameDay Tatbikat Planı: [Tatbikat Başlığı]

- **Tarih / Saat:** YYYY-AA-GG HH:MM
- **Ortam ve Kapsam:** Staging / Üretim (%1 Canary)
- **Tatbikat Sorumlusu:** [İsim]

## 1. Kararlı Durum (Steady State) Metrikleri
- Metrik 1: ...
- Metrik 2: ...

## 2. Enjekte Edilecek Arıza ve Beklenen Sonuç
- **Arıza:** ...
- **Beklenen Davranış:** ...

## 3. Acil Durdurma (Abort) Kriteri ve Geri Alma Komutu
- **Eşik:** ...
- **Komut / Aksiyon:** ...

## 4. Tatbikat Sonucu ve Açılan İyileştirmeler
- [ ] Beklenen alarmlar zamanında tetiklendi mi?
- [ ] Yeni aksiyon maddeleri kaydedildi mi?
```
