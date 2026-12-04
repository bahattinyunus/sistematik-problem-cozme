# Etki / Efor Matrisi ve RICE Skorlaması

Özellikle ürün geliştirme, teknik borç temizliği ve süreç iyileştirme listelerinde hangi işe önce başlanacağını nesnelleştirmek için iki tamamlayıcı yöntem kullanılır: hızlı görsel eleme için **Etki/Efor Matrisi**, sayısal sıralama için **RICE Skorlaması**.

---

## 1. Etki / Efor Matrisi

| Kadran | Etki | Efor | Strateji | Örnek |
| :--- | :---: | :---: | :--- | :--- |
| **Hızlı Kazanımlar (Quick Wins)** | Yüksek | Düşük | **Hemen başla** | Yavaş sorguya eksik veritabanı indeksi eklemek |
| **Büyük Projeler (Major Projects)** | Yüksek | Yüksek | **Fazlara böl ve planla** | Monolitik modülü olay güdümlü yapıya taşımak |
| **Dolgu İşler (Fill-ins)** | Düşük | Düşük | **Boşlukta veya otomasyonla yap** | Log formatını standartlaştırmak |
| **Nankör İşler (Thankless Tasks)** | Düşük | Yüksek | **Yapma / Reddet** | Ayda 1 kişinin kullandığı eski rapor ekranını sıfırdan yazmak |

---

## 2. RICE Skorlama Modeli

RICE, öznel "bence bu önemli" tartışmalarını 4 net bileşene böler:

$$\text{RICE Skoru} = \frac{\text{Erişim (Reach)} \times \text{Etki (Impact)} \times \text{Güven (Confidence)}}{\text{Efor (Effort)}}$$

### Ölçek Tanımları
- **Erişim (Reach):** Belirli bir sürede (örn. çeyrek dönem) etkilenecek kullanıcı, ekip veya işlem sayısı.
- **Etki (Impact):** Kişi/işlem başına beklenen iyileşme katsayısı (`3` = Devasa, `2` = Yüksek, `1` = Orta, `0.5` = Düşük, `0.25` = Çok Düşük).
- **Güven (Confidence):** Tahminlerinize ne kadar veriyle güvendiğiniz (`1.0` = %100 yüksek veri, `0.8` = %80 orta, `0.5` = %50 düşük/sezgisel).
- **Efor (Effort):** Toplam kişi-hafta veya kişi-ay maliyeti (sıfırdan büyük olmalıdır).

---

## Örnek RICE Tablosu (CLI Çıktısı)

`araclar/ornekler/rice_ornegi.json` dosyası üzerinde `python araclar/spc_cli.py rice araclar/ornekler/rice_ornegi.json` çalıştırarak otomatik sıralama alabilirsiniz:

| Girişim | Erişim | Etki | Güven | Efor (Kişi-Hafta) | RICE Skoru |
| :--- | :---: | :---: | :---: | :---: | :---: |
| SQL Sorgu İndeksleme & N+1 Temizliği | 5000 | 2.0 | 0.90 | 1.0 | **9000.0** |
| Otomatik Canary Geri Alma (Rollback) | 1200 | 3.0 | 0.85 | 2.0 | **1530.0** |
| Eski Yönetim Panelini Yeniden Yazma | 150 | 1.0 | 0.60 | 8.0 | **11.25** |

---

## Hızlı Değerlendirme Şablonu

```markdown
| Öneri / Görev | Erişim (R) | Etki (I) | Güven (C: 0-1) | Efor (E) | RICE = (R*I*C)/E | Kadran |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| ... | ... | ... | ... | ... | ... | Hızlı Kazanım / Büyük Proje |
```
