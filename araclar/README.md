# Python CLI Araç Seti (`spc_cli.py`)

Bu dizin, karar matrisi, RICE, FMEA, Fermi tahmini, şablon üretimi ve depo bütünlüğü doğrulama işlemlerini **hiçbir dış paket kurulumu gerektirmeden** (yalnızca Python 3 standart kütüphanesi ile) çalıştıran `spc_cli.py` aracını içerir.

---

## Komutlar ve Örnek Kullanımlar

### 1. Ağırlıklı Karar Matrisi (`karar`)
Kriter ağırlıklarını otomatik normalize eder, seçenekleri puanlar ve ilk iki seçenek arasındaki fark `%5`'ten küçükse hassasiyet uyarısı verir.

```bash
python araclar/spc_cli.py karar araclar/ornekler/karar_ornegi.json
```

### 2. RICE Önceliklendirme (`rice`)
`RICE = (Erişim × Etki × Güven) / Efor` formülüyle girişimleri sıralar.

```bash
python araclar/spc_cli.py rice araclar/ornekler/rice_ornegi.json
```

### 3. FMEA Risk Analizi (`fmea`)
`RPN = Şiddet × Olasılık × Tespit` hesabıyla hata modlarını `Kritik`, `Yüksek`, `Orta`, `Düşük` olarak sınıflandırır.

```bash
python araclar/spc_cli.py fmea araclar/ornekler/fmea_ornegi.json
```

### 4. Hata Ağacı Analizi (`fta`)
`VE` / `VEYA` kapı ağacından tepe olay olasılığını hesaplar ve tek hata noktalarını (SPOF) listeler.

```bash
python araclar/spc_cli.py fta araclar/ornekler/fta_ornegi.json
```

### 5. Pareto 80/20 Analizi (`pareto`)
Nedenleri büyükten küçüğe sıralar, kümülatif yüzdeyi hesaplar ve `%80` eşiğindeki kritik çekirdeği işaretler.

```bash
python araclar/spc_cli.py pareto araclar/ornekler/pareto_ornegi.json
```

### 6. Fermi Tahmini (`fermi`)
Her çarpan için alt-üst sınır geometrik ortalamasını alarak büyüklük mertebesini hesaplar.

```bash
python araclar/spc_cli.py fermi --carpanlar "Kullanici:10000:50000,GunlukIstek:5:20,BoyutKB:2:10"
```

### 7. Bayesci Olasılık Güncellemesi (`bayes`) ve Beklenen Değer (`ev`)
Taban oranı yanılgısını önlemek için `P(H|E)` hesaplar ve belirsiz senaryoları Beklenen Değer (`EV`) üzerinden sıralar.

```bash
python araclar/spc_cli.py bayes --oncelik 0.01 --duyarlilik 0.95 --yanlis-pozitif 0.05
python araclar/spc_cli.py ev araclar/ornekler/ev_ornegi.json
```

### 8. Problem Triyaj ve Metodoloji Önerisi (`triage`)
Problem alanı (`teknik | otonom | organizasyon | strateji`), aciliyet ve karar geri dönüş zorluğuna göre uygun kök neden, zihinsel model ve karar matrisi paketini önerir.

```bash
python araclar/spc_cli.py triage --tur teknik --aciliyet yuksek --geri-donus zor
python araclar/spc_cli.py triage --tur strateji --geri-donus zor --json
```

> **JSON Çıktısı:** `karar`, `rice`, `fmea`, `fta`, `pareto`, `fermi`, `bayes`, `ev` ve `triage` komutlarının tamamı `--json` bayrağıyla makine-okunabilir JSON çıktısı verir.

### 9. Hazır Şablon Üretici (`sablon`)
`5-neden`, `postmortem`, `vaka`, `pre-mortem`, `adr` veya `gameday` şablonunu bugünün tarihiyle üretir:

```bash
python araclar/spc_cli.py sablon 5-neden --baslik "Ödeme Servisi Zaman Aşımı"
python araclar/spc_cli.py sablon adr --baslik "Olay Akışı Altyapısı Seçimi"
python araclar/spc_cli.py sablon gameday --baslik "Ödeme API Gecikme Tatbikatı"
python araclar/spc_cli.py sablon postmortem --baslik "API Gateway Kesintisi" --cikti rapor.md
```

### 10. Depo Doğrulama (`dogrula`)
Tüm `.md` dosyalarının UTF-8 (BOM'suz) olduğunu, zorunlu klasörleri ve tüm göreli Markdown linklerini (`#anchor` dahil) kontrol eder.

```bash
python araclar/spc_cli.py dogrula
```

---

## Testleri Çalıştırma

```bash
python -m unittest discover -s araclar/tests -v
```
