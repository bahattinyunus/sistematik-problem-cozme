# Cynefin Karar Çerçevesi

Dave Snowden tarafından geliştirilen **Cynefin Çerçevesi**, tüm problemlere aynı yöntemi uygulamak yerine; içinde bulunduğunuz **belirsizlik ve nedensellik alanını** teşhis edip karar tarzınızı ona göre seçmenizi sağlar.

> Karmaşık (Complex) bir probleme "en iyi pratik" (Best Practice) dayatmak; veya Kaotik (Chaotic) bir krizde haftalarca kök neden raporu beklemek felaketle sonuçlanır.

---

## Cynefin'in 5 Alanı

```text
+-----------------------------------+-----------------------------------+
|  KARMAŞIK (Complex)               |  ÇETREFİLLİ (Complicated)         |
|  - Neden-sonuç sadece geriye      |  - Neden-sonuç uzmanlık/analiz    |
|    bakınca anlaşılır              |    ile önceden bulunabilir        |
|  - Strateji: DENEY YAP -> ALGI -> |  - Strateji: ALGI -> ANALİZ ->    |
|    YANIT VER (Probe-Sense-Respond)|    YANIT VER (Sense-Analyze-Resp) |
|  - Pratik: Ortaya Çıkan (Emergent)|  - Pratik: İyi Pratikler (Good)   |
+-----------------------------------+-----------------------------------+
|  KAOTİK (Chaotic)                 |  AÇIK / BASİT (Clear)             |
|  - Neden-sonuç ilişkisi yok/kopuk |  - Neden-sonuç herkesçe aşikâr    |
|  - Strateji: HAREKET ET -> ALGI ->|  - Strateji: ALGI -> SINIFLA ->   |
|    YANIT VER (Act-Sense-Respond)  |    YANIT VER (Sense-Categorize-R) |
|  - Pratik: Yeni / Acil (Novel)    |  - Pratik: En İyi Pratik (Best)   |
+-----------------------------------+-----------------------------------+
                    Merkez: KARMAŞA / BELİRSİZ (Confused)
         "Hangi alanda olduğumuzu bilmiyoruz — önce ayrıştır!"
```

---

## Alana Göre Yöntem ve Araç Eşlemesi

| Cynefin Alanı | Ne Zaman Buradayız? | Mühendislik / Yönetim Örneği | Kullanılacak Depo Araçları |
| :--- | :--- | :--- | :--- |
| **Açık (Clear)** | Tekrarlayan, kuralları net durumlar | Süresi dolan TLS sertifikası yenileme, standart parola sıfırlama | Runbook, otomasyon, kontrol listesi |
| **Çetrefilli (Complicated)** | Doğru cevap var ama uzman analizi gerekir | Veritabanı sorgu yavaşlaması, altyapı seçimi, sensör kalibrasyonu | [5 Neden](../01-kok-neden-analizi/5-neden-analizi.md), [FTA](../01-kok-neden-analizi/hata-agaci-analizi-fta.md), [Ağırlıklı Karar Matrisi](../03-karar-matrisleri/agirlikli-karar-matrisi.md) |
| **Karmaşık (Complex)** | Bilinmeyen bilinmeyenler var; tahmin tutmaz | Yeni pazar/ürün davranışı, büyüyen ekip dinamiği, AI ajan davranışı | [Hızlı Prototip](../README.md#5-aşamalı-problem-çözme-döngüsü), A/B deneyi, [Pre-Mortem](../02-zihinsel-modeller/tersine-muhendislik-inversion.md) |
| **Kaotik (Chaotic)** | Sistem yanıyor; analiz için zaman yok | Aktif SEV-1 kesintisi, devam eden siber saldırı, veri kaybı anı | [4 Fazlı Kriz Kontrol Listesi](../03-karar-matrisleri/kriz-ani-kontrol-listesi.md) (Önce kanamayı durdur!) |
| **Karmaşa (Confused)** | Ekip hangi alanda olduğu konusunda anlaşamıyor | Herkesin kendi çözümünü bastırdığı kriz toplantısı | `spc_cli.py triage`, problemi parçalayıp alt parçaları 4 alana dağıtmak |

---

## "Uçurum" Uyarısı: Açık'tan Kaotik'e Düşüş

En tehlikeli geçiş **Açık (Clear)** alandan **Kaotik (Chaotic)** alana düşmektir. *"Bu işi hep böyle yapıyoruz, kesin bir şey olmaz"* rehavetiyle izleme ve kontroller gevşetildiğinde sistem bir anda kontrolsüz kaosa yuvarlanır. Bu nedenle Açık alandaki süreçlerde bile periyodik [Kriz Tatbikatları](kriz-tatbikati-ve-kaos-muhendisligi.md) yapılmalıdır.
