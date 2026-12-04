# Sistem Düşüncesi ve Oyun Kitapları (`05-sistem-dusuncesi-ve-oyun-kitaplari`)

Tekil bir hatayı çözmek yeterli değildir; karmaşık sistemlerde yapılan bir müdahale gecikmeli yan etkilerle başka bir yerde yeni bir kriz doğurabilir. Bu modül, **sistem dinamiklerini okuma, belirsizlik türüne göre karar alma, mimari kararları kayıt altına alma ve sistem dayanıklılığını kontrollü tatbikatlarla test etme** oyun kitaplarını içerir.

---

## Hangi Oyun Kitabını Ne Zaman Kullanmalı?

| Durum / İhtiyaç | Kullanılacak Çerçeve | Temel Kazanç | Rehber |
| :--- | :--- | :--- | :--- |
| Çözümler bir süre sonra aynı sorunu daha büyük geri getiriyor | **Sistem Düşüncesi ve Geri Bildirim Döngüleri** | Kısır döngüleri (arketip) ve en yüksek kaldıraçlı müdahale noktasını bulur | [Sistem Düşüncesi ve Döngüler](sistem-dusuncesi-ve-donguler.md) |
| Sorunun doğası belirsiz; analiz mi deney mi yoksa acil müdahale mi seçilecek? | **Cynefin Karar Çerçevesi** | Açık, Çetrefilli, Karmaşık ve Kaotik alanları ayırarak yanlış yöntem seçimini önler | [Cynefin Karar Çerçevesi](cynefin-karar-cercevesi.md) |
| Kritik bir mimari/stratejik karar 6 ay sonra unutulup tartışılıyor | **Mimari Karar Kaydı (ADR)** | Kararın bağlamını, elenen seçenekleri ve ödünleşmeleri (trade-off) kalıcı kılar | [Mimari Karar Kaydı (ADR)](mimari-karar-kaydi-adr.md) |
| Yedeklilik ve alarmların gerçek krizde çalışıp çalışmadığından emin değiliz | **Kriz Tatbikatı (GameDay) & Kaos Mühendisliği** | Kontrollü deneylerle gizli tek hata noktalarını üretim kesintisi olmadan yakalar | [Kriz Tatbikatı & Kaos](kriz-tatbikati-ve-kaos-muhendisligi.md) |

---

## Hızlı CLI Şablonları

```bash
python ../araclar/spc_cli.py sablon adr --baslik "Olay Akışı Altyapısı Seçimi"
python ../araclar/spc_cli.py sablon gameday --baslik "Ödeme API Gecikme Tatbikatı"
```
