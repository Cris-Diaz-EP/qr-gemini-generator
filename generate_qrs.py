#!/usr/bin/env python3
"""Generate one QR code PNG for each valid HTTP(S) link in links.json."""

import hashlib
import json
import re
from pathlib import Path
from urllib.parse import urlparse

import qrcode


ROOT = Path(__file__).resolve().parent


def safe_filename(value: str, fallback: str = "enlace") -> str:
    """Return a filesystem-friendly filename component."""
    name = re.sub(r"[^a-z0-9_-]+", "_", value.strip().lower()).strip("_-")
    return (name or fallback)[:80]


def main() -> None:
    config_file = ROOT / "links.json"
    out_dir = ROOT / "qrs"

    try:
        data = json.loads(config_file.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise SystemExit(f"Configuration file not found: {config_file}") from exc
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Invalid JSON in {config_file}: {exc}") from exc

    links = data.get("links") if isinstance(data, dict) else None
    if not isinstance(links, list):
        raise SystemExit('links.json must contain a "links" list.')

    valid_links = []
    errors = []
    for index, item in enumerate(links, start=1):
        if not isinstance(item, dict):
            errors.append((index, "expected an object with name and URL"))
            continue

        url = item.get("url", "")
        name = item.get("name", "enlace")
        if not isinstance(url, str) or not isinstance(name, str):
            errors.append((index, "name and URL must be strings"))
            continue

        url = url.strip()
        try:
            parsed = urlparse(url)
            port = parsed.port
            valid_port = port is None or (1 <= port <= 65535)
            valid_url = (
                parsed.scheme in {"http", "https"}
                and bool(parsed.netloc)
                and bool(parsed.hostname)
                and valid_port
            )
        except ValueError:
            valid_url = False
        if not valid_url:
            errors.append((index, "invalid or empty HTTP(S) URL"))
            continue

        base = safe_filename(name)
        valid_links.append({"index": index, "name": name, "url": url, "base": base})

    base_counts = {}
    for item in valid_links:
        base_counts[item["base"]] = base_counts.get(item["base"], 0) + 1

    out_dir.mkdir(exist_ok=True)
    generated = []
    generated_paths = {}

    for item in valid_links:
        base = item["base"]
        if base_counts[base] > 1:
            key = f'{item["name"].strip().casefold()}\0{item["url"]}'
            suffix = hashlib.sha256(key.encode("utf-8")).hexdigest()[:12]
            filename = f"{base}_{suffix}.png"
        else:
            filename = f"{base}.png"

        output_path = out_dir / filename
        relative_path = output_path.relative_to(ROOT).as_posix()
        if filename in generated_paths:
            errors.append((item["index"], f"duplicate entry; was already generated {relative_path}"))
            continue

        qrcode.make(item["url"]).save(output_path)
        generated_paths[filename] = item["index"]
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
