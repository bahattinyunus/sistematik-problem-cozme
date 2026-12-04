# Kök Neden Analizi (Root Cause Analysis — RCA)

Kök neden analizi, bir arızanın, kesintinin veya istenmeyen sonucun **görünen semptomunu bastırmak yerine, o sonucu doğuran yapısal ve sistemik nedeni ortadan kaldırma** disiplinidir.

> *"Semptomu tedavi etmek acıyı dindirir; kök nedeni ortadan kaldırmak ise bir daha aynı krizi yaşamamanızı sağlar."*

---

## Semptom, Yakın Neden ve Kök Neden Ayrımı

| Katman | Tanım | Örnek | Müdahale Türü |
| :--- | :--- | :--- | :--- |
| **Semptom** | Kullanıcı veya sistemde görülen dışsal belirti | API `/checkout` uç noktası `%18` oranında `504 Gateway Timeout` veriyor | Geçici azaltma (ölçekleme, yeniden başlatma) |
| **Yakın Neden (Proximate Cause)** | Semptomu doğrudan tetikleyen teknik/operasyonel olay | Veritabanı bağlantı havuzu (`max_connections=50`) doldu | Kısa vadeli düzeltme (havuz artırma, sorgu iyileştirme) |
| **Kök Neden (Root Cause)** | Yakın nedenin ortaya çıkmasına izin veren sistemik eksiklik | Yük testi ve bağlantı sızıntısı (connection leak) alarmının CI/CD kapısında zorunlu olmaması | Kalıcı önlem (otomasyon, mimari kural, kontrol listesi) |

---

## Hangi Yöntemi Ne Zaman Seçmeli?

| Yöntem | Ne Zaman Kullanılır? | Güçlü Yönü | Zayıf Yönü | Rehber |
| :--- | :--- | :--- | :--- | :--- |
| **5 Neden (5 Whys)** | Tekil, görece doğrusal teknik veya operasyonel hatalarda | Hızlıdır, ekstra araç gerektirmez | Karmaşık çoklu nedenleri tek çizgiye indirgeyebilir | [5 Neden Analizi](5-neden-analizi.md) |
| **Balık Kılçığı (Ishikawa)** | Çok disiplinli, birden fazla ekibin veya katmanın rol oynadığı sorunlarda | Ekip beyin fırtınasını kategorilere ayırarak yapılandırır | Nedenler arası olasılık/mantık ağırlığını ölçmez | [Balık Kılçığı (Ishikawa)](balik-kilcigi-ishikawa.md) |
| **Hata Ağacı (FTA)** | Güvenlik-kritik, otonom veya dağıtık sistemlerde | `VE` / `VEYA` kapılarıyla olasılık ve tek hata noktası (SPOF) hesaplar | Kurulumu ve veri toplaması daha uzun sürer | [Hata Ağacı Analizi (FTA)](hata-agaci-analizi-fta.md) |
| **İsviçre Peyniri Modeli** | Çok katmanlı savunmanın aynı anda delindiği kazalarda | Aktif hatalar ile gizli sistem koşullarını katman bazında ayrıştırır | Nicel olasılık yerine yapısal boşluk taraması yapar | [İsviçre Peyniri Modeli](isvicre-peyniri-modeli.md) |
| **Suçlamasız Postmortem** | Üretim ortamı kesintileri ve ciddi olaylar sonrasında | Tüm analizi, zaman çizelgesini ve aksiyonları tek raporda birleştirir | Aksiyon takibi yapılmazsa kâğıt üzerinde kalır | [Postmortem Şablonu](postmortem-sablonu.md) |

---

## RCA Altın Kuralları

1. **"İnsan hatası" bir kök neden değildir.** Eğer bir mühendis yanlış komutu çalıştırabildiyse, sistem o hatayı engelleyecek veya etkisini sınırlayacak koruma mekanizmasından yoksundur.
2. **Kanıtsız varsayım yazmayın.** Her "Neden?" cevabı log, metrik, iz (trace) veya gözlemlenebilir bir gerçekle desteklenmelidir.
3. **Analiz aksiyonla bitmelidir.** Sorumlusu ve hedef tarihi olmayan bir kök neden raporu tamamlanmış sayılmaz.
4. **Hızlı başlangıç için CLI kullanın:**
   ```bash
   python ../araclar/spc_cli.py sablon 5-neden --baslik "Ödeme Servisi Kesintisi"
   python ../araclar/spc_cli.py sablon postmortem --baslik "API Gateway 504 Kesintisi"
   ```
