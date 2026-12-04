import json
import sys
import tempfile
import unittest
from pathlib import Path

ARACLAR_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = ARACLAR_DIR.parent
if str(ARACLAR_DIR) not in sys.path:
    sys.path.insert(0, str(ARACLAR_DIR))

import spc_cli  # noqa: E402


class TestSpcCli(unittest.TestCase):
    def test_weighted_decision_normalization_and_margin(self) -> None:
        data = {
            "baslik": "Test Kararı",
            "kriterler": [
                {"ad": "Hız", "agirlik": 60},
                {"ad": "Maliyet", "agirlik": 40},
            ],
            "secenekler": [
                {"ad": "A", "puanlar": {"Hız": 5, "Maliyet": 4}},
                {"ad": "B", "puanlar": {"Hız": 3, "Maliyet": 4}},
            ],
        }
        res = spc_cli.calculate_weighted_decision(data)
        self.assertEqual(res["sonuclar"][0]["ad"], "A")
        self.assertAlmostEqual(res["sonuclar"][0]["skor"], 4.6, places=3)
        self.assertAlmostEqual(res["sonuclar"][1]["skor"], 3.4, places=3)
        self.assertFalse(res["hassas_mi"])

    def test_weighted_decision_sensitivity_warning(self) -> None:
        data = {
            "kriterler": [{"ad": "K1", "agirlik": 1}],
            "secenekler": [
                {"ad": "A", "puanlar": {"K1": 5.0}},
                {"ad": "B", "puanlar": {"K1": 4.9}},
            ],
        }
        res = spc_cli.calculate_weighted_decision(data)
        self.assertTrue(res["hassas_mi"])

    def test_weighted_decision_invalid_weight_raises(self) -> None:
        data = {
            "kriterler": [{"ad": "K1", "agirlik": 0}],
            "secenekler": [{"ad": "A", "puanlar": {"K1": 3}}],
        }
        with self.assertRaises(ValueError):
            spc_cli.calculate_weighted_decision(data)

    def test_rice_calculation_and_sorting(self) -> None:
        data = {
            "girisimler": [
                {"ad": "Düşük", "erisim": 100, "etki": 1, "guven": 50, "efor": 5},
                {"ad": "Yüksek", "erisim": 1000, "etki": 2, "guven": 0.9, "efor": 1},
            ]
        }
        rows = spc_cli.calculate_rice(data)
        self.assertEqual(rows[0]["ad"], "Yüksek")
        self.assertEqual(rows[0]["skor"], 1800.0)
        self.assertEqual(rows[1]["skor"], 10.0)

    def test_rice_zero_effort_raises(self) -> None:
        with self.assertRaises(ValueError):
            spc_cli.calculate_rice([{"ad": "X", "erisim": 10, "etki": 1, "guven": 1, "efor": 0}])

    def test_fmea_rpn_and_thresholds(self) -> None:
        data = {
            "maddeler": [
                {"bilesen": "DB", "hata_turu": "Kilit", "siddet": 9, "olasilik": 5, "tespit": 5},
                {"bilesen": "Log", "hata_turu": "Gecikme", "siddet": 2, "olasilik": 3, "tespit": 2},
            ]
        }
        rows = spc_cli.calculate_fmea(data)
        self.assertEqual(rows[0]["rpn"], 225)
        self.assertEqual(rows[0]["seviye"], "Kritik")
        self.assertTrue(rows[0]["yuksek_siddet_uyarisi"])
        self.assertEqual(rows[1]["rpn"], 12)
        self.assertEqual(rows[1]["seviye"], "Düşük")

    def test_fmea_out_of_range_raises(self) -> None:
        with self.assertRaises(ValueError):
            spc_cli.calculate_fmea(
                [{"bilesen": "API", "hata_turu": "Hata", "siddet": 11, "olasilik": 1, "tespit": 1}]
            )

    def test_fermi_geometric_mean(self) -> None:
        res = spc_cli.calculate_fermi("A:10:1000,B:4:16")
        # sqrt(10*1000)=100, sqrt(4*16)=8 => 800
        self.assertAlmostEqual(res["nokta_tahmini"], 800.0, places=4)
        self.assertAlmostEqual(res["alt_sinir"], 40.0, places=4)
        self.assertAlmostEqual(res["ust_sinir"], 16000.0, places=4)

    def test_fermi_invalid_bounds_raises(self) -> None:
        with self.assertRaises(ValueError):
            spc_cli.calculate_fermi("A:100:10")

    def test_generate_template_types(self) -> None:
        for tip in ("5-neden", "postmortem", "vaka", "pre-mortem"):
            text = spc_cli.generate_template(tip, "Örnek Başlık", tarih="2026-12-03")
            self.assertIn("Örnek Başlık", text)
            self.assertIn("2026-12-03", text)

    def test_slugify_turkish_heading(self) -> None:
        self.assertEqual(
            spc_cli.slugify_heading("5 Aşamalı Problem Çözme Döngüsü"),
            "5-aşamalı-problem-çözme-döngüsü",
        )
        self.assertEqual(
            spc_cli.slugify_heading("İkinci Dereceden Düşünme"),
            "ikinci-dereceden-düşünme",
        )

    def test_validate_repo_detects_broken_link_and_bom(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for d in spc_cli.ZORUNLU_DIZINLER:
                (root / d).mkdir()
            (root / "LICENSE").write_text("MIT", encoding="utf-8")
            (root / "README.md").write_bytes(
                b"\xef\xbb\xbf" + "# Başlık\n\n[Kırık](olmayan.md)\n".encode("utf-8")
            )
            errors = spc_cli.validate_repo(root)
            self.assertTrue(any("BOM" in e for e in errors))
            self.assertTrue(any("olmayan.md" in e for e in errors))

    def test_example_json_files_execute_cleanly(self) -> None:
        ornekler = ARACLAR_DIR / "ornekler"
        karar_data = json.loads((ornekler / "karar_ornegi.json").read_text(encoding="utf-8"))
        rice_data = json.loads((ornekler / "rice_ornegi.json").read_text(encoding="utf-8"))
        fmea_data = json.loads((ornekler / "fmea_ornegi.json").read_text(encoding="utf-8"))
        fta_data = json.loads((ornekler / "fta_ornegi.json").read_text(encoding="utf-8"))
        pareto_data = json.loads((ornekler / "pareto_ornegi.json").read_text(encoding="utf-8"))

        self.assertEqual(spc_cli.calculate_weighted_decision(karar_data)["sonuclar"][0]["ad"], "RabbitMQ")
        self.assertEqual(spc_cli.calculate_rice(rice_data)[0]["skor"], 9000.0)
        self.assertEqual(spc_cli.calculate_fmea(fmea_data)[0]["rpn"], 378)
        fta_res = spc_cli.calculate_fta(fta_data)
        self.assertAlmostEqual(fta_res["tepe_olasilik"], 0.0035962, places=6)
        self.assertIn("Motor Fren Arızası", fta_res["spof_list"])
        pareto_res = spc_cli.calculate_pareto(pareto_data)
        self.assertEqual(pareto_res["kritik_sayisi"], 3)

    def test_fta_and_pareto_edge_cases(self) -> None:
        fta = spc_cli.calculate_fta(
            {
                "ad": "Kök",
                "kapi": "VE",
                "cocuklar": [
                    {"ad": "A", "olasilik": 0.1},
                    {"ad": "B", "olasilik": 0.2},
                ],
            }
        )
        self.assertAlmostEqual(fta["tepe_olasilik"], 0.02, places=6)
        self.assertEqual(fta["spof_list"], [])

        with self.assertRaises(ValueError):
            spc_cli.calculate_fta({"ad": "X", "olasilik": 1.5})

        with self.assertRaises(ValueError):
            spc_cli.calculate_pareto([{"ad": "A", "deger": -1}])

    def test_actual_repository_passes_validation(self) -> None:
        errors = spc_cli.validate_repo(REPO_ROOT)
        self.assertEqual(errors, [], f"Depo doğrulama hataları: {errors}")


if __name__ == "__main__":
    unittest.main()
