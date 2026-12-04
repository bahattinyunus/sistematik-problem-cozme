# İnteraktif Web Çalışma Masası (`docs/`)

Bu klasör, hiçbir sunucu veya harici kütüphane gerektirmeden doğrudan tarayıcıda çalışan **Sistematik Problem Çözme Çalışma Masası**nı (`index.html`) barındırır.

## Özellikler

- **Ağırlıklı Karar Matrisi (MCDA):** Dinamik kriter/ağırlık ve seçenek/puan düzenleme, otomatik ağırlık normalizasyonu, `%5` hassasiyet uyarısı ve tek tıkla Markdown çıktısı kopyalama.
- **RICE Önceliklendirici:** `(Erişim × Etki × Güven) / Efor` hesaplama ve canlı sıralama.
- **FMEA Risk (RPN) Hesaplayıcı:** `Şiddet × Olasılık × Tespit` puanlaması, otomatik `Kritik / Yüksek / Orta / Düşük` seviye rozetleri ve `Şiddet >= 9` uyarısı.
- **Fermi & 4 Fazlı Kriz Kontrol Listesi:** Geometrik ortalama tabanlı mertebe tahmini ve tarayıcı `localStorage` üzerinde saklanan kriz müdahale listesi.

## Kullanım

1. **Yerel:** [`index.html`](index.html) dosyasını herhangi bir modern tarayıcıda açın.
2. **GitHub Pages:** Depo ayarlarında `Settings -> Pages -> Source: Deploy from a branch -> main / docs` seçerek doğrudan canlı web aracı olarak yayınlayabilirsiniz.
