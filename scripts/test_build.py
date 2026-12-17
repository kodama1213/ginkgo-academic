"""Regression checks for published pages and the document catalog."""
import json
import tempfile
import unittest
from pathlib import Path

from build import Catalog, ROOT, read, render

class BuildTests(unittest.TestCase):
    def test_published_pages_match_sources(self):
        cfg = json.loads(read(ROOT / "src" / "paginas.json"))
        for page in cfg["pages"]:
            with self.subTest(page=page["id"]):
                self.assertEqual((ROOT / page["output"]).read_bytes(), render(page))

    def test_catalog_change_updates_library_and_unit(self):
        data = json.loads(read(ROOT / "src/cursos/tcm/datos/documentos.json"))
        data["documents"].append({
            "id": "TEST_ONLY_NO_REAL_DRIVE_FILE",
            "group": "Práctica",
            "topic": "balances",
            "topic_label": "Balance de materia y energía",
            "title": "Documento <de prueba>",
            "type": "PDF",
        })
        data["unit_order"]["1"].append("TEST_ONLY_NO_REAL_DRIVE_FILE")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "catalog.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            catalog = Catalog(path)
            self.assertIn("Documento &lt;de prueba&gt;", catalog.value("cards"))
            self.assertIn("Documento &lt;de prueba&gt;", catalog.value("unit_viewer:1"))
            self.assertEqual(catalog.value("count"), str(len(data["documents"])))
            self.assertIn(f'{len(data["unit_order"]["1"])} PDF', catalog.value("unit_viewer:1"))
            self.assertEqual(catalog.value("topic_count:balances"), str(sum(
                d["topic"] == "balances" for d in data["documents"])))
            data["unit_order"]["1"].pop()
            path.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(ValueError):
                Catalog(path)

if __name__ == "__main__":
    unittest.main()
