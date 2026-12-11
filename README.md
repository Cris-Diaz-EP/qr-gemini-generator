# qr-gemini-generator

Deterministic local QR code generator from entries configured in `links.json`, with safe input validation, stable filenames, and Human-in-the-Loop (**HITL**) oversight.

## Documentation (in order)
1. [Explanatory Guide](./docs/GUIA_EXPLICATIVA.md)
2. [Issues and Improvements](./docs/ERRORES_Y_MEJORAS.md)
3. [Tests and Measurements](./docs/PRUEBAS_Y_MEDICIONES.md)

## Requirements & Quick Start
- Python 3.10+ and dependencies from `requirements.txt` (`pip install -r requirements.txt`).
- Run `python generate_qrs.py` and verify outputs with `python -m unittest discover -s tests -v`.

## Scope & HITL
- Validates HTTP(S) URLs, normalizes safe filenames with fallback, and avoids order-dependent collisions on duplicate names.
- Always verify target URLs and generated QR assets under **HITL** before publishing.

## Author and Contact
**Cristian Felipe González Díaz** (`@Cris-Diaz-EP`)
- GitHub: https://github.com/Cris-Diaz-EP
- LinkedIn: https://www.linkedin.com/in/cristian-gonzalez-diaz-azimut/
- Email: azimut.protocol@proton.me

Copyright (c) 2026 Cristian Felipe González Díaz. **All rights reserved.** See [LICENSE](LICENSE).
