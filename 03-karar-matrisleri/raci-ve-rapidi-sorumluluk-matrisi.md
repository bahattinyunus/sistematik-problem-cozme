# RACI ve RAPID Sorumluluk Matrisleri

İyi bir çözüm planı bile **"Herkes sorumlu ama kimse sahip değil"** belirsizliği yüzünden başarısız olur. RACI günlük operasyonel yürütmede, RAPID ise kritik kararların net bir karar sahibine (DRI — Directly Responsible Individual) bağlanmasında kullanılır.

---

## 1. RACI Matrisi (Operasyon ve Süreç Yürütme)

| Harf | Rol | Kural |
| :---: | :--- | :--- |
| **R** | **Responsible (Yürüten)** | İşi fiilen yapan kişi/ekip (birden fazla olabilir). |
| **A** | **Accountable (Nihai Sorumlu / DRI)** | Sonuçtan hesap veren ve onaylayan tek kişi (**her satırda tam 1 tane `A` olmalı!**). |
| **C** | **Consulted (Danışılan)** | Karar/uygulama öncesi çift yönlü görüş alınan uzman. |
| **I** | **Informed (Bilgilendirilen)** | Sonuç hakkında tek yönlü bilgilendirilen paydaş. |

### Örnek: Üretim Olayı (SEV-1) ve Postmortem Süreci

| Aktivite | On-Call Mühendis | Olay Yöneticisi (IC) | Platform / DBA | Mühendislik Müdürü | Destek / Müşteri İlişkileri |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Kriz Triyajı ve Azaltma | **R** | **A** | **C** | **I** | **I** |
| Müşteri Durum Güncellemesi | **I** | **A** | — | **C** | **R** |
| Postmortem Yazımı (48 sa) | **R** | **A** | **C** | **I** | **I** |
| Kalıcı Önlem Aksiyon Takibi | **R** | **C** | **R** | **A** | — |

---

## 2. RAPID Çerçevesi (Yüksek Etkili Kararlar İçin — Bain & Co.)

Çoklu ekiplerin kilitlendiği **Tip 1** kararlarda kimin son sözü söylediğini netleştirir:
- **R — Recommend (Öneren):** Analizi ve seçenekleri hazırlar (örn. [Ağırlıklı Karar Matrisi](agirlikli-karar-matrisi.md)).
- **A — Agree (Onay/Veto Hakkı Olan):** Güvenlik, hukuk veya uyumluluk gibi zorunlu veto yetkisi (az sayıda olmalı!).
- **P — Perform (Uygulayan):** Karar çıktıktan sonra hayata geçirecek ekip.
- **I — Input (Girdi Veren):** Deneyim ve veri sağlayan ama veto hakkı olmayan paydaşlar.
- **D — Decide (Karar Veren — Tek Kişi):** Tıkanıklıkta son imzayı atan tek karar sahibi.

---

## Boş RACI Şablonu

```markdown
| Görev / Karar | Rol 1 | Rol 2 | Rol 3 | Rol 4 |
| :--- | :---: | :---: | :---: | :---: |
| Görev 1 | R | A | C | I |
| Görev 2 | C | R | A | I |
```
