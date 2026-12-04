# Karar Matrisleri ve Önceliklendirme Çerçeveleri

Kök neden bulunduktan sonra önümüzde genellikle birden fazla çözüm adayı vardır. Doğru kararı duygusal tepkilerle değil; **geri döndürülebilirlik, etki, efor, maliyet ve risk** eksenlerinde şeffaf puanlama ile almak gerekir.

---

## Tip 1 ve Tip 2 Kararlar (Jeff Bezos Çerçevesi)

| Karar Türü | Özellik | Karar Süreci |
| :--- | :--- | :--- |
| **Tip 1 (Tek Yönlü Kapı)** | Geri döndürülemez veya geri dönüşü aşırı maliyetlidir (veritabanı motoru değişimi, halka açık API sözleşmesi, fiziksel donanım seçimi). | Yavaş, derin analiz, [Ağırlıklı Karar Matrisi](agirlikli-karar-matrisi.md) ve [FMEA Risk Analizi](risk-analizi-ve-fmea.md) gerektirir. |
| **Tip 2 (Çift Yönlü Kapı)** | Kolayca geri alınabilir (özellik bayrağı, UI yerleşimi, önbellek TTL ayarı, küçük süreç deneyi). | Hızlı karar verin; [Etki/Efor](etki-efor-matrisi.md) veya [Hızlı Prototip](../README.md#5-aşamalı-problem-çözme-döngüsü) ile deneyin. |

> **Yaygın Hata:** Tip 2 kararları Tip 1 gibi haftalarca komitelerde tartışmak; ya da Tip 1 kararları Tip 2 gibi aceleyle almaktır.

---

## Araç Seçim Rehberi

| İhtiyaç | Kullanılacak Çerçeve | CLI Desteği | Doküman |
| :--- | :--- | :---: | :--- |
| Günlük/haftalık iş yükü ve kriz triyajı | **Eisenhower Matrisi** | — | [Eisenhower Matrisi](eisenhower-matrisi.md) |
| Backlog, ürün özelliği veya iyileştirme sıralaması | **Etki/Efor & RICE Skorlama** | `spc_cli.py rice` | [Etki/Efor & RICE](etki-efor-matrisi.md) |
| Teknoloji, mimari veya tedarikçi seçimi | **Ağırlıklı Karar Matrisi (MCDA)** | `spc_cli.py karar` | [Ağırlıklı Karar Matrisi](agirlikli-karar-matrisi.md) |
| Kritik arıza modları ve önleyici risk puanlaması | **5×5 Risk & FMEA (RPN)** | `spc_cli.py fmea` | [Risk Analizi ve FMEA](risk-analizi-ve-fmea.md) |
| Kararlarda ve olaylarda yetki, onay ve yürütme netliği | **RACI & RAPID Matrisleri** | — | [RACI ve RAPID](raci-ve-rapidi-sorumluluk-matrisi.md) |
| Canlı kriz anında soğukkanlı müdahale | **4 Fazlı Kriz Kontrol Listesi** | — | [Kriz Anı Kontrol Listesi](kriz-ani-kontrol-listesi.md) |
