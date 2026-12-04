# Tersine Mühendislik (Inversion) ve Ön-Otopsi (Pre-Mortem)

Matematikçi Carl Jacobi'nin ünlü ilkesi şudur: *"Invert, always invert"* (Tersine çevir, her zaman tersine çevir). İnsan beyni başarı senaryolarında iyimserlik önyargısına (optimism bias) kapılır; ancak **başarısızlık senaryolarını listelemekte** çok daha keskindir.

**"Bu projeyi nasıl başarılı kılarım?"** sorusu yerine **"Bu projeyi kesin olarak nasıl batırırım?"** sorusunu sormak, görünmeyen tehlikeleri proje başlamadan su yüzüne çıkarır.

---

## İki Temel Uygulama Tekniği

### 1. Karar Tersine Çevirme (Inversion)
Her hedef cümlesini tersine çevirin ve o durumdan kaçınmak için zorunlu kurallar koyun:

| Pozitif Hedef | Tersine Çevrilmiş Soru | Önleyici Kural |
| :--- | :--- | :--- |
| "Güvenilir bir API inşa etmek" | "Bu API'yi ilk hafta nasıl çökertiriz?" | Sınırsız payload, timeout eksikliği, rate-limit olmaması → **Hepsini en baştan sınırla** |
| "Yüksek performanslı bir ekip kurmak" | "Bu ekibi 3 ayda nasıl verimsiz ve mutsuz yaparız?" | Belirsiz öncelikler, kesintisiz toplantılar, suçlayıcı hatalar → **WIP limiti, odak blokları, blameless kültür** |
| "Başarılı bir veri tabanı göçü yapmak" | "Veri kaybıyla sonuçlanan bir göçü nasıl garantileriz?" | Yedeksiz tek yönlü şema değişikliği, geri alma testi yapmamak → **Expand-Contract deseni ve dry-run** |

### 2. Ön-Otopsi Atölyesi (Pre-Mortem — Gary Klein)
Büyük bir proje, mimari dönüşüm veya ürün lansmanı başlamadan önce ekiple 30 dakikalık bir oturum düzenlenir:

1. **Zaman Yolculuğu Kurun:** Ekibe şunu söyleyin: *"Şu an 6 ay sonradayız. Bu proje tam bir felaketle sonuçlandı. Neden battı?"*
2. **Sessiz Yazım (5–7 dk):** Grup düşüncesini (groupthink) engellemek için herkes kendi başına en olası 3–5 başarısızlık nedenini yazar.
3. **Sınıflandırma:** Nedenler teknik, operasyonel, ürün/pazar ve ekip/süreç olarak gruplanır.
4. **Önlem Tasarımı:** En yüksek olasılık × etki skoruna sahip ilk 5 senaryo için **erken uyarı sinyali** ve **önleyici aksiyon** tanımlanır.

---

## Hızlı Pre-Mortem Şablonu

CLI ile oluşturmak için:
```bash
python ../araclar/spc_cli.py sablon pre-mortem --baslik "Yeni Ödeme Altyapısı Geçişi"
```

```markdown
### Pre-Mortem (Ön-Otopsi) — [Proje / Girişim Adı]

- **Tarih:** YYYY-AA-GG
- **Hedeflenen Lansman / Tamamlanma:** YYYY-AA-GG
- **Senaryo:** "Bugünden 6 ay sonra bu girişim tamamen başarısız oldu."

#### Başarısızlık Senaryoları
| No | Başarısızlık Nedeni | Kategori | Olasılık (1-5) | Etki (1-5) | Erken Uyarı Sinyali | Önleyici Tedbir |
| :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| 1 | ... | Teknik | ... | ... | ... | ... |
| 2 | ... | Operasyon | ... | ... | ... | ... |
| 3 | ... | Süreç | ... | ... | ... | ... |

#### Devam / Dur Karar Eşiği (Kill Criteria)
- Hangi ölçülebilir eşik aşılırsa strateji değiştirilecek veya geri alınacak?
  - ...
```
