# Problem Çözmede Bilişsel Önyargılar ve Panzehirler Rehberi

En iyi teknik yöntemler bile, kararı veren insan zihni bilişsel önyargıların etkisi altındaysa yanlış sonuç üretir. Daniel Kahneman'ın *Sistem 1* (hızlı, sezgisel, duygusal) ve *Sistem 2* (yavaş, analitik, kasıtlı) ayrımında kriz anları bizi Sistem 1'e iter. Bu rehber, sistematik problem çözmeyi sabote eden temel önyargıları ve bunların somut panzehirlerini özetler.

---

## Kritik Önyargılar ve Mühendislik Panzehirleri

| Bilişsel Önyargı | Nasıl Ortaya Çıkar? | Kriz / Karar Örneği | Sistematik Panzehir |
| :--- | :--- | :--- | :--- |
| **Doğrulama Önyargısı (Confirmation Bias)** | Sadece ilk hipotezimizi destekleyen log ve metriklere bakıp çelişen veriyi görmezden gelmek | "Kesin ağ sorunu" deyip veritabanı kilitlerini hiç kontrol etmemek | **Yanlışlama Testi:** *"Hipotezimin yanlış olduğunu kanıtlayacak tek veri ne olurdu?"* sorusunu sor ve önce onu ara. |
| **Batık Maliyet Yanılgısı (Sunk Cost Fallacy)** | Geçmişte çok zaman/para harcandığı için çalışmayan mimari veya projeye devam etmek | "6 aydır bu özel kuyruk sistemini yazıyoruz, şimdi hazır araca geçemeyiz" | **Sıfır Tabanlı Soru:** *"Bugün elimizde hiç kod olmasaydı yine bu yolu seçer miydik?"* |
| **Çıpalama (Anchoring)** | İlk duyulan sayıya veya ilk görülen hataya takılıp yeni veriye yeterince güncellenmemek | Kriz başındaki "küçük bir gecikme" tahminine takılıp büyüyen arızayı hafife almak | Çıpadan bağımsız olarak **taban oranlarına (base rate)** ve güncel ham metriklere bak. |
| **Hayatta Kalma Önyargısı (Survivorship Bias)** | Yalnızca başarılı veya görünür örneklere bakıp sessizce başarısız olanları incelememek | "Şu şirket mikroservisle büyüdü, biz de hemen bölelim" deyip batanları görmemek | Başarısız vakaları ve kontrol gruplarını da analiz et ([Inversion](tersine-muhendislik-inversion.md)). |
| **Planlama Yanılgısı (Planning Fallacy)** | Kendi projemizin süresini en iyi senaryoya göre tahmin edip entegrasyon/test sürprizlerini unutmak | "Bu geçiş 2 haftada biter" deyip 3 ayda bitirememek | Benzer geçmiş projelerin gerçek sürelerini (**Referans Sınıfı Tahmini**) kullan ve belirsizlik çarpanı ekle. |
| **Grup Düşüncesi (Groupthink)** | Ekip içi uyum uğruna kıdemli veya baskın kişinin fikrine itiraz etmemek | Mimari incelemede kimsenin "bu ölçeklenmez" dememesi | Karar öncesi **sessiz oylama** yap ve bir kişiyi **Şeytanın Avukatı (Red Team)** olarak ata. |
| **Eylem Önyargısı (Action Bias)** | Belirsizlikte "bir şey yapıyor görünmek" için teşhis bitmeden acele değişiklik yapmak | Kök neden anlaşılmadan canlı sunucuları art arda yeniden başlatıp kanıtları silmek | İlk 5 dakikada yalnızca geri döndürülebilir azaltma yap; kanıtı (log/dump) koru. |

---

## Karar Öncesi 60 Saniyelik Önyargı Taraması

Önemli bir teknik veya stratejik karar almadan önce aşağıdaki 4 soruyu yüksek sesle yanıtlayın:

1. **Çıpa ve Batık Maliyet:** Bu projeye/çözüme daha önce hiç emek vermemiş yeni bir ekip olsaydık yine aynı kararı alır mıydık?
2. **Yanlışlama:** Bu kararın başarısız olacağını kanıtlayan en güçlü argüman nedir?
3. **Alternatif:** Masada gerçek anlamda farklı en az 3 seçenek var mı? (Örn. "yapmak vs yapmamak" tek başına yeterli değildir.)
4. **Geri Döndürülebilirlik:** Yanılırsak geri dönüş maliyeti ne kadar? (Bkz. [Karar Matrisleri](../03-karar-matrisleri/README.md))
