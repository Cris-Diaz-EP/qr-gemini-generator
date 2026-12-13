#!/usr/bin/env python3
"""Generate vCard QR PNGs with high error correction and a centered emblem."""

import hashlib
import json
import re
from pathlib import Path
from urllib.parse import urlparse

import qrcode
from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parent
REQUIRED_FIELDS = (
    "name_or_company",
    "service_or_address",
    "contact_number",
    "email",
    "website_or_link",
)


def safe_filename(value: str, fallback: str = "record") -> str:
    """Return a filesystem-friendly filename component."""
    name = re.sub(r"[^a-z0-9_-]+", "_", value.strip().lower()).strip("_-")
    return (name or fallback)[:80]


def sanitize_vcard_value(value: str) -> str:
    """Strip control characters and normalize whitespace for vCard fields."""
    cleaned = re.sub(r"[\r\n\x00-\x1f\x7f]+", " ", value).strip()
    return cleaned.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,")


def is_valid_http_url(url: str) -> bool:
    """Validate HTTP(S) URL scheme, host, and optional TCP port range."""
    try:
        parsed = urlparse(url.strip())
        port = parsed.port
        valid_port = port is None or (1 <= port <= 65535)
        return (
            parsed.scheme in {"http", "https"}
            and bool(parsed.netloc)
            and bool(parsed.hostname)
            and valid_port
        )
    except ValueError:
        return False


def build_vcard(record: dict) -> str:
    """Build a standard vCard 3.0 payload from the five table fields."""
    org_or_name = sanitize_vcard_value(record["name_or_company"])
    service_or_addr = sanitize_vcard_value(record["service_or_address"])
    phone = sanitize_vcard_value(record["contact_number"])
    email = sanitize_vcard_value(record["email"])
    url = record["website_or_link"].strip()

    lines = [
        "BEGIN:VCARD",
        "VERSION:3.0",
        f"N:;{org_or_name};;;",
        f"FN:{org_or_name}",
        f"ORG:{org_or_name}",
        f"NOTE:{service_or_addr}",
        f"TEL;TYPE=WORK,VOICE:{phone}",
        f"EMAIL;TYPE=INTERNET:{email}",
        f"URL:{url}",
        "END:VCARD",
    ]
    return "\n".join(lines)


def apply_center_emblem(qr_img: Image.Image, emblem_ratio: float = 0.18) -> Image.Image:
    """Draw a clean centered diamond emblem with a quiet margin on a high-EC QR."""
    rgba = qr_img.convert("RGBA")
    width, height = rgba.size
    emblem_size = max(16, int(min(width, height) * emblem_ratio))
    pad = max(4, emblem_size // 5)
    badge_size = emblem_size + pad * 2

    badge = Image.new("RGBA", (badge_size, badge_size), (255, 255, 255, 255))
    draw = ImageDraw.Draw(badge)
    cx = badge_size // 2
    cy = badge_size // 2
    half = emblem_size // 2

    diamond = [(cx, cy - half), (cx + half, cy), (cx, cy + half), (cx - half, cy)]
    draw.polygon(diamond, fill=(17, 24, 39, 255), outline=(17, 24, 39, 255))

    inner_half = max(2, half // 2)
    inner_diamond = [
        (cx, cy - inner_half),
        (cx + inner_half, cy),
        (cx, cy + inner_half),
        (cx - inner_half, cy),
    ]
    draw.polygon(inner_diamond, fill=(255, 255, 255, 255))

    paste_x = (width - badge_size) // 2
    paste_y = (height - badge_size) // 2
    rgba.paste(badge, (paste_x, paste_y), badge)
    return rgba.convert("RGB")


def main() -> None:
    config_file = ROOT / "records.json"
    out_dir = ROOT / "qrs"

    try:
        data = json.loads(config_file.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise SystemExit(f"Configuration file not found: {config_file}") from exc
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Invalid JSON in {config_file}: {exc}") from exc

    records = data.get("records") if isinstance(data, dict) else None
    if not isinstance(records, list):
        raise SystemExit('records.json must contain a "records" list.')

    valid_records = []
    errors = []
    for index, item in enumerate(records, start=1):
        if not isinstance(item, dict):
            errors.append((index, "expected an object with record fields"))
            continue

        if not all(isinstance(item.get(field), str) for field in REQUIRED_FIELDS):
            errors.append((index, "all five record fields must be strings"))
            continue

        if not all(item[field].strip() for field in REQUIRED_FIELDS):
            errors.append((index, "all five record fields must be non-empty"))
            continue

        if "@" not in item["email"].strip() or "." not in item["email"].split("@")[-1]:
            errors.append((index, "invalid email address"))
            continue

        if not is_valid_http_url(item["website_or_link"]):
            errors.append((index, "invalid HTTP(S) website or link"))
            continue

        base = safe_filename(item["name_or_company"])
        valid_records.append({"index": index, "item": item, "base": base})

    base_counts = {}
    for entry in valid_records:
        base_counts[entry["base"]] = base_counts.get(entry["base"], 0) + 1

    out_dir.mkdir(exist_ok=True)
    generated = []
    generated_paths = {}

    for entry in valid_records:
        base = entry["base"]
        item = entry["item"]
        payload = build_vcard(item)
        if base_counts[base] > 1:
            digest_input = f'{item["name_or_company"].strip().casefold()}\0{payload}'
            suffix = hashlib.sha256(digest_input.encode("utf-8")).hexdigest()[:12]
            filename = f"{base}_{suffix}.png"
        else:
            filename = f"{base}.png"

        output_path = out_dir / filename
        relative_path = output_path.relative_to(ROOT).as_posix()
        if filename in generated_paths:
            errors.append((entry["index"], f"duplicate entry; was already generated {relative_path}"))
            continue

        qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H)
        qr.add_data(payload)
        qr.make(fit=True)
        qr_img = qr.make_image(fill_color="black", back_color="white").get_image()
        final_img = apply_center_emblem(qr_img)
        final_img.save(output_path)

        generated_paths[filename] = entry["index"]
        generated.append(relative_path)

    print("Summary:")
    print(f"- Generated files ({len(generated)}):")
    if generated:
        for path in generated:
            print(f"  - {path}")
    else:
        print("  - None")

    print(f"- Errors ({len(errors)}):")
    if errors:
        for index, message in errors:
            print(f"  - Item {index}: {message}")
    else:
        print("  - None")


if __name__ == "__main__":
    main()
