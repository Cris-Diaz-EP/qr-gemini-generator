# qr-gemini-generator — Local Deterministic QR Generator

**English** | [Español](README.es.md) | [中文](README.zh.md)

Local deterministic QR code generator with strict input validation, safe filename normalization, structured table vCard generation with a centered emblem under high error correction (**H**), and Human-in-the-Loop (**HITL**) verification.

## Documentation Index
1. [Explanatory Guide](./docs/EXPLANATORY_GUIDE.md)
2. [Issues and Improvements](./docs/ERRORS_AND_IMPROVEMENTS.md)
3. [Tests and Measurements](./docs/TESTS_AND_MEASUREMENTS.md)

## Architecture and Security
- [Architecture](ARCHITECTURE.md) — Input validation, safe filenames, order-independent SHA-256 collision resolution, and vCard emblem rendering.
- [Security](SECURITY.md) — Threat model, defensive controls, and HITL verification workflow.

## Requirements and Quick Start
- Python 3.10+ and dependencies from `requirements.txt` (`pip install -r requirements.txt`).
- Run `python generate_qrs.py` for `links.json` or `python generate_table_qrs.py` for five-field table records in `records.json`.
- Run `python -m unittest discover -s tests -v` to execute the test suite.

## Scope and HITL
- Trilingual documentation set: `README.md` (EN), `README.es.md` (ES), and `README.zh.md` (ZH).
- Validates HTTP(S) URLs, sanitizes vCard fields, and generates centered emblems at `ERROR_CORRECT_H`.
- Always verify generated QR PNGs and target destinations under **HITL** before distribution.

## Author and Contact
**Cris Díaz** (`@Cris-Diaz-EP`)

- **Direct contact:** [azimut.protocol@proton.me](mailto:azimut.protocol@proton.me)

Copyright (c) 2026 Cris Díaz. All rights reserved. See [LICENSE](LICENSE).