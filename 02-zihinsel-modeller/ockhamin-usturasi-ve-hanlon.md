# Ockham'ın Usturası, Hanlon'un Usturası ve Hickam'ın Özdeyişi

Hata ayıklama, mimari tasarım ve kriz yönetimi sırasında zihin çoğu zaman gereğinden fazla karmaşık senaryolar üretir. "Ustura" (Razor) adı verilen zihinsel modeller, gereksiz açıklamaları ve verimsiz şüpheleri hızla kesip atar.

---

## Üç Temel İlkenin Karşılaştırması

| İlke | Özlü İfade | Problem Çözmedeki Rolü | Dikkat Edilmesi Gereken Sınır |
| :--- | :--- | :--- | :--- |
| **Ockham'ın Usturası** | *"Gereksiz yere varlıkları çoğaltmayın."* Eşit açıklama gücüne sahip hipotezlerden en az varsayıma dayananı seçin. | Hata ayıklamada "en basit mekanik açıklamayı önce test et"; mimaride gereksiz soyutlama katmanlarını ekleme. | Basit olan **her zaman** doğru değildir; veriyi açıklamayan aşırı basitleştirmeye düşmeyin. |
| **Hanlon'un Usturası** | *"Aptallık/ihmal/bilgisizlikle yeterince açıklanabilen bir şeyi asla kötü niyetle açıklamayın."* | Ekipler arası krizlerde "karşı ekip işi sabote ediyor" paranoyasını keser; süreç ve iletişim boşluğuna odaklanır. | Tekrarlayan kasıtlı ihlallerde (güvenlik, suistimal) kanıtları göz ardı etmeyin. |
| **Hickam'ın Özdeyişi** | *"Bir hastanın canının istediği kadar çok hastalığı aynı anda olabilir."* | Ockham'ın Usturası'nın kritik dengesidir: Büyük krizler genelde **tek bir hata değil**, 2-3 küçük hatanın aynı anda çakışmasıdır. | Tek neden bulunca aramayı erken kesmeyin; ikincil tetikleyicileri kontrol edin. |

---

## Hata Ayıklama ve Mimaride Pratik Kurallar

1. **"Toynaktan ses duyduğunuzda zebra değil, önce at arayın":** Üretim kesintisinde ilk şüpheli "derleyici hatası" veya "çekirdek (kernel) bug'ı" değil; son dağıtılan kod, değişen konfigürasyon, dolan disk veya süresi dolan sertifikadır.
2. **Mimari Sadelik Testi (YAGNI + Ockham):** Yeni bir servis, kuyruk veya önbellek katmanı eklemeden önce sorun tek bir indeks, sorgu düzenlemesi veya mevcut araçla çözülüyor mu kontrol edin. Her yeni bileşen yeni bir arıza modu ekler.
3. **Kriz İletişiminde Hanlon:** "Neden bize haber vermediler?" öfkesi yerine "Bildirim kanalı veya sorumluluk matrisi neden net değildi?" sorusunu sorun.
4. **Karmaşık Kesintilerde Hickam:** "Önbellek düştü" açıklamasını bulsanız bile "Önbellek düşünce veritabanı neden dayanamadı?" diyerek ikinci gizli arızayı da ortaya çıkarın.
