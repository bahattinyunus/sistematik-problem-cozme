# İlk İlkelerle Düşünme (First Principles Thinking)

**İlk İlkelerle Düşünme**, bir problemi başkalarının yaptıklarını kopyalayarak (**analoji ile düşünme**) çözmek yerine; fiziksel, matematiksel veya mantıksal olarak daha fazla parçalanamayan **en temel gerçeklere** kadar ayrıştırıp çözümü sıfırdan inşa etme yöntemidir.

---

## Analoji ile Düşünme vs. İlk İlkeler

| Boyut | Analoji ile Düşünme | İlk İlkelerle Düşünme |
| :--- | :--- | :--- |
| **Başlangıç Noktası** | "Sektör liderleri veya rakipler bunu yapıyor." | "Bu işin değişmez temel gereksinimleri neler?" |
| **Maliyet / Performans** | Mevcut çözüm üzerinde `%10–15` iyileşme | Mimariyi değiştirerek `3x–10x` sıçrama potansiyeli |
| **Risk** | Başkasının gizli varsayımlarını ve borcunu miras almak | İlk kurulumda daha yüksek zihinsel çaba gerektirir |
| **Ne Zaman Kullanılır?** | Düşük riskli, standart işlerde hız kazanmak için | Maliyet tavan yaptığında, darboğaz kırılmadığında veya yeni ürün/mimari tasarlarken |

---

## 3 Adımlı Varsayım Söküm Yöntemi

### Adım 1: Mevcut Varsayımları Yüzeye Çıkarın
Problemi ve mevcut çözümü yazın; "zaten böyle olmak zorunda" dediğiniz her cümleyi listeleyin.
- Örnek: *"Gerçek zamanlı bildirim için WebSocket kümesi ve 4 farklı mikroservis kurmalıyız."*

### Adım 2: Temel Gerçeklere (Atomlara) İndirgeyin
Sokratesçi sorularla her varsayımı sorgulayın:
1. *"Bunu kesin olarak biliyor muyuz, yoksa sadece bir alışkanlık mı?"*
2. *"Fiziksel, hukuki veya matematiksel bir zorunluluk mu?"*
3. *"Bu bileşeni tamamen çıkarırsak ne bozulur?"*

Temel gerçeklere indiğimizde gerçek gereksinim şudur:
- *"Tek yönlü, düşük frekanslı bildirimleri `<= 2 sn` gecikmeyle tarayıcıya ulaştırmak."*

### Adım 3: Sıfırdan En Sade Çözümü İnşa Edin
Temel gerçekleri karşılayan en az hareketli parçaya sahip yapıyı kurun:
- Çift yönlü iletişim gerekmiyorsa WebSocket kümesi yerine **Server-Sent Events (SSE)** veya mevcut CDN üzerinden akış yeterli olabilir.

---

## Mühendislik Örneği: Görüntü İşleme Maliyet Krizi

- **Analoji Yaklaşımı:** "Bulut GPU sunucu faturamız çok yüksek; %15 indirim için spot instance veya daha ucuz bir bulut sağlayıcıya geçelim."
- **İlk İlkeler Ayrıştırması:**
  1. Gelen isteklerin `%100`'ü GPU gerektiriyor mu? → Hayır, `%78`'i yalnızca yeniden boyutlandırma ve barkod okuma; CPU üzerinde `2ms`'de çözülüyor.
  2. Aynı görseller tekrar işleniyor mu? → Evet, `%45` tekrar oranı var; içerik karması (SHA-256) tabanlı önbellek hiç GPU çağırmadan yanıt verebilir.
  3. Kalan `%12`'lik gerçek yapay zekâ çıkarımı daha küçük, nicemlenmiş (quantized) bir modelle çözülebilir mi? → Evet.
- **Sonuç:** Sağlayıcı değiştirmeden GPU maliyeti `%84` azaltıldı.

---

## İlk İlkeler Çalışma Şablonu

```markdown
### İlk İlkeler Ayrıştırması — [Konu]

1. **Mevcut Durum / Geleneksel Çözüm:** ...
2. **Sorgulanan Varsayımlar:**
   - Varsayım 1: ... -> *Gerçekten zorunlu mu?* (Evet/Hayır, neden?)
   - Varsayım 2: ... -> *Gerçekten zorunlu mu?* (Evet/Hayır, neden?)
   - Varsayım 3: ... -> *Gerçekten zorunlu mu?* (Evet/Hayır, neden?)
3. **Değişmez Temel Gerçekler (Atomlar):**
   - Gerçek A: ...
   - Gerçek B: ...
4. **Sıfırdan Tasarlanan Çözüm:** ...
5. **Beklenen Kazanç (Maliyet / Hız / Karmaşıklık):** ...
```
