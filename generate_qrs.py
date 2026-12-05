#!/usr/bin/env python3
"""Generate one QR code PNG for each valid HTTP(S) link in links.json."""

import json
import re
from pathlib import Path
from urllib.parse import urlparse

import qrcode


ROOT = Path(__file__).resolve().parent


def safe_filename(value: str, fallback: str = "enlace") -> str:
    name = re.sub(r"[^a-z0-9_-]+", "_", value.strip().lower()).strip("_-")
    return name or fallback


def main() -> None:
    config_file = ROOT / "links.json"
    out_dir = ROOT / "qrs"

    try:
        data = json.loads(config_file.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise SystemExit(f"No se encontró el archivo de configuración: {config_file}") from exc
    except json.JSONDecodeError as exc:
        raise SystemExit(f"JSON inválido en {config_file}: {exc}") from exc

    links = data.get("links") if isinstance(data, dict) else None
    if not isinstance(links, list):
        raise SystemExit('El archivo links.json debe contener una lista "links".')

    out_dir.mkdir(exist_ok=True)
    generated = 0

    for index, item in enumerate(links, start=1):
        if not isinstance(item, dict):
            print(f"Omitido el elemento {index}: se esperaba un objeto.")
            continue

        url = item.get("url", "")
        name = item.get("name", "enlace")
        if not isinstance(url, str) or not isinstance(name, str):
            print(f"Omitido el elemento {index}: nombre y URL deben ser texto.")
            continue

        url = url.strip()
        parsed = urlparse(url)
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            print(f"Omitido el elemento {index}: URL HTTP(S) inválida o vacía.")
            continue

        filename = safe_filename(name, f"enlace_{index}")
        output_path = out_dir / f"{filename}.png"
        if output_path.exists():
            output_path = out_dir / f"{filename}_{index}.png"

        qrcode.make(url).save(output_path)
        print(f"QR generado: {output_path.relative_to(ROOT)}")
        generated += 1

    print(f"Listo: {generated} código(s) QR generado(s).")


if __name__ == "__main__":
    main()
