# İkinci Dereceden Düşünme ve Fermi Tahmini

İki kritik beceri stratejik kararların kalitesini belirler: **sonucun sonucunu görebilmek** (İkinci Dereceden Düşünme) ve **eksik veriyle hızlı mertebe hesabı yapabilmek** (Fermi Tahmini).

---

## 1. İkinci Dereceden Düşünme (Second-Order Thinking)

- **Birinci Derece Düşünme:** Hızlı, doğrusal ve anlık sonuca bakar (*"Önbellek ekleyelim, sorgu hızlansın"*).
- **İkinci Derece Düşünme:** Zaman ve sistem etkileşimlerini hesaba katar (*"Önbellek eklendiğinde bayat veri riski nasıl yönetilecek? Önbellek sıfırlandığında oluşacak 'thundering herd' yükünü veritabanı kaldırabilir mi?"*).

### Kobra Etkisi (Ters Teşvik Tuzağı)
Kısa vadeli tek bir metriği ödüllendiren çözüm, ikinci derecede asıl problemi büyütebilir:
- *Örnek:* "Kapatılan hata (bug) sayısına göre prim vermek" → Geliştiricilerin bilerek ufak hatalar üretip kapatmasına veya karmaşık sorunları parçalamasına yol açar.
- *Örnek:* "Her hata sonrası manuel onay adımı eklemek" → Sürüm hızını düşürür, değişiklik boyutunu büyütür, daha büyük patlamalara sebep olur.

### 10-10-10 ve Etki Matrisi Şablonu

| Karar | 1. Derece Etki (10 Dakika / 1 Hafta) | 2. Derece Etki (10 Ay) | 3. Derece Etki (10 Yıl / Kalıcı Sistem) | Risk Azaltma |
| :--- | :--- | :--- | :--- | :--- |
| Örn: Acil durumda veritabanı doğrulama kısıtını kaldırmak | Hızlı yama, servis hemen açılır | Bozuk/tutarsız veriler birikir | Temizlemesi aylar süren veri borcu | Yalnızca geçici flag + veri temizleme işi aynı sprintte açılır |

---

## 2. Fermi Tahmini (Order-of-Magnitude Estimation)

Fizikçi Enrico Fermi'nin yaklaşımıyla, kesin verinin olmadığı durumlarda bir büyüklüğü mantıksal alt çarpanlara bölerek **doğru mertebeyi (10'luk basamağı)** dakikalar içinde bulabilirsiniz.

### Alt-Üst Sınır (Geometrik Ortalama) Yöntemi
Her çarpan için tek bir sayı sallamak yerine makul bir **alt sınır ($L$)** ve **üst sınır ($U$)** belirleyin; orta değer olarak geometrik ortalamayı alın:
$$\text{Tahmin} = \sqrt{L \times U}$$

### Örnek: Yeni Bir Mikroservisin Günlük Ağ Trafiği Tahmini
1. **Aktif Günlük Kullanıcı:** `10.000` – `50.000` → $\sqrt{10.000 \times 50.000} \approx 22.360$
2. **Kullanıcı Başına Günlük İstek:** `5` – `20` → $\sqrt{5 \times 20} = 10$
3. **Ortalama Yanıt Boyutu (KB):** `2` – `10` → $\sqrt{2 \times 10} \approx 4.47\text{ KB}$
4. **Günlük Toplam Trafik:** $22.360 \times 10 \times 4.47\text{ KB} \approx 1.000.000\text{ KB} \approx 1\text{ GB/gün}$

Bu hesabı CLI ile saniyeler içinde çalıştırabilirsiniz:
```bash
python ../araclar/spc_cli.py fermi --carpanlar "Kullanici:10000:50000,GunlukIstek:5:20,BoyutKB:2:10"
```

### Pratik Fermi Kontrol Kuralları
- **Çarpanları 3–6 arasında tutun:** Daha azı kaba kalır, daha fazlası hata biriktirmez ama gereksiz karmaşıklık yaratır.
- **Yuvarlamaktan korkmayın:** Fermi'de amaç `1.042 GB` değil, ihtiyacın `10 MB` mı, `1 GB` mı yoksa `100 GB` mı olduğunu bilmektir.
- **Hatalar birbirini dengeler:** Bazı çarpanları biraz yüksek, bazılarını biraz düşük tahmin ettiğiniz için çarpım sonucu beklenenden çok daha isabetli çıkar.
