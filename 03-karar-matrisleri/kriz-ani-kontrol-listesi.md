# Kriz Anı Kontrol Listesi (4 Fazlı Müdahale Protokolü)

Kriz anında bilişsel yük artar ve en deneyimli mühendisler bile temel kontrolleri atlayabilir. Bu liste; panik kaynaklı ikinci hataları önlemek için **zaman sıralı 4 faz** halinde tasarlanmıştır.

---

## Faz 1: İlk 5 Dakika — Triyaj ve Kanıt Koruma
- [ ] **Olay Yöneticisi (IC) atandı mı?** Aynı anda herkesin rastgele komut çalıştırmasını durdurun.
- [ ] **Şu an tepki verdiğim şey asıl problem mi, yoksa problemin yarattığı bir yan etki mi?**
- [ ] **Kanıt korundu mu?** Yeniden başlatma (restart) yapmadan önce bellek dökümü, aktif sorgular, metrik ekran görüntüsü ve log kesitini saklayın.
- [ ] **Son değişiklik neydi?** Son 24 saatteki dağıtım, konfigürasyon, sertifika, trafik veya altyapı değişikliklerini listeleyin.

## Faz 2: Teşhis ve Varsayım Kontrolü
- [ ] **Etki alanı (Blast Radius) net mi?** Sorun tek bir müşteri/bölge/bileşende mi, yoksa sistem genelinde mi?
- [ ] **Bu problem hiç çözülmezse 3 saat / 3 ay sonra ne değişir?** (Öncelik testi)
- [ ] **Çözüm için hangi varsayımları sorgulamadan doğru kabul ediyorum?**
- [ ] **Ockham testi:** En basit mekanik açıklama (dolan disk, süresi dolan anahtar, bağlantı limiti, son PR) elendi mi?

## Faz 3: Güvenli Müdahale ve Geri Alma (Mitigation)
- [ ] **Önce kanamayı durdur:** Kök neden araştırması uzayacaksa önce güvenli geri alma (rollback), özellik bayrağı kapatma veya trafik yönlendirme yapın.
- [ ] **Ürettiğim çözüm yeni ve daha karmaşık problemler doğuruyor mu?** (Örn. önbelleği tamamen boşaltıp veritabanını çökertmek — Thundering Herd)
- [ ] **Değişiklik tek seferde bir şey mi?** Birden fazla müdahaleyi aynı anda yapıp neyin işe yaradığını belirsizleştirmeyin.

## Faz 4: Kapanış ve Kalıcı Standartlaştırma
- [ ] **Süreklilik doğrulandı mı?** Metrikler yalnızca 2 dakika değil, en az bir tam trafik penceresi boyunca normal mi?
- [ ] **Paydaş iletişimi güncellendi mi?** Etkilenen ekipler ve kullanıcılar bilgilendirildi mi?
- [ ] **Postmortem açıldı mı?** 48 saat içinde [Suçlamasız Postmortem Şablonu](../01-kok-neden-analizi/postmortem-sablonu.md) ile kalıcı önlem aksiyonları planlandı mı?
