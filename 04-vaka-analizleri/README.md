# Vaka Analizleri

Teori kriz anında tek başına yetmez; zihinsel modeller ve analiz araçları gerçek senaryolar üzerinde uygulandığında kalıcı refleks haline gelir. Bu klasördeki her vaka, **[5 Aşamalı Problem Çözme Döngüsü](../README.md#5-aşamalı-problem-çözme-döngüsü)** boyunca uçtan uca işlenmiştir.

---

## Vaka Endeksi ve Kullanılan Metodolojiler

| Vaka | Alan | Kullanılan Yöntemler | Kök Neden Özeti | Dosya |
| :--- | :--- | :--- | :--- | :--- |
| **Vaka 01** | Dağıtık Yazılım Mimarisi | 5 Neden, Kısıtlar Teorisi, Ağırlıklı Karar Matrisi | Eksik `timeout` + bağlantı havuzu sızıntısı ve retry fırtınası | [Dağıtık Sistem Gecikme Krizi](vaka-01-dagitik-sistem-gecikme-krizi.md) |
| **Vaka 02** | Otonom Sistemler (AMR) | İlk İlkeler, Ishikawa, Hata Ağacı (FTA) | Tek sensörlü zaman damgası kayması ve senkronizasyon açığı | [Otonom Sistem Sensör Sapması](vaka-02-otonom-sistem-sensor-sapmasi.md) |
| **Vaka 03** | Organizasyon ve Teslimat | Kısıtlar Teorisi (ToC), İkinci Dereceden Düşünme, RICE | Sınırsız WIP ve kıdemli inceleme darboğazı | [Organizasyonel Teslimat Darboğazı](vaka-03-organizasyonel-teslimat-darbogazi.md) |
| **Vaka 04** | Güvenlik ve Gözlemlenebilirlik | Pareto, FTA, FMEA, Inversion | Uyarı yorgunluğu (Alert Fatigue) ve pasif koruma | [Güvenlik ve Uyarı Yorgunluğu Krizi](vaka-04-guvenlik-ve-erisim-krizi.md) |
| **Vaka 05** | Stratejik Mimari (FinOps) | İlk İlkeler, Pareto, Fermi, RICE | Her isteği GPU'ya gönderen maliyet patlaması | [Maliyet Patlaması ve İlk İlkeler](vaka-05-maliyet-patlamasi-ve-ilk-ilkeler.md) |
| **Vaka 06** | Veri Mühendisliği & ML | İsviçre Peyniri, FMEA, Bayesci Düşünme | Sessiz şema/birim kayması ve "yeşil ama bozuk" hat | [Veri Borcu ve Sessiz Bozulma](vaka-06-veri-borcu-ve-sessiz-bozulma.md) |
| **Vaka 07** | Ürün & Organizasyon | Cynefin, Sistem Düşüncesi, ADR, RACI, RICE | Kapsam kayması ve teknik borç kilitlenmesi | [Kapsam Kayması ve Teknik Borç](vaka-07-urun-kapsam-kaymasi-ve-teknik-borc.md) |

---

## Yeni Vaka Eklemek İçin

Kendi deneyiminizi veya incelediğiniz bir mühendislik olayını standart formatta belgelemek için [Vaka Şablonu](vaka-sablonu.md) dosyasını kullanabilir ya da CLI ile oluşturabilirsiniz:

```bash
python ../araclar/spc_cli.py sablon vaka --baslik "Vaka 04: Önbellek Çökmesi" --cikti vaka-04.md
```
