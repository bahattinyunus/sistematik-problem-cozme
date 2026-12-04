# Pareto İlkesi (80/20) ve Kısıtlar Teorisi (Theory of Constraints — ToC)

Bir sistemde her şeyi aynı anda iyileştirmeye çalışmak kaynak israfıdır. **Pareto İlkesi** dikkatinizi en yüksek getirili `%20`'ye odaklamayı öğretirken; Eliyahu Goldratt'ın **Kısıtlar Teorisi (ToC)** sistemin genel çıktısını sınırlayan **tek bir darboğazı** bulup önce onu çözmeyi zorunlu kılar.

> **Temel Gerçek:** Darboğaz dışındaki herhangi bir noktada yapılan hız artışı, sistemin toplam çıktısını artırmaz; yalnızca darboğazın önünde daha fazla bekleyen iş (kuyruk/envanter) biriktirir.

---

## Pareto Analizi (80/20 Kuralı)

Sonuçların yaklaşık `%80`'i, nedenlerin yaklaşık `%20`'sinden kaynaklanır:
- Hataların `%80`'i kod tabanının veya modüllerin `%20`'sinde yoğunlaşır.
- Müşteri şikayetlerinin `%80`'i birkaç temel akıştan gelir.
- Sistem gecikmesinin `%80`'i birkaç kritik sorgu veya kilitlenmeden doğar.

### Uygulama Adımı
1. Son 30–90 günün verisini toplayın (hatalar, destek talepleri, gecikme süreleri).
2. Nedenleri etki büyüklüğüne göre azalan sırada dizin ve kümülatif yüzdeyi hesaplayın.
3. İlk `%20`'lik dilimdeki nedenlere odaklanın; geri kalanını şimdilik erteleyin.

CLI ile otomatik Pareto hesaplamak için:
```bash
python ../araclar/spc_cli.py pareto ../araclar/ornekler/pareto_ornegi.json
```

---

## Kısıtlar Teorisi: 5 Odaklanma Adımı

1. **Kısıtı Tanımla (Identify):** Tüm akışta en uzun kuyruğun biriktiği, kapasitesi talebin altında kalan tek noktayı bulun (örn. kod inceleme sırası, veritabanı yazma kilidi, QA ortamı).
2. **Kısıtı Sömür / En İyi Kullan (Exploit):** Ekstra yatırım yapmadan darboğazın boş kalmamasını ve gereksiz işlerle meşgul olmamasını sağlayın (örn. darboğaz olan kıdemli mühendisin stil/format incelemelerini linter'a devretmesi).
3. **Her Şeyi Kısıta Tabi Kıl (Subordinate):** Darboğaz dışındaki adımların hızını darboğazın sindirebileceği hıza göre ayarlayın; WIP (Work In Progress) limiti koyun ki önü şişmesin.
4. **Kısıtı Yükselt (Elevate):** İlk 3 adım yetmediyse darboğaza gerçek kapasite ekleyin (örn. okuma replikası eklemek, yeni test ortamı kurmak, ek uzman görevlendirmek).
5. **Atalete Düşme, Başa Dön (Repeat):** Bir darboğaz kırıldığında başka bir nokta yeni kısıt haline gelir. Eski kısıt için koyduğunuz kuralları gözden geçirin ve 1. adıma dönün.

---

## Sistem Sağlığı İçin 3 Ölçüt (ToC Metrikleri)

| Ölçüt | Tanım | Mühendislik / Operasyon Karşılığı |
| :--- | :--- | :--- |
| **Çıktı (Throughput — T)** | Sistemin müşteriye değer/gelir üreten teslim hızı | Canlıya ulaşan ve değer üreten özellik/işlem sayısı |
| **Envanter (Inventory — I)** | Sistemde başlamış ama henüz bitmemiş işler | Açık PR'lar, test bekleyen görevler, kuyruktaki mesajlar |
| **İşletme Gideri (Operating Expense — OE)** | Envanteri çıktıya dönüştürmek için harcanan maliyet | Sunucu maliyeti, bakım emeği, toplantı süresi |

---

## Darboğaz Teşhis Şablonu

```markdown
### Kısıtlar Teorisi Analizi — [Süreç / Sistem Adı]

1. **Akış Adımları ve Ortalama Bekleme Süreleri:**
   - Adım 1: ... (İşlem: ..., Bekleme: ...)
   - Adım 2: ... (İşlem: ..., Bekleme: ...)
   - Adım 3: ... (İşlem: ..., Bekleme: ...)
2. **Tespit Edilen Ana Kısıt (Darboğaz):** ...
   - *Kanıt:* Kuyruk uzunluğu / CPU veya bekleme oranı / WIP yığılması
3. **Sömürme (Sıfır Maliyetli Verim Artışı):** Darboğazın yaptığı hangi iş başkasına/otomasyona devredilecek?
4. **Tabi Kılma (WIP Limiti):** Önceki adımlar nasıl yavaşlatılacak/sınırlandırılacak?
5. **Yükseltme (Gerekirse Yatırım):** Kapasite nasıl artırılacak?
6. **Bir Sonraki Olası Kısıt:** Bu darboğaz açıldığında sıradaki tıkanma noktası neresi olacak?
```
