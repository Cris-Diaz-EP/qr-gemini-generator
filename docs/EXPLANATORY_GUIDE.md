[<- Back to Home](../README.md) | [Next: Issues and Improvements ->](./ERRORS_AND_IMPROVEMENTS.md)

# Explanatory Guide: `qr-gemini-generator`

Practical guide to local QR code generation, structured table records, high error-correction emblems, and Human-in-the-Loop (**HITL**) review in `qr-gemini-generator`.

## 1. Purpose and Local Workflows
1. Configure HTTP(S) links in `links.json` for standard link QRs or structured five-field records in `records.json` for vCard QRs.
2. Install dependencies with `pip install -r requirements.txt` and run `python generate_qrs.py` or `python generate_table_qrs.py`.
3. Inspect generated PNG files, verify high-EC center emblem readability, and confirm destinations under **HITL** before sharing.

---
[<- Back to Home](../README.md) | [Next: Issues and Improvements ->](./ERRORS_AND_IMPROVEMENTS.md)