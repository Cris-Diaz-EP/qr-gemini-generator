# Security Policy: qr-gemini-generator

## 1. Threat Model & Controls
- **Untrusted schemes / malformed URLs:** Rejects non-http/https schemes or missing hosts; logs item error without crashing valid entries.
- **Path traversal / unsafe characters:** Strips unsafe characters and directory separators via safe_filename and writes only inside qrs/.
- **Human-in-the-Loop (HITL):** Never treat generated QR codes as verified for production or public distribution without human review.

## 2. Reporting
Report security concerns privately to zimut.protocol@proton.me.