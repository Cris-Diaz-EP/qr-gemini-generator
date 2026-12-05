import json
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

import generate_qrs


class SafeFilenameTests(unittest.TestCase):
    def test_normalizes_name_and_uses_fallback_when_empty(self):
        self.assertEqual(generate_qrs.safe_filename("  Mi Sitio! "), "mi_sitio")
        self.assertEqual(generate_qrs.safe_filename(" !!! ", "enlace_1"), "enlace_1")


class GeneratorTests(unittest.TestCase):
    def run_generator(self, root: Path, links):
        (root / "links.json").write_text(
            json.dumps({"links": links}), encoding="utf-8"
        )
        output = StringIO()
        with patch.object(generate_qrs, "ROOT", root), redirect_stdout(output):
            generate_qrs.main()
        return output.getvalue()

    def test_duplicate_names_have_order_independent_filenames(self):
        links = [
            {"name": "Mi sitio", "url": "https://example.com/uno"},
            {"name": "Mi sitio", "url": "https://example.com/dos"},
        ]
        with tempfile.TemporaryDirectory() as first_dir, tempfile.TemporaryDirectory() as second_dir:
            first_root = Path(first_dir)
            second_root = Path(second_dir)
            self.run_generator(first_root, links)
            self.run_generator(second_root, list(reversed(links)))

            first_files = {path.name for path in (first_root / "qrs").glob("*.png")}
            second_files = {path.name for path in (second_root / "qrs").glob("*.png")}

        self.assertEqual(first_files, second_files)
        self.assertEqual(len(first_files), 2)

    def test_invalid_urls_are_reported_and_skipped(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output = self.run_generator(
                Path(temp_dir),
                [
                    {"name": "Sin esquema", "url": "example.com"},
                    {"name": "Vacío", "url": ""},
                ],
            )
            generated = list((Path(temp_dir) / "qrs").glob("*.png"))

        self.assertIn("Errores (2)", output)
        self.assertIn("URL HTTP(S) inválida o vacía", output)
        self.assertEqual(generated, [])

    def test_malformed_json_exits_with_clear_message(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "links.json").write_text('{"links": [}', encoding="utf-8")
            with patch.object(generate_qrs, "ROOT", root):
                with self.assertRaisesRegex(SystemExit, "JSON inválido"):
                    generate_qrs.main()


if __name__ == "__main__":
    unittest.main()
