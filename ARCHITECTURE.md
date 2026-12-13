# Architecture: qr-gemini-generator

## 1. Pipeline Overview
1. Read and parse `links.json` as UTF-8 JSON object containing a `links` list.
2. Validate each entry (`dict`, string `name` and `url`, scheme in `http` or `https`, non-empty `netloc`).
3. Normalize safe base filenames via `safe_filename` (lowercase alphanumeric, `_`, `-`, max 80 chars, fallback `enlace`).
4. Disambiguate duplicate normalized names using a 12-character SHA-256 suffix computed from normalized name and URL (`order-independent`).
5. Write PNG assets to `qrs/` and report generated files and per-item errors.

## 2. HITL Governance
- Automated generation produces candidate QR images; human operators (**HITL**) must inspect destinations and assets before external publishing.