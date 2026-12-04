#!/usr/bin/env python3
"""Sistematik Problem Çözme (SPC) — Sıfır bağımlılıklı CLI araç seti.

Komutlar:
    karar   Ağırlıklı karar matrisi hesapla ve hassasiyet kontrolü yap
    rice    RICE önceliklendirme skoru hesapla
    fmea    FMEA (RPN = Şiddet x Olasılık x Tespit) risk analizi yap
    fta     Hata Ağacı Analizi (FTA) tepe olay olasılığı ve SPOF tespiti yap
    pareto  Pareto (80/20) kümülatif etki analizi yap
    fermi   Alt-üst sınır geometrik ortalamasıyla Fermi tahmini üret
    bayes   Bayesci olasılık güncellemesi ve taban oranı hesabı yap
    ev      Senaryo olasılıklarıyla Beklenen Değer (Expected Value) hesapla
    triage  Problem türü ve aciliyetine göre en uygun metodoloji paketini öner
    sablon  5 Neden, Postmortem, Vaka, Pre-Mortem, ADR veya GameDay şablonu üret
    dogrula Depodaki UTF-8 kodlamasını, zorunlu dosyaları ve Markdown linklerini doğrula
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import re
import sys
import unicodedata
from pathlib import Path
from typing import Any
from urllib.parse import unquote


ZORUNLU_DIZINLER = (
    "01-kok-neden-analizi",
    "02-zihinsel-modeller",
    "03-karar-matrisleri",
    "04-vaka-analizleri",
    "05-sistem-dusuncesi-ve-oyun-kitaplari",
    "araclar",
    "docs",
    "gorseller",
)

ZORUNLU_DOSYALAR = ("README.md", "LICENSE")

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HEADING_RE = re.compile(r"^\s{0,3}#{1,6}\s+(.+?)\s*#*\s*$")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")


def _configure_stdio() -> None:
    """Windows dahil tüm terminallerde UTF-8 çıktıyı garanti eder."""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if callable(reconfigure):
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except OSError:
                pass


def _read_json(path: Path) -> Any:
    """JSON dosyasını UTF-8 olarak okur ve ayrıştırır."""
    if not path.exists():
        raise FileNotFoundError(f"JSON dosyası bulunamadı: {path}")
    text = path.read_text(encoding="utf-8")
    return json.loads(text)


def calculate_weighted_decision(data: dict[str, Any]) -> dict[str, Any]:
    """Ağırlıklı karar matrisi puanlarını ve hassasiyet marjını hesaplar."""
    kriterler = data.get("kriterler")
    secenekler = data.get("secenekler")
    if not isinstance(kriterler, list) or not kriterler:
        raise ValueError("'kriterler' alanı boş olmayan bir liste olmalıdır.")
    if not isinstance(secenekler, list) or not secenekler:
        raise ValueError("'secenekler' alanı boş olmayan bir liste olmalıdır.")

    ham_agirliklar: list[tuple[str, float]] = []
    for k in kriterler:
        ad = str(k.get("ad", "")).strip()
        if not ad:
            raise ValueError("Her kriterin 'ad' alanı dolu olmalıdır.")
        agirlik = float(k.get("agirlik", 0))
        if agirlik <= 0:
            raise ValueError(f"Kriter ağırlığı sıfırdan büyük olmalıdır: {ad}")
        ham_agirliklar.append((ad, agirlik))

    toplam_agirlik = sum(w for _, w in ham_agirliklar)
    if toplam_agirlik <= 0:
        raise ValueError("Toplam ağırlık sıfırdan büyük olmalıdır.")

    norm_agirliklar = [(ad, w / toplam_agirlik) for ad, w in ham_agirliklar]

    sonuclar: list[dict[str, Any]] = []
    for secenek in secenekler:
        sec_ad = str(secenek.get("ad", "")).strip()
        if not sec_ad:
            raise ValueError("Her seçeneğin 'ad' alanı dolu olmalıdır.")
        puanlar = secenek.get("puanlar", {})
        if not isinstance(puanlar, dict):
            raise ValueError(f"'{sec_ad}' seçeneğinin 'puanlar' alanı sözlük olmalıdır.")

        toplam_skor = 0.0
        katkilar: dict[str, float] = {}
        for k_ad, k_w in norm_agirliklar:
            if k_ad not in puanlar:
                raise ValueError(f"'{sec_ad}' için '{k_ad}' kriter puanı eksik.")
            puan = float(puanlar[k_ad])
            if puan < 0:
                raise ValueError(f"Puan negatif olamaz ({sec_ad} / {k_ad}).")
            katki = puan * k_w
            katkilar[k_ad] = round(katki, 4)
            toplam_skor += katki

        sonuclar.append(
            {
                "ad": sec_ad,
                "skor": round(toplam_skor, 4),
                "katkilar": katkilar,
            }
        )

    sonuclar.sort(key=lambda item: item["skor"], reverse=True)

    marj = None
    marj_yuzde = None
    hassas_mi = False
    if len(sonuclar) >= 2:
        birinci = sonuclar[0]["skor"]
        ikinci = sonuclar[1]["skor"]
        marj = round(birinci - ikinci, 4)
        marj_yuzde = round((marj / birinci * 100.0) if birinci > 0 else 0.0, 2)
        hassas_mi = marj_yuzde < 5.0

    return {
        "baslik": str(data.get("baslik", "Ağırlıklı Karar Matrisi")),
        "kriterler": [{"ad": ad, "agirlik": round(w, 4)} for ad, w in norm_agirliklar],
        "sonuclar": sonuclar,
        "marj": marj,
        "marj_yuzde": marj_yuzde,
        "hassas_mi": hassas_mi,
    }


def format_decision_markdown(res: dict[str, Any]) -> str:
    """Karar matrisi sonucunu Markdown rapora dönüştürür."""
    lines = [
        f"## {res['baslik']}",
        "",
        "| Sıra | Seçenek | Ağırlıklı Skor |",
        "| :---: | :--- | :---: |",
    ]
    for idx, row in enumerate(res["sonuclar"], start=1):
        lines.append(f"| {idx} | {row['ad']} | {row['skor']:.2f} |")

    if res["marj"] is not None:
        lines.append("")
        lines.append(
            f"**1. ile 2. Seçenek Arasındaki Fark:** `{res['marj']:.2f}` puan (`%{res['marj_yuzde']:.2f}`)"
        )
        if res["hassas_mi"]:
            lines.append(
                "> **Hassasiyet Uyarısı:** İlk iki seçenek arasındaki fark `%5`'in altında. "
                "En kritik kriter ağırlıklarını `±%20` değiştirip kararın sağlamlığını tekrar test edin."
            )
    return "\n".join(lines)


def calculate_rice(data: Any) -> list[dict[str, Any]]:
    """RICE = (Erişim * Etki * Güven) / Efor skorlarını hesaplar ve sıralar."""
    items = data.get("girisimler") if isinstance(data, dict) else data
    if not isinstance(items, list) or not items:
        raise ValueError("RICE verisi boş olmayan bir 'girisimler' listesi içermelidir.")

    sonuclar: list[dict[str, Any]] = []
    for item in items:
        ad = str(item.get("ad", "")).strip()
        if not ad:
            raise ValueError("Her girişimin 'ad' alanı dolu olmalıdır.")
        erisim = float(item["erisim"])
        etki = float(item["etki"])
        guven = float(item["guven"])
        efor = float(item["efor"])

        if guven > 1.0 and guven <= 100.0:
            guven = guven / 100.0
        if erisim < 0 or etki <= 0:
            raise ValueError(f"Erişim >= 0 ve Etki > 0 olmalıdır: {ad}")
        if not (0.0 < guven <= 1.0):
            raise ValueError(f"Güven 0–1 (veya 1–100) aralığında olmalıdır: {ad}")
        if efor <= 0:
            raise ValueError(f"Efor sıfırdan büyük olmalıdır: {ad}")

        skor = (erisim * etki * guven) / efor
        sonuclar.append(
            {
                "ad": ad,
                "erisim": erisim,
                "etki": etki,
                "guven": round(guven, 2),
                "efor": efor,
                "skor": round(skor, 2),
            }
        )

    sonuclar.sort(key=lambda x: x["skor"], reverse=True)
    return sonuclar


def format_rice_markdown(rows: list[dict[str, Any]]) -> str:
    """RICE sonuçlarını Markdown tablosu olarak biçimlendirir."""
    lines = [
        "## RICE Önceliklendirme Tablosu",
        "",
        "| Sıra | Girişim | Erişim | Etki | Güven | Efor | RICE Skoru |",
        "| :---: | :--- | :---: | :---: | :---: | :---: | :---: |",
    ]
    for idx, r in enumerate(rows, start=1):
        lines.append(
            f"| {idx} | {r['ad']} | {r['erisim']:g} | {r['etki']:g} | "
            f"{r['guven']:.2f} | {r['efor']:g} | **{r['skor']:.2f}** |"
        )
    return "\n".join(lines)


def classify_rpn(rpn: int | float) -> str:
    """RPN puanına göre risk seviyesi döner."""
    if rpn >= 200:
        return "Kritik"
    if rpn >= 100:
        return "Yüksek"
    if rpn >= 40:
        return "Orta"
    return "Düşük"


def calculate_fmea(data: Any) -> list[dict[str, Any]]:
    """FMEA RPN puanlarını (1-10 aralığında) hesaplar ve sıralar."""
    items = data.get("maddeler") if isinstance(data, dict) else data
    if not isinstance(items, list) or not items:
        raise ValueError("FMEA verisi boş olmayan bir 'maddeler' listesi içermelidir.")

    sonuclar: list[dict[str, Any]] = []
    for item in items:
        bilesen = str(item.get("bilesen", "")).strip()
        hata_turu = str(item.get("hata_turu", "")).strip()
        if not bilesen or not hata_turu:
            raise ValueError("Her FMEA maddesinde 'bilesen' ve 'hata_turu' zorunludur.")

        siddet = int(item["siddet"])
        olasilik = int(item["olasilik"])
        tespit = int(item["tespit"])

        for alan, deger in (("siddet", siddet), ("olasilik", olasilik), ("tespit", tespit)):
            if not (1 <= deger <= 10):
                raise ValueError(f"'{bilesen}' için '{alan}' 1 ile 10 arasında olmalıdır.")

        rpn = siddet * olasilik * tespit
        sonuclar.append(
            {
                "bilesen": bilesen,
                "hata_turu": hata_turu,
                "etki": str(item.get("etki", "")).strip(),
                "siddet": siddet,
                "olasilik": olasilik,
                "tespit": tespit,
                "rpn": rpn,
                "seviye": classify_rpn(rpn),
                "yuksek_siddet_uyarisi": siddet >= 9,
            }
        )

    sonuclar.sort(key=lambda x: (x["rpn"], x["siddet"]), reverse=True)
    return sonuclar


def format_fmea_markdown(rows: list[dict[str, Any]]) -> str:
    """FMEA sonuçlarını Markdown tablosuna dönüştürür."""
    lines = [
        "## FMEA Risk Öncelik Tablosu (RPN)",
        "",
        "| Bileşen | Hata Türü | S | O | T | RPN | Seviye | Not |",
        "| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |",
    ]
    for r in rows:
        not_alan = "Şiddet >= 9!" if r["yuksek_siddet_uyarisi"] else "-"
        lines.append(
            f"| {r['bilesen']} | {r['hata_turu']} | {r['siddet']} | {r['olasilik']} | "
            f"{r['tespit']} | **{r['rpn']}** | {r['seviye']} | {not_alan} |"
        )
    return "\n".join(lines)


def calculate_fermi(spec: str) -> dict[str, Any]:
    """'isim:alt:ust,...' biçimindeki çarpanlarla Fermi tahmini hesaplar."""
    parcalar = [p.strip() for p in spec.split(",") if p.strip()]
    if not parcalar:
        raise ValueError("En az bir çarpan belirtilmelidir (örn. 'Kullanici:1000:5000').")

    carpanlar: list[dict[str, Any]] = []
    alt_carpim = 1.0
    ust_carpim = 1.0
    tahmin_carpim = 1.0

    for p in parcalar:
        bolumler = [b.strip() for b in p.split(":")]
        if len(bolumler) != 3:
            raise ValueError(f"Geçersiz çarpan formatı (isim:alt:ust beklenir): '{p}'")
        ad, alt_s, ust_s = bolumler
        if not ad:
            raise ValueError(f"Çarpan adı boş olamaz: '{p}'")
        alt = float(alt_s)
        ust = float(ust_s)
        if alt <= 0 or ust < alt:
            raise ValueError(f"Alt sınır > 0 ve Üst >= Alt olmalıdır: '{p}'")
        geom = math.sqrt(alt * ust)
        alt_carpim *= alt
        ust_carpim *= ust
        tahmin_carpim *= geom
        carpanlar.append(
            {
                "ad": ad,
                "alt": alt,
                "ust": ust,
                "geometrik_ortalama": geom,
            }
        )

    return {
        "carpanlar": carpanlar,
        "alt_sinir": alt_carpim,
        "ust_sinir": ust_carpim,
        "nokta_tahmini": tahmin_carpim,
    }


def format_fermi_markdown(res: dict[str, Any]) -> str:
    """Fermi tahmin sonucunu Markdown tablosu olarak biçimlendirir."""
    lines = [
        "## Fermi Büyüklük Tahmini",
        "",
        "| Çarpan | Alt Sınır | Üst Sınır | Geometrik Ortalama |",
        "| :--- | :---: | :---: | :---: |",
    ]
    for c in res["carpanlar"]:
        lines.append(
            f"| {c['ad']} | {c['alt']:,.2f} | {c['ust']:,.2f} | {c['geometrik_ortalama']:,.2f} |"
        )
    lines.extend(
        [
            "",
            f"- **Alt Sınır Çarpımı:** `{res['alt_sinir']:,.2f}`",
            f"- **Nokta Tahmini (Geometrik Ortalama Çarpımı):** **`{res['nokta_tahmini']:,.2f}`**",
            f"- **Üst Sınır Çarpımı:** `{res['ust_sinir']:,.2f}`",
        ]
    )
    return "\n".join(lines)


def _eval_fta_node(
    node: dict[str, Any],
    all_or_path: bool,
    dugumler: list[dict[str, Any]],
    spof_list: list[str],
    derinlik: int = 0,
) -> float:
    """FTA ağacını özyinelemeli olarak hesaplar ve SPOF yapraklarını toplar."""
    ad = str(node.get("ad", "")).strip()
    if not ad:
        raise ValueError("Her FTA düğümünün 'ad' alanı dolu olmalıdır.")

    cocuklar = node.get("cocuklar")
    if cocuklar is None:
        if "olasilik" not in node:
            raise ValueError(f"Temel olay '{ad}' için 'olasilik' alanı zorunludur.")
        p = float(node["olasilik"])
        if not (0.0 <= p <= 1.0):
            raise ValueError(f"'{ad}' olasılığı 0 ile 1 arasında olmalıdır.")
        spof_mi = all_or_path and p > 0.0
        if spof_mi:
            spof_list.append(ad)
        dugumler.append(
            {
                "ad": ad,
                "tur": "Temel Olay",
                "olasilik": p,
                "derinlik": derinlik,
                "spof": spof_mi,
            }
        )
        return p

    if not isinstance(cocuklar, list) or not cocuklar:
        raise ValueError(f"'{ad}' kapı düğümünün 'cocuklar' listesi boş olamaz.")

    kapi_ham = str(node.get("kapi", "")).strip().upper()
    kapi_map = {"VE": "VE", "AND": "VE", "VEYA": "VEYA", "OR": "VEYA"}
    if kapi_ham not in kapi_map:
        raise ValueError(f"'{ad}' için geçersiz kapı türü '{kapi_ham}' (VE veya VEYA olmalı).")
    kapi = kapi_map[kapi_ham]

    child_or_path = all_or_path and (kapi == "VEYA")
    alt_olasiliklar = [
        _eval_fta_node(c, child_or_path, dugumler, spof_list, derinlik + 1)
        for c in cocuklar
    ]

    if kapi == "VE":
        prob = math.prod(alt_olasiliklar)
    else:
        prob = 1.0 - math.prod(1.0 - p for p in alt_olasiliklar)

    dugumler.append(
        {
            "ad": ad,
            "tur": f"Kapı ({kapi})",
            "olasilik": prob,
            "derinlik": derinlik,
            "spof": False,
        }
    )
    return prob


def calculate_fta(data: dict[str, Any]) -> dict[str, Any]:
    """Hata Ağacı Analizi (FTA) tepe olay olasılığını ve SPOF adaylarını hesaplar."""
    agac = data.get("agac") if "agac" in data else data
    if not isinstance(agac, dict):
        raise ValueError("FTA verisi bir ağaç nesnesi içermelidir.")

    dugumler: list[dict[str, Any]] = []
    spof_list: list[str] = []
    tepe_olasilik = _eval_fta_node(agac, True, dugumler, spof_list, 0)
    # Üstten alta okunaklı sıra için ters çevir yerine derinlik/pre-order koru
    dugumler_sirali = sorted(dugumler, key=lambda x: x["derinlik"])

    return {
        "baslik": str(data.get("baslik", agac.get("ad", "Hata Ağacı Analizi"))),
        "tepe_olay": str(agac.get("ad", "Tepe Olay")),
        "tepe_olasilik": tepe_olasilik,
        "dugumler": dugumler_sirali,
        "spof_list": spof_list,
    }


def format_fta_markdown(res: dict[str, Any]) -> str:
    """FTA analizini Markdown rapora dönüştürür."""
    lines = [
        f"## {res['baslik']}",
        "",
        f"- **Tepe Olay:** {res['tepe_olay']}",
        f"- **Hesaplanan Tepe Olay Olasılığı:** **`{res['tepe_olasilik']:.6f}` (`%{res['tepe_olasilik'] * 100:.4f}`)**",
        "",
        "| Seviye | Düğüm | Tür | Olasılık | SPOF Riski |",
        "| :---: | :--- | :--- | :---: | :---: |",
    ]
    for d in res["dugumler"]:
        spof_etiket = "EVET" if d["spof"] else "-"
        lines.append(
            f"| {d['derinlik']} | {d['ad']} | {d['tur']} | {d['olasilik']:.6f} | {spof_etiket} |"
        )
    if res["spof_list"]:
        lines.extend(
            [
                "",
                "> **Tek Hata Noktası (SPOF) Uyarısı:** "
                + ", ".join(f"`{s}`" for s in res["spof_list"])
                + " — bu olaylar tek başına tepe olayı tetikleyebilir; `VE` kapısı (yedekleme/koruma) ekleyin.",
            ]
        )
    return "\n".join(lines)


def calculate_pareto(data: Any) -> dict[str, Any]:
    """Pareto (80/20) kümülatif etki analizini hesaplar."""
    if isinstance(data, dict):
        items = data.get("kalemler")
        baslik = str(data.get("baslik", "Pareto (80/20) Etki Analizi"))
        esik = float(data.get("esik_yuzde", 80.0))
    else:
        items = data
        baslik = "Pareto (80/20) Etki Analizi"
        esik = 80.0

    if not isinstance(items, list) or not items:
        raise ValueError("Pareto verisi boş olmayan bir 'kalemler' listesi içermelidir.")
    if not (0.0 < esik <= 100.0):
        raise ValueError("'esik_yuzde' 0 ile 100 arasında olmalıdır.")

    parsed: list[tuple[str, float]] = []
    for item in items:
        ad = str(item.get("ad", "")).strip()
        if not ad:
            raise ValueError("Her Pareto kaleminin 'ad' alanı dolu olmalıdır.")
        deger = float(item["deger"])
        if deger < 0:
            raise ValueError(f"Değer negatif olamaz: {ad}")
        parsed.append((ad, deger))

    toplam = sum(v for _, v in parsed)
    if toplam <= 0:
        raise ValueError("Pareto kalemlerinin toplam değeri sıfırdan büyük olmalıdır.")

    parsed.sort(key=lambda x: x[1], reverse=True)

    satirlar: list[dict[str, Any]] = []
    kumulatif = 0.0
    esik_gecildi = False
    for ad, deger in parsed:
        pay = (deger / toplam) * 100.0
        kritik = not esik_gecildi
        kumulatif += pay
        if kumulatif >= esik - 1e-9:
            esik_gecildi = True
        satirlar.append(
            {
                "ad": ad,
                "deger": deger,
                "pay_yuzde": round(pay, 2),
                "kumulatif_yuzde": round(min(kumulatif, 100.0), 2),
                "kritik_mi": kritik,
            }
        )

    kritik_sayisi = sum(1 for s in satirlar if s["kritik_mi"])
    return {
        "baslik": baslik,
        "toplam": toplam,
        "esik_yuzde": esik,
        "kritik_sayisi": kritik_sayisi,
        "toplam_kalem": len(satirlar),
        "satirlar": satirlar,
    }


def format_pareto_markdown(res: dict[str, Any]) -> str:
    """Pareto sonucunu Markdown tablosu olarak biçimlendirir."""
    lines = [
        f"## {res['baslik']}",
        "",
        "| Sıra | Neden / Kalem | Değer | Pay (%) | Kümülatif (%) | Öncelik |",
        "| :---: | :--- | :---: | :---: | :---: | :--- |",
    ]
    for idx, s in enumerate(res["satirlar"], start=1):
        etiket = "Kritik (%80 Dilimi)" if s["kritik_mi"] else "İkincil"
        lines.append(
            f"| {idx} | {s['ad']} | {s['deger']:g} | %{s['pay_yuzde']:.2f} | "
            f"%{s['kumulatif_yuzde']:.2f} | {etiket} |"
        )
    lines.extend(
        [
            "",
            f"**Özet:** Toplam `{res['toplam_kalem']}` nedenden **`{res['kritik_sayisi']}`** tanesi "
            f"(oran: `%{res['kritik_sayisi'] / res['toplam_kalem'] * 100:.1f}`) "
            f"etkinin `%{res['esik_yuzde']:g}` eşiğine ulaşan kritik çekirdeği oluşturuyor.",
        ]
    )
    return "\n".join(lines)


def generate_template(tip: str, baslik: str, tarih: str | None = None) -> str:
    """Seçilen tip için tarih damgalı Markdown şablonu üretir."""
    gun = tarih or dt.date.today().isoformat()
    sablonlar = {
        "5-neden": (
            f"# 5 Neden Analizi: {baslik}\n\n"
            f"- **Tarih:** {gun}\n"
            "- **Analizi Yapan:** [İsim / Ekip]\n"
            "- **Problem Tanımı (Ne, Nerede, Ne Zaman, Etki):** ...\n\n"
            "## Ana Neden Zinciri (Dal A)\n"
            "1. **Neden?** ...\n   - *Kanıt:* ...\n"
            "2. **Neden?** ...\n   - *Kanıt:* ...\n"
            "3. **Neden?** ...\n   - *Kanıt:* ...\n"
            "4. **Neden?** ...\n   - *Kanıt:* ...\n"
            "5. **Neden? (Kök Neden):** ...\n   - *Kanıt:* ...\n\n"
            "## Kalıcı Aksiyonlar\n"
            "| Aksiyon | Tür | Sorumlu | Hedef Tarih |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| ... | Önleme / Tespit | ... | YYYY-AA-GG |\n"
        ),
        "postmortem": (
            f"# Olay Sonrası İnceleme (Postmortem): {baslik}\n\n"
            f"- **Tarih:** {gun}\n"
            "- **Önem Derecesi:** SEV-1 / SEV-2 / SEV-3\n"
            "- **Olay Yöneticisi (IC):** [İsim]\n\n"
            "## 1. Yönetici Özeti\n...\n\n"
            "## 2. Etki Metrikleri\n"
            "- **MTTD (Tespit):** ... dk\n"
            "- **MTTR (Çözüm):** ... dk\n"
            "- **Etkilenen Kullanıcı / İstek:** ...\n\n"
            "## 3. Zaman Çizelgesi\n"
            "| Saat | Olay |\n| :--- | :--- |\n| `00:00` | ... |\n\n"
            "## 4. Kök Neden ve Kalıcı Aksiyonlar\n"
            "| ID | Aksiyon | Sorumlu | Hedef Tarih |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| ACT-01 | ... | ... | YYYY-AA-GG |\n"
        ),
        "vaka": (
            f"# {baslik}\n\n"
            f"- **Tarih:** {gun}\n"
            "- **Alan:** [Yazılım / Otonom Sistem / Operasyon]\n"
            "- **Kullanılan Araçlar:** [5 Neden, İlk İlkeler, Karar Matrisi]\n\n"
            "## 1. Tanımlama ve Çerçeveleme\n...\n\n"
            "## 2. Ayrıştırma ve Kök Neden\n...\n\n"
            "## 3. Hipotez ve Seçenek Üretimi\n...\n\n"
            "## 4. Hızlı Prototipleme ve Doğrulama\n...\n\n"
            "## 5. Standartlaştırma ve Kalıcı Önlemler\n- [ ] ...\n"
        ),
        "pre-mortem": (
            f"# Pre-Mortem (Ön-Otopsi): {baslik}\n\n"
            f"- **Tarih:** {gun}\n"
            "- **Varsayım:** Bugünden 6 ay sonra bu girişim başarısız oldu. Neden?\n\n"
            "## Başarısızlık Senaryoları\n"
            "| No | Başarısızlık Nedeni | Olasılık (1-5) | Etki (1-5) | Erken Uyarı | Önleyici Tedbir |\n"
            "| :--- | :--- | :---: | :---: | :--- | :--- |\n"
            "| 1 | ... | ... | ... | ... | ... |\n"
        ),
        "adr": (
            f"# ADR-NNN: {baslik}\n\n"
            f"- **Tarih:** {gun}\n"
            "- **Durum:** Önerildi / Kabul Edildi\n"
            "- **Karar Sahibi (DRI):** [İsim / Rol]\n\n"
            "## 1. Bağlam ve Problem\n...\n\n"
            "## 2. Alınan Karar\n...\n\n"
            "## 3. Değerlendirilen Alternatifler\n- **Seçenek A:** ...\n- **Seçenek B:** ...\n\n"
            "## 4. Sonuçlar ve Ödünleşmeler (Trade-offs)\n- **Olumlu:** ...\n- **Olumsuz:** ...\n\n"
            "## 5. Yeniden Değerlendirme Eşiği\n...\n"
        ),
        "gameday": (
            f"# GameDay Tatbikat Planı: {baslik}\n\n"
            f"- **Tarih:** {gun}\n"
            "- **Ortam ve Kapsam:** Staging / Üretim (%1 Canary)\n"
            "- **Tatbikat Sorumlusu:** [İsim]\n\n"
            "## 1. Kararlı Durum (Steady State) Metrikleri\n- ...\n\n"
            "## 2. Enjekte Edilecek Arıza ve Beklenen Davranış\n- ...\n\n"
            "## 3. Acil Durdurma (Abort) Kriteri\n- ...\n\n"
            "## 4. Sonuçlar ve Kalıcı Aksiyonlar\n- [ ] ...\n"
        ),
    }
    if tip not in sablonlar:
        gecerli = ", ".join(sorted(sablonlar))
        raise ValueError(f"Bilinmeyen şablon tipi '{tip}'. Geçerli tipler: {gecerli}")
    return sablonlar[tip]


def slugify_heading(text: str) -> str:
    """GitHub tarzı Markdown başlık anchor slug'ı üretir (Türkçe İ uyumlu)."""
    cleaned = text.replace("İ", "i").lower()
    cleaned = "".join(
        ch for ch in cleaned if unicodedata.category(ch) != "Mn"
    )
    out: list[str] = []
    for ch in cleaned:
        if ch.isalnum() or ch in ("_", "-"):
            out.append(ch)
        elif ch.isspace():
            out.append("-")
    return "".join(out)


def _strip_code_spans_and_blocks(markdown_text: str) -> tuple[str, set[str]]:
    """Kod bloklarını temizleyip başlık slug'larını ve taranacak satırları döndürür."""
    kept_lines: list[str] = []
    anchors: set[str] = set()
    anchor_counts: dict[str, int] = {}
    in_fence = False
    fence_char = ""
    fence_len = 0

    for line in markdown_text.splitlines():
        m_fence = FENCE_RE.match(line)
        if m_fence:
            marker = m_fence.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                in_fence = False
            continue

        if in_fence:
            continue

        m_head = HEADING_RE.match(line)
        if m_head:
            slug = slugify_heading(m_head.group(1))
            if slug:
                count = anchor_counts.get(slug, 0)
                anchor_counts[slug] = count + 1
                anchors.add(slug if count == 0 else f"{slug}-{count}")

        # Inline `code` parçalarını boşlukla maskele
        masked = re.sub(r"`[^`]*`", "", line)
        kept_lines.append(masked)

    return "\n".join(kept_lines), anchors


def validate_repo(root: Path) -> list[str]:
    """Depo yapısını, UTF-8 kodlamasını ve tüm göreli Markdown bağlantılarını doğrular."""
    errors: list[str] = []
    root = root.resolve()

    for dizin in ZORUNLU_DIZINLER:
        if not (root / dizin).is_dir():
            errors.append(f"Zorunlu dizin eksik: {dizin}")

    for dosya in ZORUNLU_DOSYALAR:
        if not (root / dosya).is_file():
            errors.append(f"Zorunlu dosya eksik: {dosya}")

    md_files = sorted(
        p for p in root.rglob("*.md") if ".git" not in p.parts
    )
    if not md_files:
        errors.append("Hiç .md dosyası bulunamadı.")
        return errors

    file_cache: dict[Path, tuple[str, set[str]]] = {}
    for md_path in md_files:
        rel_path = md_path.relative_to(root).as_posix()
        raw = md_path.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf"):
            errors.append(f"UTF-8 BOM tespit edildi (kaldırılmalı): {rel_path}")
        if raw.startswith((b"\xff\xfe", b"\xfe\xff")) or b"\x00" in raw:
            errors.append(f"UTF-16 veya null byte tespit edildi: {rel_path}")
            continue
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            errors.append(f"Geçersiz UTF-8 kodlaması ({rel_path}): {exc}")
            continue

        cleaned_text, anchors = _strip_code_spans_and_blocks(text)
        file_cache[md_path.resolve()] = (cleaned_text, anchors)

    for md_path, (cleaned_text, self_anchors) in file_cache.items():
        rel_src = md_path.relative_to(root).as_posix()
        for match in LINK_RE.finditer(cleaned_text):
            target = unquote(match.group(1).strip())
            if not target or target.startswith(("http://", "https://", "mailto:", "tel:")):
                continue

            if target.startswith("#"):
                anchor = target[1:]
                if anchor not in self_anchors:
                    errors.append(f"Kırık iç başlık linki ({rel_src}): #{anchor}")
                continue

            path_part, _, anchor_part = target.partition("#")
            resolved = (md_path.parent / path_part).resolve()
            if not resolved.exists():
                errors.append(f"Kırık dosya linki ({rel_src}): {target}")
                continue

            if anchor_part and resolved.suffix.lower() == ".md":
                target_entry = file_cache.get(resolved)
                if target_entry is None or anchor_part not in target_entry[1]:
                    errors.append(
                        f"Kırık hedef anchor ({rel_src}): {target}"
                    )

    return errors


def calculate_bayes(oncelik: float, duyarlilik: float, yanlis_pozitif: float) -> dict[str, Any]:
    """Bayesci güncelleme P(H|E) ve Bayes faktörünü hesaplar."""
    for alan, val in (
        ("oncelik", oncelik),
        ("duyarlilik", duyarlilik),
        ("yanlis_pozitif", yanlis_pozitif),
    ):
        if not (0.0 <= val <= 1.0):
            raise ValueError(f"'{alan}' değeri 0 ile 1 arasında olmalıdır.")

    p_kanit = (oncelik * duyarlilik) + ((1.0 - oncelik) * yanlis_pozitif)
    if p_kanit <= 0.0:
        raise ValueError("Kanıt olasılığı P(E) sıfır olamaz; duyarlılık veya yanlış pozitif > 0 olmalıdır.")

    sonsal = (oncelik * duyarlilik) / p_kanit
    bayes_faktoru = (duyarlilik / yanlis_pozitif) if yanlis_pozitif > 0.0 else None
    artis_katsayisi = (sonsal / oncelik) if oncelik > 0.0 else None

    return {
        "oncelik": round(oncelik, 6),
        "duyarlilik": round(duyarlilik, 6),
        "yanlis_pozitif": round(yanlis_pozitif, 6),
        "kanit_olasiligi": round(p_kanit, 6),
        "sonsal": round(sonsal, 6),
        "bayes_faktoru": round(bayes_faktoru, 4) if bayes_faktoru is not None else None,
        "artis_katsayisi": round(artis_katsayisi, 2) if artis_katsayisi is not None else None,
    }


def format_bayes_markdown(res: dict[str, Any]) -> str:
    """Bayesci güncelleme sonucunu Markdown rapora dönüştürür."""
    bf = f"{res['bayes_faktoru']:.2f}x" if res["bayes_faktoru"] is not None else "Sonsuz (Yanlış pozitif = 0)"
    return "\n".join(
        [
            "## Bayesci Olasılık Güncellemesi",
            "",
            "| Metrik | Değer | Yüzde |",
            "| :--- | :---: | :---: |",
            f"| Öncelik P(H) (Taban Oranı) | `{res['oncelik']:.4f}` | `%{res['oncelik'] * 100:.2f}` |",
            f"| Duyarlılık P(E\\|H) | `{res['duyarlilik']:.4f}` | `%{res['duyarlilik'] * 100:.2f}` |",
            f"| Yanlış Pozitif P(E\\|¬H) | `{res['yanlis_pozitif']:.4f}` | `%{res['yanlis_pozitif'] * 100:.2f}` |",
            f"| Toplam Kanıt P(E) | `{res['kanit_olasiligi']:.4f}` | `%{res['kanit_olasiligi'] * 100:.2f}` |",
            f"| **Sonsal P(H\\|E)** | **`{res['sonsal']:.4f}`** | **`%{res['sonsal'] * 100:.2f}`** |",
            "",
            f"- **Bayes Faktörü (Likelihood Ratio):** `{bf}`",
        ]
    )


def calculate_expected_value(data: dict[str, Any]) -> dict[str, Any]:
    """Senaryo olasılıklarına göre seçeneklerin Beklenen Değerini (EV) hesaplar."""
    secenekler = data.get("secenekler")
    if not isinstance(secenekler, list) or not secenekler:
        raise ValueError("'secenekler' alanı boş olmayan bir liste olmalıdır.")

    sonuclar: list[dict[str, Any]] = []
    for sec in secenekler:
        ad = str(sec.get("ad", "")).strip()
        if not ad:
            raise ValueError("Her seçeneğin 'ad' alanı dolu olmalıdır.")
        senaryolar = sec.get("senaryolar")
        if not isinstance(senaryolar, list) or not senaryolar:
            raise ValueError(f"'{ad}' için 'senaryolar' boş olamaz.")

        toplam_p = 0.0
        ev = 0.0
        degerler: list[float] = []
        for s in senaryolar:
            p = float(s["olasilik"])
            v = float(s["deger"])
            if not (0.0 <= p <= 1.0):
                raise ValueError(f"'{ad}' senaryo olasılığı 0–1 arasında olmalıdır.")
            toplam_p += p
            ev += p * v
            degerler.append(v)

        if abs(toplam_p - 1.0) > 1e-3:
            raise ValueError(
                f"'{ad}' için senaryo olasılıkları toplamı 1.0 olmalıdır (şu an: {toplam_p:.4f})."
            )

        sonuclar.append(
            {
                "ad": ad,
                "beklenen_deger": round(ev, 4),
                "en_kotu": min(degerler),
                "en_iyi": max(degerler),
            }
        )

    sonuclar.sort(key=lambda x: x["beklenen_deger"], reverse=True)
    return {
        "baslik": str(data.get("baslik", "Beklenen Değer (EV) Analizi")),
        "sonuclar": sonuclar,
    }


def format_ev_markdown(res: dict[str, Any]) -> str:
    """Beklenen Değer analizini Markdown tablosu olarak biçimlendirir."""
    lines = [
        f"## {res['baslik']}",
        "",
        "| Sıra | Seçenek | Beklenen Değer (EV) | En Kötü Senaryo | En İyi Senaryo |",
        "| :---: | :--- | :---: | :---: | :---: |",
    ]
    for idx, s in enumerate(res["sonuclar"], start=1):
        lines.append(
            f"| {idx} | {s['ad']} | **{s['beklenen_deger']:,.2f}** | {s['en_kotu']:,.2f} | {s['en_iyi']:,.2f} |"
        )
    return "\n".join(lines)


def recommend_triage(tur: str, aciliyet: str, geri_donus: str) -> dict[str, Any]:
    """Problem bağlamına göre kök neden, zihinsel model ve karar matrisi paketi önerir."""
    tur_map: dict[str, dict[str, Any]] = {
        "teknik": {
            "kok_neden": ("5 Neden Analizi + Postmortem", "01-kok-neden-analizi/5-neden-analizi.md"),
            "zihinsel_model": ("Ockham'ın Usturası + Pareto/ToC", "02-zihinsel-modeller/ockhamin-usturasi-ve-hanlon.md"),
            "ornek_vaka": "04-vaka-analizleri/vaka-01-dagitik-sistem-gecikme-krizi.md",
        },
        "otonom": {
            "kok_neden": ("Hata Ağacı (FTA) + Ishikawa", "01-kok-neden-analizi/hata-agaci-analizi-fta.md"),
            "zihinsel_model": ("İlk İlkeler (First Principles)", "02-zihinsel-modeller/ilk-ilkeler-first-principles.md"),
            "ornek_vaka": "04-vaka-analizleri/vaka-02-otonom-sistem-sensor-sapmasi.md",
        },
        "organizasyon": {
            "kok_neden": ("Balık Kılçığı (Ishikawa)", "01-kok-neden-analizi/balik-kilcigi-ishikawa.md"),
            "zihinsel_model": ("Kısıtlar Teorisi (ToC) + İkinci Dereceden Düşünme", "02-zihinsel-modeller/pareto-ve-kisitlar-teorisi.md"),
            "ornek_vaka": "04-vaka-analizleri/vaka-03-organizasyonel-teslimat-darbogazi.md",
        },
        "strateji": {
            "kok_neden": ("Pre-Mortem (Ön-Otopsi)", "02-zihinsel-modeller/tersine-muhendislik-inversion.md"),
            "zihinsel_model": ("İkinci Dereceden Düşünme + Fermi Tahmini", "02-zihinsel-modeller/ikinci-dereceden-dusunme-ve-fermi.md"),
            "ornek_vaka": "04-vaka-analizleri/vaka-05-maliyet-patlamasi-ve-ilk-ilkeler.md",
        },
    }
    if tur not in tur_map:
        raise ValueError(f"Geçersiz problem türü: {tur}")
    if aciliyet not in ("yuksek", "orta", "dusuk"):
        raise ValueError(f"Geçersiz aciliyet seviyesi: {aciliyet}")
    if geri_donus not in ("zor", "kolay"):
        raise ValueError(f"Geçersiz geri dönüş değeri: {geri_donus}")

    secim = tur_map[tur]
    if geri_donus == "zor":
        karar_araci = (
            "Tip 1 Karar: Ağırlıklı Karar Matrisi (MCDA) + FMEA Risk Analizi",
            "03-karar-matrisleri/agirlikli-karar-matrisi.md",
        )
    else:
        karar_araci = (
            "Tip 2 Karar: Etki/Efor & RICE Skorlaması + Hızlı Prototip",
            "03-karar-matrisleri/etki-efor-matrisi.md",
        )

    ilk_adim = (
        "Önce 4 Fazlı Kriz Kontrol Listesi ile kanamayı durdur ve kanıtları koru "
        "(03-karar-matrisleri/kriz-ani-kontrol-listesi.md)."
        if aciliyet == "yuksek"
        else "Önce Bilişsel Önyargı taramasını yap ve en az 3 gerçek alternatif üret "
        "(02-zihinsel-modeller/bilissel-onyargilar-rehberi.md)."
    )

    return {
        "girdi": {"tur": tur, "aciliyet": aciliyet, "geri_donus": geri_donus},
        "ilk_adim": ilk_adim,
        "kok_neden": {"ad": secim["kok_neden"][0], "dokuman": secim["kok_neden"][1]},
        "zihinsel_model": {"ad": secim["zihinsel_model"][0], "dokuman": secim["zihinsel_model"][1]},
        "karar_araci": {"ad": karar_araci[0], "dokuman": karar_araci[1]},
        "ornek_vaka": secim["ornek_vaka"],
    }


def format_triage_markdown(res: dict[str, Any]) -> str:
    """Triyaj önerisini Markdown rehbere dönüştürür."""
    g = res["girdi"]
    return "\n".join(
        [
            "## Problem Triyaj ve Metodoloji Önerisi",
            "",
            f"- **Profil:** Tür=`{g['tur']}` · Aciliyet=`{g['aciliyet']}` · Geri Dönüş=`{g['geri_donus']}`",
            f"- **İlk Adım:** {res['ilk_adim']}",
            "",
            "| Katman | Önerilen Araç | Depo Dokümanı |",
            "| :--- | :--- | :--- |",
            f"| Kök Neden | {res['kok_neden']['ad']} | `{res['kok_neden']['dokuman']}` |",
            f"| Zihinsel Model | {res['zihinsel_model']['ad']} | `{res['zihinsel_model']['dokuman']}` |",
            f"| Karar Çerçevesi | {res['karar_araci']['ad']} | `{res['karar_araci']['dokuman']}` |",
            f"| İlgili Vaka | Uçtan Uca Örnek | `{res['ornek_vaka']}` |",
        ]
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="spc_cli.py",
        description="Sistematik Problem Çözme (SPC) araç seti ve depo doğrulayıcı.",
    )
    sub = parser.add_subparsers(dest="komut", required=True)

    p_karar = sub.add_parser("karar", help="Ağırlıklı karar matrisi hesapla")
    p_karar.add_argument("dosya", help="Karar kriter ve seçeneklerini içeren JSON dosyası")
    p_karar.add_argument("--json", action="store_true", dest="as_json", help="JSON çıktısı ver")

    p_rice = sub.add_parser("rice", help="RICE önceliklendirme skoru hesapla")
    p_rice.add_argument("dosya", help="Girişim listesini içeren JSON dosyası")
    p_rice.add_argument("--json", action="store_true", dest="as_json", help="JSON çıktısı ver")

    p_fmea = sub.add_parser("fmea", help="FMEA RPN risk analizi hesapla")
    p_fmea.add_argument("dosya", help="FMEA maddelerini içeren JSON dosyası")
    p_fmea.add_argument("--json", action="store_true", dest="as_json", help="JSON çıktısı ver")

    p_fta = sub.add_parser("fta", help="Hata Ağacı Analizi (FTA) tepe olasılığı hesapla")
    p_fta.add_argument("dosya", help="FTA ağacını içeren JSON dosyası")
    p_fta.add_argument("--json", action="store_true", dest="as_json", help="JSON çıktısı ver")

    p_pareto = sub.add_parser("pareto", help="Pareto (80/20) kümülatif etki analizi yap")
    p_pareto.add_argument("dosya", help="Kalem listesini içeren JSON dosyası")
    p_pareto.add_argument("--json", action="store_true", dest="as_json", help="JSON çıktısı ver")

    p_fermi = sub.add_parser("fermi", help="Geometrik ortalama ile Fermi tahmini yap")
    p_fermi.add_argument(
        "--carpanlar",
        required=True,
        help="Virgülle ayrılmış 'isim:alt:ust' listesi",
    )
    p_fermi.add_argument("--json", action="store_true", dest="as_json", help="JSON çıktısı ver")

    p_bayes = sub.add_parser("bayes", help="Bayesci olasılık güncellemesi P(H|E) hesapla")
    p_bayes.add_argument("--oncelik", type=float, required=True, help="Öncelik / Taban oranı P(H) (0-1)")
    p_bayes.add_argument("--duyarlilik", type=float, required=True, help="Duyarlılık P(E|H) (0-1)")
    p_bayes.add_argument(
        "--yanlis-pozitif",
        type=float,
        required=True,
        dest="yanlis_pozitif",
        help="Yanlış pozitif P(E|¬H) (0-1)",
    )
    p_bayes.add_argument("--json", action="store_true", dest="as_json", help="JSON çıktısı ver")

    p_ev = sub.add_parser("ev", help="Senaryo olasılıklarıyla Beklenen Değer (EV) hesapla")
    p_ev.add_argument("dosya", help="Seçenek ve senaryoları içeren JSON dosyası")
    p_ev.add_argument("--json", action="store_true", dest="as_json", help="JSON çıktısı ver")

    p_triage = sub.add_parser("triage", help="Problem profiline göre metodoloji paketi öner")
    p_triage.add_argument(
        "--tur",
        choices=["teknik", "otonom", "organizasyon", "strateji"],
        required=True,
        help="Problem alanı",
    )
    p_triage.add_argument(
        "--aciliyet",
        choices=["yuksek", "orta", "dusuk"],
        default="orta",
        help="Aciliyet seviyesi (varsayılan: orta)",
    )
    p_triage.add_argument(
        "--geri-donus",
        choices=["zor", "kolay"],
        default="kolay",
        dest="geri_donus",
        help="Kararın geri döndürülebilirliği (varsayılan: kolay)",
    )
    p_triage.add_argument("--json", action="store_true", dest="as_json", help="JSON çıktısı ver")

    p_sablon = sub.add_parser("sablon", help="Markdown analiz/vaka şablonu üret")
    p_sablon.add_argument(
        "tip",
        choices=["5-neden", "postmortem", "vaka", "pre-mortem", "adr", "gameday"],
        help="Üretilecek şablon türü",
    )
    p_sablon.add_argument("--baslik", required=True, help="Doküman başlığı")
    p_sablon.add_argument("--cikti", help="Opsiyonel çıktı dosya yolu")

    p_dogrula = sub.add_parser("dogrula", help="Depo UTF-8 ve Markdown linklerini doğrula")
    p_dogrula.add_argument("--kok", default=".", help="Depo kök dizini (varsayılan: .)")

    return parser


def _emit(result: Any, markdown_fn: Any, as_json: bool) -> None:
    if as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(markdown_fn(result))


def main(argv: list[str] | None = None) -> int:
    _configure_stdio()
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if args.komut == "karar":
            data = _read_json(Path(args.dosya))
            _emit(calculate_weighted_decision(data), format_decision_markdown, args.as_json)
            return 0

        if args.komut == "rice":
            data = _read_json(Path(args.dosya))
            _emit(calculate_rice(data), format_rice_markdown, args.as_json)
            return 0

        if args.komut == "fmea":
            data = _read_json(Path(args.dosya))
            _emit(calculate_fmea(data), format_fmea_markdown, args.as_json)
            return 0

        if args.komut == "fta":
            data = _read_json(Path(args.dosya))
            _emit(calculate_fta(data), format_fta_markdown, args.as_json)
            return 0

        if args.komut == "pareto":
            data = _read_json(Path(args.dosya))
            _emit(calculate_pareto(data), format_pareto_markdown, args.as_json)
            return 0

        if args.komut == "fermi":
            _emit(calculate_fermi(args.carpanlar), format_fermi_markdown, args.as_json)
            return 0

        if args.komut == "bayes":
            _emit(
                calculate_bayes(args.oncelik, args.duyarlilik, args.yanlis_pozitif),
                format_bayes_markdown,
                args.as_json,
            )
            return 0

        if args.komut == "ev":
            data = _read_json(Path(args.dosya))
            _emit(calculate_expected_value(data), format_ev_markdown, args.as_json)
            return 0

        if args.komut == "triage":
            _emit(
                recommend_triage(args.tur, args.aciliyet, args.geri_donus),
                format_triage_markdown,
                args.as_json,
            )
            return 0

        if args.komut == "sablon":
            content = generate_template(args.tip, args.baslik)
            if args.cikti:
                out_path = Path(args.cikti)
                out_path.parent.mkdir(parents=True, exist_ok=True)
                out_path.write_text(content, encoding="utf-8")
                print(f"Şablon oluşturuldu: {out_path}")
            else:
                print(content)
            return 0

        if args.komut == "dogrula":
            root = Path(args.kok)
            errors = validate_repo(root)
            if errors:
                print(f"Doğrulama başarısız ({len(errors)} hata):", file=sys.stderr)
                for err in errors:
                    print(f"  - {err}", file=sys.stderr)
                return 1
            md_count = sum(1 for p in root.resolve().rglob("*.md") if ".git" not in p.parts)
            print(f"Doğrulama başarılı: {md_count} Markdown dosyası ve tüm bağlantılar geçerli.")
            return 0

    except (FileNotFoundError, ValueError, json.JSONDecodeError) as exc:
        print(f"Hata: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
