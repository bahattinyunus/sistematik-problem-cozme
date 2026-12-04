# Sistematik Problem Çözme (`sistematik-problem-cozme`)

![Sistematik Problem Çözme Kapak Görseli](gorseller/hero-sistematik-problem-cozme.jpg)

[![Doğrulama ve Testler](https://github.com/bahattinyunus/sistematik-problem-cozme/actions/workflows/ci.yml/badge.svg)](https://github.com/bahattinyunus/sistematik-problem-cozme/actions/workflows/ci.yml)
![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)
![Sıfır Bağımlılık](https://img.shields.io/badge/Bağımlılık-Sıfır_(Stdlib)-10B981)
[![Lisans: MIT](https://img.shields.io/badge/Lisans-MIT-F59E0B.svg)](LICENSE)

> *"Bir problemi çözmek için bir saatim olsaydı, 55 dakikasını problemi doğru tanımlamaya, 5 dakikasını ise çözüme ayırırdım."* — **Albert Einstein**

> *"İyi tanımlanmış bir problem, yarı yarıya çözülmüş demektir."* — **Charles Kettering**

> *"Karmaşıklık, bir sistemi anlamadığımızın itirafıdır; gerçek ustalık, karmaşık olanı en temel bileşenlerine ayırabilmektir."*

---

## İçindekiler

- [Vizyon ve Temel Felsefe](#vizyon-ve-temel-felsefe)
- [5 Aşamalı Problem Çözme Döngüsü](#5-aşamalı-problem-çözme-döngüsü)
- [Zihinsel Modeller ve Analiz Araçları](#zihinsel-modeller-ve-analiz-araçları)
- [Depo Yapısı ve Bilgi Tabanı](#depo-yapısı-ve-bilgi-tabanı)
- [Hızlı Başlangıç ve Python CLI Araç Seti](#hızlı-başlangıç-ve-python-cli-araç-seti)
- [Kriz Anı Kontrol Listesi](#kriz-anı-kontrol-listesi)
- [Okuma Listesi ve Referanslar](#okuma-listesi-ve-referanslar)
- [Katkıda Bulunma ve Lisans](#katkıda-bulunma-ve-lisans)

---

## Vizyon ve Temel Felsefe

İnsan zihni kriz ve belirsizlik anlarında panikle ilk aklına gelen yüzeysel çözüme sarılma eğilimindedir. Bu refleks, çoğunlukla asıl hastalığı iyileştirmek yerine yalnızca semptomları bastırır ve problemin daha büyük bir kriz olarak geri dönmesine yol açar.

Bu depo; **yazılım mimarisinde, otonom sistemlerde, organizasyon yönetiminde ve stratejik karar süreçlerinde** belirsizliği soğukkanlılıkla yönetme, kök nedene inme, kararları nesnel ölçütlere bağlama ve ölçeklenebilir çözümler inşa etme disiplinini pratik şablonlar, vaka analizleri ve sıfır bağımlılıklı bir CLI araç setiyle birleştirir.

---

## 5 Aşamalı Problem Çözme Döngüsü

![5 Aşamalı Problem Çözme Döngüsü](gorseller/5-asamali-dongu.jpg)

```mermaid
flowchart LR
    A["1. Tanımlama<br/>(Kök Neden & Çerçeve)"] --> B["2. Ayrıştırma<br/>(İlk İlkeler / ToC)"]
    B --> C["3. Hipotez<br/>(Karar Matrisi)"]
    C --> D["4. Doğrulama<br/>(Hızlı Prototip & Test)"]
    D --> E["5. Standartlaştırma<br/>(Kalıcı Sistem & Otomasyon)"]
    E -.->|"Yeni darboğaz / geri bildirim"| A
```

1. **Tanımlama ve Çerçeveleme:** Gürültüyü (*noise*) sinyalden ayır. *"Ne bozuldu?"* sorusundan önce *"Asıl ulaşmak istediğimiz hedef nedir ve önündeki gerçek engel ne?"* sorusunu ölçülebilir biçimde netleştir. *(Bkz. [Kök Neden Analizi Rehberi](01-kok-neden-analizi/README.md))*
2. **Ayrıştırma (First Principles Thinking):** Varsayımları ve *"herkes böyle yapıyor"* kalıplarını yık. Problemi fiziksel, matematiksel veya mantıksal olarak daha fazla bölünemeyen en temel gerçeklerine kadar parçala. *(Bkz. [İlk İlkeler Rehberi](02-zihinsel-modeller/ilk-ilkeler-first-principles.md))*
3. **Hipotez ve Seçenek Üretimi:** Tek bir çözüme aşık olma. En az üç farklı çözüm yolu tasarla; bunları etki, maliyet, uygulama hızı ve risk eksenlerinde puanla. *(Bkz. [Ağırlıklı Karar Matrisi](03-karar-matrisleri/agirlikli-karar-matrisi.md))*
4. **Hızlı Prototipleme ve Test:** Mükemmeli bekleyerek zaman kaybetme. En düşük maliyetle en hızlı geri bildirimi verecek deneyi kurgula ve hipotezini sahada test et.
5. **Standartlaştırma ve Önleme:** Çözülen bir problemin tekrar yaşanması sistem hatasıdır. Çözümü dokümante et, CI/CD veya izleme sistemleriyle otomatize et ya da kontrol listesine dönüştür. *(Bkz. [Postmortem Şablonu](01-kok-neden-analizi/postmortem-sablonu.md))*

---

## Zihinsel Modeller ve Analiz Araçları

| Metodoloji | Ne Zaman Kullanılır? | Temel Mekanizma | Rehber |
| :--- | :--- | :--- | :--- |
| **5 Neden (5 Whys)** | Tekrarlayan operasyonel veya teknik hatalarda | Yüzeydeki sorundan başlayıp kanıta dayalı biçimde *"Neden?"* sorusunu derinleştirerek sistemik kök kusura inmek | [5 Neden Analizi](01-kok-neden-analizi/5-neden-analizi.md) |
| **Balık Kılçığı (Ishikawa)** | Çok disiplinli ve çok katmanlı sorunlarda | Nedenleri İnsan, Süreç, Teknoloji, Veri, Altyapı ve Dış Etkenler ekseninde taramak | [Balık Kılçığı](01-kok-neden-analizi/balik-kilcigi-ishikawa.md) |
| **Hata Ağacı Analizi (FTA)** | Güvenlik-kritik, otonom ve dağıtık sistemlerde | `VE` / `VEYA` mantık kapılarıyla tepe olay olasılığını ve tek hata noktalarını (SPOF) modellemek | [Hata Ağacı (FTA)](01-kok-neden-analizi/hata-agaci-analizi-fta.md) |
| **Kısıtlar Teorisi (ToC) & Pareto** | Süreçler yavaşladığında veya tıkanıklık oluştuğunda | Sistemin tamamını yavaşlatan tek darboğazı bulup tüm kaynağı oraya odaklamak (`80/20`) | [Pareto & ToC](02-zihinsel-modeller/pareto-ve-kisitlar-teorisi.md) |
| **Tersine Mühendislik (Inversion)** | Başarıya giden yol belirsiz ve riskli olduğunda | *"Nasıl başarılı olurum?"* yerine *"Bu projeyi kesin olarak nasıl batırırım?"* diye sorup o yolları kapatmak | [Inversion & Pre-Mortem](02-zihinsel-modeller/tersine-muhendislik-inversion.md) |
| **Ockham & Hanlon Usturaları** | Birden fazla açıklama yarıştığında veya ekip içi gerilimde | En az varsayıma dayanan en sade hipotezi öncelemek; ihmali kötü niyete yormamak | [Usturalar Rehberi](02-zihinsel-modeller/ockhamin-usturasi-ve-hanlon.md) |
| **İkinci Dereceden Düşünme & Fermi** | Stratejik kararlarda ve eksik veriyle kapasite hesabında | *"6 ay sonra ne olur?"* etkisini izlemek ve alt-üst sınır geometrik ortalamasıyla mertebe tahmini yapmak | [İkinci Derece & Fermi](02-zihinsel-modeller/ikinci-dereceden-dusunme-ve-fermi.md) |
| **Bilişsel Önyargı Panzehirleri** | Kriz baskısında veya ekip kendi fikrine aşık olduğunda | Doğrulama önyargısı, batık maliyet ve grup düşüncesine karşı yapılandırılmış yanlışlama testleri uygulamak | [Önyargılar Rehberi](02-zihinsel-modeller/bilissel-onyargilar-rehberi.md) |

---

## Depo Yapısı ve Bilgi Tabanı

```text
sistematik-problem-cozme/
├── 01-kok-neden-analizi/       # 5 Whys, Balık Kılçığı (Ishikawa), Hata Ağacı (FTA) ve Blameless Postmortem
├── 02-zihinsel-modeller/       # First Principles, Inversion, ToC & Pareto, Usturalar, Fermi ve Önyargılar
├── 03-karar-matrisleri/        # Eisenhower, Etki/Efor & RICE, Ağırlıklı Karar Matrisi, FMEA ve Kriz Listesi
├── 04-vaka-analizleri/         # Gerçekçi dağıtık sistem, otonom robotik, teslimat, güvenlik ve maliyet vakaları
├── araclar/                    # Sıfır bağımlılıklı Python CLI (karar, rice, fmea, fta, pareto, fermi, triage, sablon, dogrula)
├── docs/                       # Kurulumsuz interaktif web çalışma masası (GitHub Pages uyumlu HTML/JS)
├── gorseller/                  # README kapak ve 5 aşamalı süreç döngüsü görselleri
├── CONTRIBUTING.md             # Katkı kuralları ve kalite standartları
└── LICENSE                     # MIT Lisansı
```

### Öne Çıkan Dosyalar

- **Kök Neden Analizi ([`01-kok-neden-analizi/`](01-kok-neden-analizi/README.md)):** [5 Neden](01-kok-neden-analizi/5-neden-analizi.md), [Ishikawa](01-kok-neden-analizi/balik-kilcigi-ishikawa.md), [Hata Ağacı (FTA)](01-kok-neden-analizi/hata-agaci-analizi-fta.md), [Postmortem Şablonu](01-kok-neden-analizi/postmortem-sablonu.md)
- **Zihinsel Modeller ([`02-zihinsel-modeller/`](02-zihinsel-modeller/README.md)):** [İlk İlkeler](02-zihinsel-modeller/ilk-ilkeler-first-principles.md), [Inversion & Pre-Mortem](02-zihinsel-modeller/tersine-muhendislik-inversion.md), [Pareto & ToC](02-zihinsel-modeller/pareto-ve-kisitlar-teorisi.md), [Ockham & Hanlon](02-zihinsel-modeller/ockhamin-usturasi-ve-hanlon.md), [İkinci Derece & Fermi](02-zihinsel-modeller/ikinci-dereceden-dusunme-ve-fermi.md), [Bilişsel Önyargılar](02-zihinsel-modeller/bilissel-onyargilar-rehberi.md)
- **Karar Matrisleri ([`03-karar-matrisleri/`](03-karar-matrisleri/README.md)):** [Eisenhower](03-karar-matrisleri/eisenhower-matrisi.md), [Etki/Efor & RICE](03-karar-matrisleri/etki-efor-matrisi.md), [Ağırlıklı Karar Matrisi](03-karar-matrisleri/agirlikli-karar-matrisi.md), [Risk Analizi & FMEA](03-karar-matrisleri/risk-analizi-ve-fmea.md), [4 Fazlı Kriz Kontrol Listesi](03-karar-matrisleri/kriz-ani-kontrol-listesi.md)
- **Vaka Analizleri ([`04-vaka-analizleri/`](04-vaka-analizleri/README.md)):**
  - [Vaka 01: Yüksek Trafikte Dağıtık Sistem Gecikme Krizi](04-vaka-analizleri/vaka-01-dagitik-sistem-gecikme-krizi.md)
  - [Vaka 02: Otonom Mobil Robotta (AMR) Sensör Sapması ve Acil Duruş](04-vaka-analizleri/vaka-02-otonom-sistem-sensor-sapmasi.md)
  - [Vaka 03: Büyüyen Mühendislik Ekibinde Teslimat Darboğazı](04-vaka-analizleri/vaka-03-organizasyonel-teslimat-darbogazi.md)
  - [Vaka 04: Uyarı Yorgunluğu (Alert Fatigue) ve Güvenlik Olayının Gözden Kaçması](04-vaka-analizleri/vaka-04-guvenlik-ve-erisim-krizi.md)
  - [Vaka 05: Bulut ve Yapay Zekâ Altyapısında 4 Kat Maliyet Patlaması](04-vaka-analizleri/vaka-05-maliyet-patlamasi-ve-ilk-ilkeler.md)
  - [Yeni Vaka Şablonu](04-vaka-analizleri/vaka-sablonu.md)

---

## İnteraktif Web Çalışma Masası (`docs/`)

Terminal kullanmadan doğrudan tarayıcıda **Ağırlıklı Karar Matrisi, RICE, FMEA (RPN), Fermi Tahmini ve kalıcı 4 Fazlı Kriz Kontrol Listesi** hesaplamaları yapmak için [`docs/index.html`](docs/index.html) uygulamasını açabilir veya [GitHub Pages kurulum rehberiyle](docs/README.md) yayınlayabilirsiniz.

---

## Hızlı Başlangıç ve Python CLI Araç Seti

Depo herhangi bir dış kütüphane kurulumu gerektirmeyen (saf Python 3 standart kütüphanesi) [`araclar/spc_cli.py`](araclar/spc_cli.py) aracıyla birlikte gelir. Tüm kullanım detayları için [Araçlar Kılavuzuna](araclar/README.md) bakabilirsiniz.

```bash
# 1. Problem profiline göre metodoloji paketi öner (triage)
python araclar/spc_cli.py triage --tur teknik --aciliyet yuksek --geri-donus zor

# 2. Ağırlıklı karar matrisi hesapla (Markdown veya --json)
python araclar/spc_cli.py karar araclar/ornekler/karar_ornegi.json
python araclar/spc_cli.py karar araclar/ornekler/karar_ornegi.json --json

# 3. RICE önceliklendirme tablosu üret
python araclar/spc_cli.py rice araclar/ornekler/rice_ornegi.json

# 4. FMEA Risk Öncelik Sayısı (RPN) hesapla
python araclar/spc_cli.py fmea araclar/ornekler/fmea_ornegi.json

# 5. Hata Ağacı (FTA) tepe olay olasılığı ve SPOF tespiti yap
python araclar/spc_cli.py fta araclar/ornekler/fta_ornegi.json

# 6. Pareto (80/20) kümülatif etki analizi çalıştır
python araclar/spc_cli.py pareto araclar/ornekler/pareto_ornegi.json

# 7. Fermi büyüklük tahmini yap
python araclar/spc_cli.py fermi --carpanlar "Kullanici:10000:50000,GunlukIstek:5:20,BoyutKB:2:10"

# 8. Tarih damgalı yeni bir analiz şablonu üret
python araclar/spc_cli.py sablon postmortem --baslik "Ödeme API 504 Kesintisi"

# 9. Depo UTF-8 bütünlüğünü, linkleri ve testleri doğrula
python araclar/spc_cli.py dogrula
python -m unittest discover -s araclar/tests -v
```

---

## Kriz Anı Kontrol Listesi

> Genişletilmiş 4 fazlı protokol için: [Kriz Anı Kontrol Listesi](03-karar-matrisleri/kriz-ani-kontrol-listesi.md)

- [ ] Şu an tepki verdiğim şey asıl problem mi, yoksa problemin yarattığı bir yan etki mi?
- [ ] Kanıtlar (log, metrik, aktif sorgular, bellek dökümü) yeniden başlatma öncesi korundu mu?
- [ ] Bu problem hiç çözülmezse 3 ay sonra ne değişir? (Öncelik testi)
- [ ] Çözüm için hangi varsayımları sorgulamadan doğru kabul ediyorum?
- [ ] Ürettiğim çözüm yeni ve daha karmaşık problemler doğuruyor mu?

---

## Okuma Listesi ve Referanslar

- *Hızlı ve Yavaş Düşünme (Thinking, Fast and Slow)* — Daniel Kahneman
- *Amaç (The Goal)* — Eliyahu M. Goldratt *(Kısıtlar Teorisi)*
- *Süper Düşünme (Super Thinking)* — Gabriel Weinberg & Lauren McCann
- *Nasıl Çözmeli? (How to Solve It)* — George Pólya
- *Site Reliability Engineering (Postmortem & Olay Yönetimi Bölümleri)* — Google SRE

---

## Katkıda Bulunma ve Lisans

Yeni vaka analizleri, zihinsel model rehberleri veya CLI iyileştirmeleri için [Katkıda Bulunma Rehberi](CONTRIBUTING.md)'ni inceleyebilirsiniz.

Bu depo [MIT Lisansı](LICENSE) ile lisanslanmıştır.
