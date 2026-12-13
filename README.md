# qr-gemini-generator

**English** | [Espanol](README.es.md) | [中文](README.zh.md)

Deterministic local QR code generator from entries configured in `links.json`, with safe input validation, stable filenames, and Human-in-the-Loop (**HITL**) oversight.

## Documentation (in order)
1. [Explanatory Guide](./docs/EXPLANATORY_GUIDE.md)
2. [Issues and Improvements](./docs/ERRORS_AND_IMPROVEMENTS.md)
3. [Tests and Measurements](./docs/TESTS_AND_MEASUREMENTS.md)

## Architecture and Security
- [Architecture](ARCHITECTURE.md) — Input validation, safe filename normalization, and SHA-256 collision handling.
- [Security Policy](SECURITY.md) — Threat model, defensive controls, and HITL verification workflow.

## Requirements & Quick Start
- Python 3.10+ and dependencies from `requirements.txt` (`pip install -r requirements.txt`).
- Run `python generate_qrs.py` and verify outputs with `python -m unittest discover -s tests -v`.

## Scope & HITL
- Official trilingual set: `README.md` (EN), `README.es.md` (ES), and `README.zh.md` (ZH).
- Validates HTTP(S) URLs, normalizes safe filenames with fallback, and avoids order-dependent collisions on duplicate names.
- Always verify target URLs and generated QR assets under **HITL** before publishing.

## Author and Contact
**Cris Díaz** (`@Cris-Diaz-EP`)
- GitHub: https://github.com/Cris-Diaz-EP
- **Direct contact:** [azimut.protocol@proton.me](mailto:azimut.protocol@proton.me)

Copyright (c) 2026 Cris Díaz. **All rights reserved.** See [LICENSE](LICENSE).