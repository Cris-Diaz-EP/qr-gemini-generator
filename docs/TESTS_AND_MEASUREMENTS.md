[<- Back to Home](../README.md) | [Previous: Issues and Improvements](./ERRORS_AND_IMPROVEMENTS.md)

# Tests and Measurements: `qr-gemini-generator`

Unit test runs and recorded measurements for `qr-gemini-generator`.

## 1. Test Command & Recorded Measurements
- Suite: `tests/test_generate_qrs.py` (4 unit tests via `python -m unittest discover -s tests -v`).
- Recorded run (10-12-2026): `Ran 4 tests in 0.086s - OK` (prior: `0.132s`).
- Local generation run (10-12-2026): 2 generated files, 0 errors (`qrs/sample_site.png` and `qrs/sample_documentation.png`).

## 2. Verification Criteria
- All 4 unit tests pass (`OK`), invalid inputs fail/skip safely, and final assets pass **HITL** review.

---
[<- Back to Home](../README.md) | [Previous: Issues and Improvements](./ERRORS_AND_IMPROVEMENTS.md)
