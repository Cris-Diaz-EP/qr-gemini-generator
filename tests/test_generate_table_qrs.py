import json
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

from PIL import Image

import generate_table_qrs


class TableGeneratorTests(unittest.TestCase):
    def run_table_generator(self, root: Path, records):
        (root / "records.json").write_text(
            json.dumps({"records": records}), encoding="utf-8"
        )
        output = StringIO()
        with patch.object(generate_table_qrs, "ROOT", root), redirect_stdout(output):
            generate_table_qrs.main()
        return output.getvalue()

    def test_generates_vcard_qr_with_centered_emblem(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            output = self.run_table_generator(
                root,
                [
                    {
                        "name_or_company": "North Electric",
                        "service_or_address": "Electrical Service / Main St 10",
                        "contact_number": "+1 555 0100",
                        "email": "contact@example.com",
                        "website_or_link": "https://example.com",
                    }
                ],
            )
            png_path = root / "qrs" / "north_electric.png"
            self.assertIn("Generated files (1)", output)
            self.assertIn("Errors (0)", output)
            self.assertTrue(png_path.exists())
            with Image.open(png_path) as img:
                self.assertGreater(img.width, 0)
                self.assertEqual(img.width, img.height)

    def test_rejects_invalid_email_and_url(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output = self.run_table_generator(
                Path(temp_dir),
                [
                    {
                        "name_or_company": "Bad Email",
                        "service_or_address": "Support",
                        "contact_number": "+1 555 0199",
                        "email": "not-an-email",
                        "website_or_link": "https://example.com",
                    },
                    {
                        "name_or_company": "Bad URL",
                        "service_or_address": "Support",
                        "contact_number": "+1 555 0199",
                        "email": "ok@example.com",
                        "website_or_link": "ftp://example.com",
                    },
                ],
            )
            generated = list((Path(temp_dir) / "qrs").glob("*.png"))
            self.assertIn("Errors (2)", output)
            self.assertEqual(generated, [])

    def test_vcard_sanitizes_control_chars(self):
        payload = generate_table_qrs.build_vcard(
            {
                "name_or_company": "Acme\nINJECT",
                "service_or_address": "Web;Ops\r\nLine2",
                "contact_number": "+1 555 0123",
                "email": "ops@acme.test",
                "website_or_link": "https://acme.test",
            }
        )
        self.assertIn("FN:Acme INJECT\n", payload)
        self.assertIn("NOTE:Web\\;Ops Line2", payload)


if __name__ == "__main__":
    unittest.main()
