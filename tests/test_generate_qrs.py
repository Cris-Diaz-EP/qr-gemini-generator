import hashlib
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
            {"name": "My site", "url": "https://example.com/uno"},
            {"name": "My site", "url": "https://example.com/dos"},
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
                    {"name": "No scheme", "url": "example.com"},
                    {"name": "Empty", "url": ""},
                    {"name": "Bad port", "url": "https://example.com:99999/test"},
                ],
            )
            generated = {path.name for path in (Path(temp_dir) / "qrs").glob("*.png")}

        self.assertIn("Errors (2)", output)
        self.assertIn("invalid or empty HTTP(S) URL", output)
        self.assertEqual(generated, {"bad_port.png"})

    def test_non_dict_and_non_string_entries_are_reported(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output = self.run_generator(
                Path(temp_dir),
                [
                    "not-a-dict",
                    {"name": 123, "url": "https://example.com"},
                    {"name": "Valid", "url": "https://example.com/ok"},
                ],
            )
            generated = [path.name for path in (Path(temp_dir) / "qrs").glob("*.png")]

        self.assertIn("Generated files (1)", output)
        self.assertIn("Errors (2)", output)
        self.assertEqual(generated, ["valid.png"])

    def test_sha256_suffix_collision_is_reported(self):
        links = [
            {"name": "Dup", "url": "https://example.com/a"},
            {"name": "Dup", "url": "https://example.com/b"},
        ]
        real_sha256 = hashlib.sha256

        class FakeDigest:
            def hexdigest(self):
                return "deadbeef0000111122223333"

        def fake_sha256(_payload):
            return FakeDigest()

        with tempfile.TemporaryDirectory() as temp_dir:
            with patch.object(generate_qrs.hashlib, "sha256", side_effect=fake_sha256):
                output = self.run_generator(Path(temp_dir), links)
            generated = [path.name for path in (Path(temp_dir) / "qrs").glob("*.png")]

        self.assertIsNotNone(real_sha256(b"check"))
        self.assertIn("Generated files (1)", output)
        self.assertIn("Errors (1)", output)
        self.assertIn("duplicate entry", output)
        self.assertEqual(generated, ["dup_deadbeef0000.png"])

    def test_malformed_json_exits_with_clear_message(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "links.json").write_text('{"links": [}', encoding="utf-8")
            with patch.object(generate_qrs, "ROOT", root):
                with self.assertRaisesRegex(SystemExit, "Invalid JSON"):
                    generate_qrs.main()


if __name__ == "__main__":
    unittest.main()
