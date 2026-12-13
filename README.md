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
- [Problem Türüne Göre Hızlı Yönlendirme Haritası](#problem-türüne-göre-hızlı-yönlendirme-haritası)
- [Zihinsel Modeller ve Analiz Araçları](#zihinsel-modeller-ve-analiz-araçları)
- [Karar Matrisleri ve Yönetişim Çerçeveleri](#karar-matrisleri-ve-yönetişim-çerçeveleri)
- [Sık Yapılan 7 Problem Çözme Hatası ve Panzehirleri](#sık-yapılan-7-problem-çözme-hatası-ve-panzehirleri)
- [Depo Yapısı ve Eksiksiz Bilgi Tabanı](#depo-yapısı-ve-eksiksiz-bilgi-tabanı)
- [İnteraktif Web Çalışma Masası](#interaktif-web-çalışma-masası)
- [Hızlı Başlangıç ve Python CLI Araç Seti](#hızlı-başlangıç-ve-python-cli-araç-seti)
- [Kriz Anı Kontrol Listesi](#kriz-anı-kontrol-listesi)
- [30 Günlük Sistematik Problem Çözme Yol Haritası](#30-günlük-sistematik-problem-çözme-yol-haritası)
- [15 Dakikalık Ekip Problem Çözme Oturumu Protokolü](#15-dakikalık-ekip-problem-çözme-oturumu-protokolü)
- [Okuma Listesi ve Referanslar](#okuma-listesi-ve-referanslar)
- [Sıkça Sorulan Sorular](#sıkça-sorulan-sorular)
- [Katkıda Bulunma ve Lisans](#katkıda-bulunma-ve-lisans)

---

## Vizyon ve Temel Felsefe

İnsan zihni kriz ve belirsizlik anlarında panikle ilk aklına gelen yüzeysel çözüme sarılma eğilimindedir. Bu refleks, çoğunlukla asıl hastalığı iyileştirmek yerine yalnızca semptomları bastırır ve problemin haftalar sonra daha büyük bir kriz olarak geri dönmesine yol açar.

Bu depo; **yazılım mimarisinde, otonom sistemlerde, veri/AI altyapılarında, organizasyon yönetiminde ve stratejik karar süreçlerinde** belirsizliği soğukkanlılıkla yönetme, kök nedene inme, kararları nesnel ölçütlere bağlama ve ölçeklenebilir sistemler inşa etme disiplinini pratik şablonlar, 7 uçtan uca vaka analizi, tarayıcı tabanlı bir çalışma masası ve sıfır bağımlılıklı bir Python CLI araç setiyle birleştirir.

### 6 Altın İlke

| İlke | Özlü İfade | Uygulamadaki Karşılığı |
| :--- | :--- | :--- |
| **1. Semptom değil Kök Neden** | Ateşi düşürmek enfeksiyonu iyileştirmez. | Pod yeniden başlatma veya hotfix sonrasında mutlaka sistemik önlem çıkar. |
| **2. Suçlamasız Sistem Yaklaşımı** | "İnsan hatası" bir kök neden değildir. | Kişiyi suçlamak yerine hataya izin veren süreç, test veya tasarım boşluğunu kapat. |
| **3. Geri Döndürülebilirlik (Tip 1 / Tip 2)** | Her karar aynı ağırlıkta değildir. | Geri dönüşü kolay kararları hızla dene; tek yönlü kapılarda MCDA, FMEA ve ADR kullan. |
| **4. Kanıt Önceliği (Yanlışlama)** | İlk hipotezine aşık olma. | Log/metrik topla; fikrini doğrulayan değil, çürütebilecek kanıtı önce ara. |
| **5. Asimetrik Risk Koruması** | Ortalama değil, kuyruk riski öldürür. | Tek hata noktalarını (SPOF) `VE` kapısı ve çok katmanlı savunmayla (İsviçre Peyniri) kapat. |
| **6. Kalıcı Otomasyon** | Aynı kriz ikinci kez yaşanıyorsa sistem hatasıdır. | Çözümü CI kalite kapısına, alarma, runbook'a veya GameDay tatbikatına dönüştür. |

---

## 5 Aşamalı Problem Çözme Döngüsü

![5 Aşamalı Problem Çözme Döngüsü](gorseller/5-asamali-dongu.jpg)

```mermaid
flowchart LR
    A["1. Tanımlama<br/>(Kök Neden & Çerçeve)"] --> B["2. Ayrıştırma<br/>(İlk İlkeler / ToC)"]
    B --> C["3. Hipotez<br/>(Karar Matrisi & EV)"]
    C --> D["4. Doğrulama<br/>(Hızlı Prototip & Test)"]
    D --> E["5. Standartlaştırma<br/>(Kalıcı Sistem & ADR)"]
    E -.->|"Yeni darboğaz / geri bildirim"| A
```

### Aşama Bazlı Uygulama Matrisi

| Aşama | Temel Amaç | Sorulacak Kritik Sorular | Üretilen Çıktı | Kaçınılacak Tuzak |
| :--- | :--- | :--- | :--- | :--- |
| **1. Tanımlama** | Sinyali gürültüden ayırmak | *"Asıl hedef ne, önündeki gerçek engel ne? Etki yarıçapı (blast radius) nedir?"* | Net problem cümlesi, zaman çizelgesi, metrik tabanı | Teşhis bitmeden sunucuları restart edip kanıtları silmek |
| **2. Ayrıştırma** | Varsayımları ve darboğazı sökmek | *"Fiziksel/mantıksal temel gerçekler ne? Tüm akışı yavaşlatan tek kısıt neresi?"* | Kök neden zinciri, darboğaz haritası, İlk İlkeler atomları | "Herkes böyle yapıyor" analojisine veya tek çizgi 5 Neden'e saplanmak |
| **3. Hipotez** | En az 3 alternatif tasarlayıp puanlamak | *"En az varsayımlı en sade yol hangisi? 6 ay sonraki ikinci derece etkisi ne?"* | Ağırlıklı Karar Matrisi, RICE/EV skoru, FMEA tablosu | Tek çözüme aşık olmak veya kriterleri favori seçeneğe göre uydurmak |
| **4. Doğrulama** | En düşük maliyetle sahada test etmek | *"Hipotezi 48 saatte gölge trafik / prototiple nasıl çürütebiliriz?"* | Ölçülmüş öncesi/sonrası kıyaslaması, canary sonucu | Aylarca mükemmeliyet bekleyip gerçek geri bildirimi geciktirmek |
| **5. Standartlaştırma** | Sorunun bir daha doğmasını engellemek | *"Bu sınıf hataları otomatik yakalayan kapı, alarm veya tatbikat kurduk mu?"* | CI testi, alarm eşiği, [ADR](05-sistem-dusuncesi-ve-oyun-kitaplari/mimari-karar-kaydi-adr.md), [Postmortem](01-kok-neden-analizi/postmortem-sablonu.md) | Sadece Slack'te "dikkatli olalım" deyip aksiyonsuz kapatmak |

---

## Problem Türüne Göre Hızlı Yönlendirme Haritası

Her sorun aynı belirsizlik düzeyinde değildir. [Cynefin Çerçevesi](05-sistem-dusuncesi-ve-oyun-kitaplari/cynefin-karar-cercevesi.md) ile problemin doğasını belirleyip doğru araca ve CLI komutuna saniyeler içinde ulaşabilirsiniz:

```mermaid
flowchart TD
    Q{"Problem şu an<br/>hangi durumda?"}
    Q -->|"Üretim yanıyor / Acil kriz (Kaotik)"| K["4 Fazlı Kriz Kontrol Listesi<br/>Önce kanamayı durdur & kanıtı koru"]
    Q -->|"Tekrarlayan arıza / Performans (Çetrefilli)"| C["5 Neden + Ishikawa + FTA<br/>Kısıtlar Teorisi ile darboğazı bul"]
    Q -->|"Yeni alan / Belirsiz davranış (Karmaşık)"| X["İlk İlkeler + Pre-Mortem + Hızlı Prototip<br/>Küçük güvenli deneylerle öğren"]
    Q -->|"Çok seçenekli zor karar (Tip 1)"| T["MCDA + EV + FMEA + ADR<br/>Ağırlıklı puanla ve kaydet"]
```

| Semptom / Durum | İlk Başvurulacak Doküman | Destekleyici CLI Komutu |
| :--- | :--- | :--- |
| Hangisinden başlayacağımı bilmiyorum | [Cynefin Karar Çerçevesi](05-sistem-dusuncesi-ve-oyun-kitaplari/cynefin-karar-cercevesi.md) | `spc_cli.py triage --tur teknik --aciliyet yuksek --geri-donus zor` |
| Üretim servisinde kesinti / gecikme krizi | [Kriz Anı Kontrol Listesi](03-karar-matrisleri/kriz-ani-kontrol-listesi.md) + [Postmortem](01-kok-neden-analizi/postmortem-sablonu.md) | `spc_cli.py sablon postmortem --baslik "..."` |
| Aynı arıza ve uyarılar sürekli tekrar ediyor | [5 Neden](01-kok-neden-analizi/5-neden-analizi.md) + [Pareto & ToC](02-zihinsel-modeller/pareto-ve-kisitlar-teorisi.md) | `spc_cli.py pareto araclar/ornekler/pareto_ornegi.json` |
| Güvenlik-kritik sistem veya tek hata noktası riski | [Hata Ağacı (FTA)](01-kok-neden-analizi/hata-agaci-analizi-fta.md) + [İsviçre Peyniri](01-kok-neden-analizi/isvicre-peyniri-modeli.md) | `spc_cli.py fta araclar/ornekler/fta_ornegi.json` |
| Alarmların çoğu sahte çıkıyor veya veri belirsiz | [Bayesci Güncelleme & EV](02-zihinsel-modeller/bayesci-guncelleme-ve-olasiksal-dusunme.md) | `spc_cli.py bayes --oncelik 0.01 --duyarlilik 0.95 --yanlis-pozitif 0.05` |
| Mimari / teknoloji / tedarikçi seçimi | [Ağırlıklı Karar Matrisi](03-karar-matrisleri/agirlikli-karar-matrisi.md) + [ADR](05-sistem-dusuncesi-ve-oyun-kitaplari/mimari-karar-kaydi-adr.md) | `spc_cli.py karar araclar/ornekler/karar_ornegi.json` |
| Ekip büyüdükçe teslimat yavaşlıyor | [Kısıtlar Teorisi](02-zihinsel-modeller/pareto-ve-kisitlar-teorisi.md) + [Sistem Düşüncesi](05-sistem-dusuncesi-ve-oyun-kitaplari/sistem-dusuncesi-ve-donguler.md) | `spc_cli.py rice araclar/ornekler/rice_ornegi.json` |

---

## Zihinsel Modeller ve Analiz Araçları

| Metodoloji | Ne Zaman Kullanılır? | Temel Mekanizma | Rehber |
| :--- | :--- | :--- | :--- |
| **5 Neden (5 Whys)** | Tekrarlayan operasyonel veya teknik hatalarda | Yüzeydeki sorundan başlayıp kanıta dayalı biçimde *"Neden?"* sorusunu derinleştirerek sistemik kök kusura inmek | [5 Neden Analizi](01-kok-neden-analizi/5-neden-analizi.md) |
| **Balık Kılçığı (Ishikawa)** | Çok disiplinli ve çok katmanlı sorunlarda | Nedenleri İnsan, Süreç, Teknoloji, Veri, Altyapı ve Dış Etkenler (`6K`/`6M`) ekseninde taramak | [Balık Kılçığı](01-kok-neden-analizi/balik-kilcigi-ishikawa.md) |
| **Hata Ağacı Analizi (FTA)** | Güvenlik-kritik, otonom ve dağıtık sistemlerde | `VE` / `VEYA` mantık kapılarıyla tepe olay olasılığını ve tek hata noktalarını (SPOF) modellemek | [Hata Ağacı (FTA)](01-kok-neden-analizi/hata-agaci-analizi-fta.md) |
| **İsviçre Peyniri Modeli** | Savunma katmanlarının aynı anda aşıldığı kazalarda | Aktif hatalar ile sistemdeki gizli koşulları katman bazında ayrıştırıp çok katmanlı savunma kurmak | [İsviçre Peyniri Modeli](01-kok-neden-analizi/isvicre-peyniri-modeli.md) |
| **İlk İlkeler (First Principles)** | Mevcut kalıplar çok pahalı veya yavaş kaldığında | Analojileri yıkıp fiziksel/mantıksal atomlara inerek çözümü sıfırdan inşa etmek | [İlk İlkeler](02-zihinsel-modeller/ilk-ilkeler-first-principles.md) |
| **Kısıtlar Teorisi (ToC) & Pareto** | Süreçler yavaşladığında veya tıkanıklık oluştuğunda | Sistemin tamamını yavaşlatan tek darboğazı bulup tüm kaynağı oraya odaklamak (`80/20`) | [Pareto & ToC](02-zihinsel-modeller/pareto-ve-kisitlar-teorisi.md) |
| **Tersine Mühendislik (Inversion)** | Başarıya giden yol belirsiz ve riskli olduğunda | *"Bu projeyi kesin olarak nasıl batırırım?"* diye sorup Pre-Mortem ile o yolları kapatmak | [Inversion & Pre-Mortem](02-zihinsel-modeller/tersine-muhendislik-inversion.md) |
| **Ockham & Hanlon Usturaları** | Birden fazla açıklama yarıştığında veya ekip içi gerilimde | En az varsayıma dayanan en sade hipotezi öncelemek; ihmali kötü niyete yormamak | [Usturalar Rehberi](02-zihinsel-modeller/ockhamin-usturasi-ve-hanlon.md) |
| **İkinci Derece Düşünme & Fermi** | Stratejik kararlarda ve eksik veriyle kapasite hesabında | *"6 ay sonra ne olur?"* etkisini izlemek ve alt-üst sınır geometrik ortalamasıyla mertebe tahmini yapmak | [İkinci Derece & Fermi](02-zihinsel-modeller/ikinci-dereceden-dusunme-ve-fermi.md) |
| **Bayesci Güncelleme & EV** | Sahte alarmlar veya belirsiz asimetrik bahislerde | Taban oranını (Base Rate) hesaba katarak sonsal olasılık ve Beklenen Değer hesaplamak | [Bayesci Düşünme & EV](02-zihinsel-modeller/bayesci-guncelleme-ve-olasiksal-dusunme.md) |
| **Sistem Düşüncesi & Cynefin** | Çözümlerin yeni sorunlar doğurduğu karmaşık sistemlerde | Güçlendirici/dengeleyici döngüleri, gecikmeleri ve yüksek kaldıraç noktalarını yönetmek | [Sistem Düşüncesi](05-sistem-dusuncesi-ve-oyun-kitaplari/sistem-dusuncesi-ve-donguler.md) |

---

## Karar Matrisleri ve Yönetişim Çerçeveleri

Doğru analiz, net bir karar ve sorumluluk mekanizmasıyla birleşmezse uygulamaya geçmez. [`03-karar-matrisleri/`](03-karar-matrisleri/README.md) ve [`05-sistem-dusuncesi-ve-oyun-kitaplari/`](05-sistem-dusuncesi-ve-oyun-kitaplari/README.md) altında yer alan karar araçları:

- **Günlük Triyaj:** [Eisenhower Matrisi](03-karar-matrisleri/eisenhower-matrisi.md) ile acil gürültüyü stratejik kök neden önleme işlerinden ayırın.
- **Backlog & Özellik Sıralama:** [Etki/Efor ve RICE Skorlaması](03-karar-matrisleri/etki-efor-matrisi.md) ile Quick Wins ve Büyük Projeleri nesnelleştirin.
- **Tip 1 Mimari Seçim:** [Ağırlıklı Karar Matrisi (MCDA)](03-karar-matrisleri/agirlikli-karar-matrisi.md) + `%5` hassasiyet kontrolü yapın ve sonucu [ADR](05-sistem-dusuncesi-ve-oyun-kitaplari/mimari-karar-kaydi-adr.md) ile kayıt altına alın.
- **Önleyici Risk Yönetimi:** [5×5 Matris & FMEA (RPN)](03-karar-matrisleri/risk-analizi-ve-fmea.md) ile özellikle *Tespit Zorluğu (`T`)* yüksek sessiz arızaları yakalayın.
- **Sorumluluk Netliği:** [RACI ve RAPID Matrisleri](03-karar-matrisleri/raci-ve-rapidi-sorumluluk-matrisi.md) ile her satırda tek bir nihai karar sahibi (`A` / `D`) tanımlayın.

---

## Sık Yapılan 7 Problem Çözme Hatası ve Panzehirleri

| Anti-Desen (Hata) | Belirtisi | Sistematik Panzehir |
| :--- | :--- | :--- |
| **1. Yerel Optimizasyon** | Darboğaz dışındaki adımları hızlandırıp toplam gecikmeyi büyütmek | [Kısıtlar Teorisi (ToC)](02-zihinsel-modeller/pareto-ve-kisitlar-teorisi.md) — Önce kısıtı bul, önceki adımlara WIP limiti koy. |
| **2. "İnsan Hatası" ile Kapanış** | Postmortem'in *"geliştirici unuttu"* cümlesiyle bitmesi | [5 Neden](01-kok-neden-analizi/5-neden-analizi.md) & [İsviçre Peyniri](01-kok-neden-analizi/isvicre-peyniri-modeli.md) — Hataya izin veren kapıyı kapat. |
| **3. Semptomlara Kayma** | Her gece restart/hotfix yapıp asıl bellek sızıntısını ertelemek | [Sistem Düşüncesi](05-sistem-dusuncesi-ve-oyun-kitaplari/sistem-dusuncesi-ve-donguler.md) — Kalıcı çözüm için dokunulmaz kapasite bütçesi ayır. |
| **4. Doğrulama Önyargısı** | İlk şüpheyi destekleyen logu görünce araştırmayı kesmek | [Bilişsel Önyargılar Rehberi](02-zihinsel-modeller/bilissel-onyargilar-rehberi.md) — Yanlışlama testi yap, ikinci tetikleyiciyi ara (Hickam). |
| **5. Taban Oranı Körlüğü** | Düşük olasılıklı olayda sahte-pozitif alarmlara boğulmak | [Bayesci Güncelleme](02-zihinsel-modeller/bayesci-guncelleme-ve-olasiksal-dusunme.md) — `P(H|E)` hesapla, gürültülü alarmları kalibre et. |
| **6. Tip 1 / Tip 2 Karışıklığı** | Küçük bir ayarı haftalarca tartışmak veya veritabanı seçimini aceleye getirmek | [Tip 1 vs Tip 2 Çerçevesi](03-karar-matrisleri/README.md) — Geri dönüş maliyetine göre süreç hızı seç. |
| **7. Test Edilmemiş Yedeklilik** | *"Yedek sunucumuz var"* deyip hiç kesinti tatbikatı yapmamak | [GameDay & Kaos Mühendisliği](05-sistem-dusuncesi-ve-oyun-kitaplari/kriz-tatbikati-ve-kaos-muhendisligi.md) — Kontrollü arıza enjeksiyonuyla doğrula. |

---

## Depo Yapısı ve Eksiksiz Bilgi Tabanı

```text
sistematik-problem-cozme/
├── 01-kok-neden-analizi/                  # 5 Whys, Ishikawa, FTA, İsviçre Peyniri ve Blameless Postmortem
├── 02-zihinsel-modeller/                  # First Principles, Inversion, ToC & Pareto, Usturalar, Fermi, Bayes & EV, Önyargılar
├── 03-karar-matrisleri/                   # Eisenhower, Etki/Efor & RICE, MCDA, FMEA, RACI/RAPID ve Kriz Listesi
├── 04-vaka-analizleri/                    # 7 adet uçtan uca gerçekçi mühendislik, robotik, veri ve ürün vakası
├── 05-sistem-dusuncesi-ve-oyun-kitaplari/ # Sistem Döngüleri, Cynefin, Mimari Karar Kaydı (ADR) ve GameDay/Kaos
├── araclar/                               # Sıfır bağımlılıklı Python CLI (11 alt komut, --json, örnekler ve testler)
├── docs/                                  # Kurulumsuz interaktif web çalışma masası (GitHub Pages uyumlu HTML/JS)
├── gorseller/                             # Banana ile üretilen README kapak ve 5 aşamalı süreç döngüsü görselleri
├── CONTRIBUTING.md                        # Katkı kuralları, UTF-8 standartları ve CI doğrulama rehberi
└── LICENSE                                # MIT Lisansı
```

### Tüm Modüller ve Vaka Endeksi

- **01 · Kök Neden Analizi ([`01-kok-neden-analizi/`](01-kok-neden-analizi/README.md)):**
  [5 Neden Analizi](01-kok-neden-analizi/5-neden-analizi.md) · [Balık Kılçığı (Ishikawa)](01-kok-neden-analizi/balik-kilcigi-ishikawa.md) · [Hata Ağacı Analizi (FTA)](01-kok-neden-analizi/hata-agaci-analizi-fta.md) · [İsviçre Peyniri Modeli](01-kok-neden-analizi/isvicre-peyniri-modeli.md) · [Suçlamasız Postmortem Şablonu](01-kok-neden-analizi/postmortem-sablonu.md)
- **02 · Zihinsel Modeller ([`02-zihinsel-modeller/`](02-zihinsel-modeller/README.md)):**
  [İlk İlkeler](02-zihinsel-modeller/ilk-ilkeler-first-principles.md) · [Inversion & Pre-Mortem](02-zihinsel-modeller/tersine-muhendislik-inversion.md) · [Pareto & Kısıtlar Teorisi](02-zihinsel-modeller/pareto-ve-kisitlar-teorisi.md) · [Ockham & Hanlon Usturaları](02-zihinsel-modeller/ockhamin-usturasi-ve-hanlon.md) · [İkinci Derece & Fermi](02-zihinsel-modeller/ikinci-dereceden-dusunme-ve-fermi.md) · [Bayesci Güncelleme & EV](02-zihinsel-modeller/bayesci-guncelleme-ve-olasiksal-dusunme.md) · [Bilişsel Önyargılar](02-zihinsel-modeller/bilissel-onyargilar-rehberi.md)
- **03 · Karar Matrisleri ([`03-karar-matrisleri/`](03-karar-matrisleri/README.md)):**
  [Eisenhower](03-karar-matrisleri/eisenhower-matrisi.md) · [Etki/Efor & RICE](03-karar-matrisleri/etki-efor-matrisi.md) · [Ağırlıklı Karar Matrisi](03-karar-matrisleri/agirlikli-karar-matrisi.md) · [Risk Analizi & FMEA](03-karar-matrisleri/risk-analizi-ve-fmea.md) · [RACI & RAPID](03-karar-matrisleri/raci-ve-rapidi-sorumluluk-matrisi.md) · [4 Fazlı Kriz Kontrol Listesi](03-karar-matrisleri/kriz-ani-kontrol-listesi.md)
- **04 · Vaka Analizleri ([`04-vaka-analizleri/`](04-vaka-analizleri/README.md)):**
  - [Vaka 01: Yüksek Trafikte Dağıtık Sistem Gecikme Krizi](04-vaka-analizleri/vaka-01-dagitik-sistem-gecikme-krizi.md) *(5 Neden, ToC, MCDA)*
  - [Vaka 02: Otonom Mobil Robotta (AMR) Sensör Sapması ve Acil Duruş](04-vaka-analizleri/vaka-02-otonom-sistem-sensor-sapmasi.md) *(İlk İlkeler, Ishikawa, FTA)*
  - [Vaka 03: Büyüyen Mühendislik Ekibinde Teslimat Darboğazı](04-vaka-analizleri/vaka-03-organizasyonel-teslimat-darbogazi.md) *(ToC, İkinci Derece, RICE)*
  - [Vaka 04: Uyarı Yorgunluğu (Alert Fatigue) ve Güvenlik Olayının Gözden Kaçması](04-vaka-analizleri/vaka-04-guvenlik-ve-erisim-krizi.md) *(Pareto, FTA, FMEA, Inversion)*
  - [Vaka 05: Bulut ve Yapay Zekâ Altyapısında 4 Kat Maliyet Patlaması](04-vaka-analizleri/vaka-05-maliyet-patlamasi-ve-ilk-ilkeler.md) *(İlk İlkeler, Fermi, Pareto, RICE)*
  - [Vaka 06: Veri Hattında Sessiz Bozulma ve Haftalar Sonra Fark Edilen Yanlış Raporlar](04-vaka-analizleri/vaka-06-veri-borcu-ve-sessiz-bozulma.md) *(İsviçre Peyniri, FMEA, Bayes)*
  - [Vaka 07: B2B Üründe Kapsam Kayması ve Teknik Borç Kilitlenmesi](04-vaka-analizleri/vaka-07-urun-kapsam-kaymasi-ve-teknik-borc.md) *(Cynefin, Sistem Düşüncesi, ADR, RACI)*
  - [Yeni Vaka Şablonu](04-vaka-analizleri/vaka-sablonu.md)
- **05 · Sistem Düşüncesi ve Oyun Kitapları ([`05-sistem-dusuncesi-ve-oyun-kitaplari/`](05-sistem-dusuncesi-ve-oyun-kitaplari/README.md)):**
  [Sistem Düşüncesi & Döngüler](05-sistem-dusuncesi-ve-oyun-kitaplari/sistem-dusuncesi-ve-donguler.md) · [Cynefin Karar Çerçevesi](05-sistem-dusuncesi-ve-oyun-kitaplari/cynefin-karar-cercevesi.md) · [Mimari Karar Kaydı (ADR)](05-sistem-dusuncesi-ve-oyun-kitaplari/mimari-karar-kaydi-adr.md) · [Kriz Tatbikatı (GameDay) & Kaos](05-sistem-dusuncesi-ve-oyun-kitaplari/kriz-tatbikati-ve-kaos-muhendisligi.md)

---

## İnteraktif Web Çalışma Masası

Terminal veya Python çalıştırmadan doğrudan tarayıcıda hesaplama yapmak için [`docs/index.html`](docs/index.html) dosyasını açabilir ya da [GitHub Pages rehberi](docs/README.md) üzerinden ekibinizle paylaşabilirsiniz:

- **Sekme 1 — Ağırlıklı Karar Matrisi:** Dinamik kriter/seçenek düzenleme, otomatik ağırlık normalizasyonu, `%5` hassasiyet uyarısı ve tek tıkla Markdown kopyalama.
- **Sekme 2 — RICE Önceliklendirici:** Anlık sıralama ve Markdown tablo dışa aktarımı.
- **Sekme 3 — FMEA Risk (RPN):** `Kritik / Yüksek / Orta / Düşük` renkli rozetler ve `Şiddet >= 9` uyarısı.
- **Sekme 4 — Fermi & Kriz Kontrol Listesi:** Geometrik ortalama tahmini + tarayıcı `localStorage` kalıcılıklı 4 Fazlı Kriz Listesi.

---

## Hızlı Başlangıç ve Python CLI Araç Seti

Depo herhangi bir `pip` paketi gerektirmeyen (yalnızca Python 3 standart kütüphanesi) [`araclar/spc_cli.py`](araclar/spc_cli.py) aracını içerir. Tüm parametreler için [Araçlar Kılavuzuna](araclar/README.md) bakabilirsiniz.

```bash
# 1. Problem profiline göre metodoloji paketi öner (triage)
python araclar/spc_cli.py triage --tur teknik --aciliyet yuksek --geri-donus zor

# 2. Ağırlıklı karar matrisi hesapla (Markdown veya --json)
python araclar/spc_cli.py karar araclar/ornekler/karar_ornegi.json
python araclar/spc_cli.py karar araclar/ornekler/karar_ornegi.json --json

# 3. RICE, FMEA, FTA ve Pareto analizleri
python araclar/spc_cli.py rice araclar/ornekler/rice_ornegi.json
python araclar/spc_cli.py fmea araclar/ornekler/fmea_ornegi.json
python araclar/spc_cli.py fta araclar/ornekler/fta_ornegi.json
python araclar/spc_cli.py pareto araclar/ornekler/pareto_ornegi.json

# 4. Olasılık ve büyüklük hesapları (Bayes, Beklenen Değer, Fermi)
python araclar/spc_cli.py bayes --oncelik 0.01 --duyarlilik 0.95 --yanlis-pozitif 0.05
python araclar/spc_cli.py ev araclar/ornekler/ev_ornegi.json
python araclar/spc_cli.py fermi --carpanlar "Kullanici:10000:50000,GunlukIstek:5:20,BoyutKB:2:10"

# 5. Tarih damgalı analiz/karar şablonu üret (5-neden, postmortem, vaka, pre-mortem, adr, gameday)
python araclar/spc_cli.py sablon adr --baslik "Olay Akışı Altyapısı Seçimi"
python araclar/spc_cli.py sablon gameday --baslik "Ödeme API Gecikme Tatbikatı"

# 6. Depo UTF-8 bütünlüğünü, linkleri ve birim testlerini doğrula
python araclar/spc_cli.py dogrula
python -m unittest discover -s araclar/tests -v
```

### Örnek CLI Çıktısı (`karar_ornegi.json`)

```markdown
## Mesaj Kuyruğu ve Olay Akışı Altyapısı Seçimi

| Sıra | Seçenek | Ağırlıklı Skor |
| :---: | :--- | :---: |
| 1 | RabbitMQ | 3.95 |
| 2 | PostgreSQL Tabanlı Kuyruk (SKIP LOCKED) | 3.65 |
| 3 | Kafka / Redpanda | 3.45 |

**1. ile 2. Seçenek Arasındaki Fark:** `0.30` puan (`%7.59`)
```

---

## Kriz Anı Kontrol Listesi

> Genişletilmiş 4 fazlı zaman sıralı protokol için: [Kriz Anı Kontrol Listesi](03-karar-matrisleri/kriz-ani-kontrol-listesi.md)

- [ ] **Olay Yöneticisi (IC):** Tek bir koordinatör atandı mı, paralel rastgele müdahale durduruldu mu?
- [ ] **Semptom vs Asıl Problem:** Şu an tepki verdiğim şey asıl problem mi, yoksa problemin yarattığı bir yan etki mi?
- [ ] **Kanıt Koruma:** Sunucuları yeniden başlatmadan önce log, metrik, aktif sorgular ve bellek dökümü alındı mı?
- [ ] **Öncelik Testi:** Bu problem hiç çözülmezse 3 saat / 3 ay sonra ne değişir?
- [ ] **Varsayım Kontrolü:** Çözüm için hangi varsayımları sorgulamadan doğru kabul ediyorum?
- [ ] **İkinci Derece Kontrolü:** Ürettiğim çözüm yeni ve daha karmaşık problemler (örn. *thundering herd*, *retry storm*) doğuruyor mu?

---

## 30 Günlük Sistematik Problem Çözme Yol Haritası

| Hafta | Odak | Pratik Görev | Kullanılacak Depo Çıktısı |
| :---: | :--- | :--- | :--- |
| **1. Hafta** | Gözlem & Teşhis | Son 30 günde yaşadığınız tekrarlayan 1 sorunu seçip kanıta dayalı analiz yazın. | [5 Neden](01-kok-neden-analizi/5-neden-analizi.md) veya [Ishikawa](01-kok-neden-analizi/balik-kilcigi-ishikawa.md) |
| **2. Hafta** | Darboğaz & İlk İlkeler | Ekip/sistem akışındaki en uzun bekleme kuyruğunu ölçün ve mevcut varsayımları sökün. | [Pareto & ToC](02-zihinsel-modeller/pareto-ve-kisitlar-teorisi.md) + `spc_cli.py pareto` |
| **3. Hafta** | Nesnel Karar & Risk | Önünüzdeki 1 mimari veya ürün kararını 3 seçenekli puanlayın ve riskini ölçün. | [MCDA](03-karar-matrisleri/agirlikli-karar-matrisi.md) + [ADR](05-sistem-dusuncesi-ve-oyun-kitaplari/mimari-karar-kaydi-adr.md) + `spc_cli.py karar` |
| **4. Hafta** | Dayanıklılık & Tatbikat | Kritik akışlardan biri için kontrollü bir tatbikat veya Pre-Mortem oturumu yapın. | [Pre-Mortem](02-zihinsel-modeller/tersine-muhendislik-inversion.md) + [GameDay](05-sistem-dusuncesi-ve-oyun-kitaplari/kriz-tatbikati-ve-kaos-muhendisligi.md) |

---

## 15 Dakikalık Ekip Problem Çözme Oturumu Protokolü

Ekip toplantılarında bitmeyen tartışmaları somut karara çevirmek için 15 dakikalık zaman kutulu (time-boxed) akışı izleyin:

| Süre | Adım | Kim / Nasıl? | Çıktı |
| :---: | :--- | :--- | :--- |
| **0–3. dk** | **Sessiz Çerçeveleme** | Herkes konuşmadan önce gerçek hedefi ve gözlenen semptomu yazar. | Tek cümlelik net problem tanımı |
| **3–7. dk** | **Kısıt ve Kök Neden** | `spc_cli.py triage` veya [Balık Kılçığı](01-kok-neden-analizi/balik-kilcigi-ishikawa.md) ile en olası 2 neden kanıta bağlanır. | Doğrulanacak hipotez ve darboğaz |
| **7–11. dk** | **3 Alternatif & Puan** | Yalnızca *"yapalım mı?"* yerine 3 farklı seçenek [MCDA](03-karar-matrisleri/agirlikli-karar-matrisi.md) veya [RICE](03-karar-matrisleri/etki-efor-matrisi.md) ile puanlanır. | Kazanan seçenek ve ikinci derece risk |
| **11–15. dk** | **DRI ve Deney** | [RACI](03-karar-matrisleri/raci-ve-rapidi-sorumluluk-matrisi.md) tek sorumlusu (`A/D`), 48 saatlik ilk deney ve geri alma eşiği yazılır. | Sorumlu, tarih ve ölçülebilir doğrulama |

> **Toplantı Kuralı:** Veri veya kanıt olmadan yapılan *"bence"* tartışmaları **48 saatlik küçük bir doğrulama deneyine** çevrilerek oturum zamanında kapatılır.

---

## Okuma Listesi ve Referanslar

- **Bilişsel Bilim ve Karar Alma:**
  - *Hızlı ve Yavaş Düşünme (Thinking, Fast and Slow)* — Daniel Kahneman
  - *Süper Düşünme (Super Thinking)* — Gabriel Weinberg & Lauren McCann
  - *Nasıl Çözmeli? (How to Solve It)* — George Pólya
- **Sistem Düşüncesi ve Operasyon:**
  - *Sistem Düşüncesi (Thinking in Systems)* — Donella H. Meadows
  - *Amaç (The Goal)* — Eliyahu M. Goldratt *(Kısıtlar Teorisi)*
  - *Beşinci Disiplin (The Fifth Discipline)* — Peter Senge
- **Kök Neden, Güvenilirlik ve Olasılık:**
  - *Site Reliability Engineering (Postmortem & Olay Yönetimi)* — Google SRE
  - *Human Error* — James Reason *(İsviçre Peyniri Modeli)*
  - *Gürültü (Noise)* — Daniel Kahneman, Olivier Sibony, Cass R. Sunstein

---

## Sıkça Sorulan Sorular

<details>
<summary><strong>1. Kriz anında tüm bu çerçeveleri uygulayacak zaman yoksa ne yapmalıyım?</strong></summary>

Kriz anı [Cynefin](05-sistem-dusuncesi-ve-oyun-kitaplari/cynefin-karar-cercevesi.md) açısından **Kaotik** alandır; orada ağırlıklı matris doldurulmaz. Doğrudan [Kriz Anı Kontrol Listesi](03-karar-matrisleri/kriz-ani-kontrol-listesi.md) ile kanamayı durdurup kanıtları koruyun; analiz ve kalıcı önlem kısmını kriz söndükten sonraki 48 saat içinde [Postmortem](01-kok-neden-analizi/postmortem-sablonu.md) aşamasında yapın.
</details>

<details>
<summary><strong>2. CLI aracını kullanmak için ekstra bir kütüphane kurmam gerekiyor mu?</strong></summary>

Hayır. [`araclar/spc_cli.py`](araclar/spc_cli.py) yalnızca Python 3 standart kütüphanesini kullanır (`pip install` gerektirmez). Tarayıcı arayüzü [`docs/index.html`](docs/index.html) de tamamen dış bağımlılıksızdır.
</details>

<details>
<summary><strong>3. Depoya kendi vaka analizimi nasıl ekleyebilirim?</strong></summary>

`python araclar/spc_cli.py sablon vaka --baslik "Vaka 08: ..."` komutuyla şablon oluşturup [04-vaka-analizleri/](04-vaka-analizleri/README.md) altına ekleyin ve Pull Request öncesi `python araclar/spc_cli.py dogrula` ile testleri çalıştırın. Ayrıntılar için [Katkıda Bulunma Rehberi](CONTRIBUTING.md)'ne bakabilirsiniz.
</details>

---

## Katkıda Bulunma ve Lisans

Yeni vaka analizleri, zihinsel model rehberleri, karar çerçeveleri veya CLI iyileştirmeleri için [Katkıda Bulunma Rehberi](CONTRIBUTING.md)'ni inceleyebilirsiniz. Her Pull Request otomatik olarak [GitHub Actions CI](.github/workflows/ci.yml) üzerinden UTF-8, kırık link ve birim test kontrollerinden geçer.

Bu depo [MIT Lisansı](LICENSE) ile lisanslanmıştır.

---

<!-- ARAT-DYNAMICS-BRAND -->
<div align="center">

<h3>Sistematik Problem Çözme (sistematik-problem-cozme) — SİSTEM TASARIMI</h3>

<p>
  <i>Disiplinler arası sistem düşüncesi ve ileri teknoloji odağında geliştirilen proje.</i>
</p>

<p>
  <a href="https://github.com/ARAT-DYNAMICS">
    <img src="https://img.shields.io/badge/ARAT_DYNAMICS-ENGINEERING-0B1F3A?style=for-the-badge" alt="Arat Dynamics Engineering" />
  </a>
  <a href="https://github.com/bahattinyunus/sistematik-problem-cozme#readme">
    <img src="https://img.shields.io/badge/PROJECT%20FOCUS-S%C4%B0STEM%20TASARIMI-C8102E?style=for-the-badge" alt="PROJECT FOCUS: SİSTEM TASARIMI" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/OPEN_SOURCE-ARAT_DYNAMICS-1E293B?style=for-the-badge" alt="Open source by Arat Dynamics" />
  </a>
</p>

<p>
  <strong>Building What Comes Next</strong><br/>
  <sub>Tasarım &amp; Mühendislik: <a href="https://github.com/ARAT-DYNAMICS"><strong>Arat Dynamics</strong></a> &nbsp;·&nbsp; <a href="https://github.com/bahattinyunus"><strong>Bahattin Yunus ÇETİN</strong></a></sub>
</p>

<p>
  <sub><a href="https://github.com/bahattinyunus/sistematik-problem-cozme#readme">↑ Başa Dön</a></sub>
</p>

</div>
<!-- /ARAT-DYNAMICS-BRAND -->
