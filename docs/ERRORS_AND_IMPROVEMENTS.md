[<- Back to Home](../README.md) | [Previous: Explanatory Guide](./EXPLANATORY_GUIDE.md) | [Next: Tests and Measurements ->](./TESTS_AND_MEASUREMENTS.md)

# Issues and Improvements: `qr-gemini-generator`

Log of detected issues, fixes, and improvements in `qr-gemini-generator`.

## 1. Logged Issues and Fixes
| Area | Issue / Risk | Applied Fix | Status |
| :--- | :--- | :--- | :--- |
| Duplicate names | Order-dependent collisions on duplicate entries | Order-independent deterministic filename generation | Resolved |
| Filename safety | Empty or unsafe names on output files | Sanitization and controlled fallback when empty | Resolved |
| URL validation | Invalid URLs could disrupt batch runs | Clear reporting and safe skip of invalid URLs | Resolved |
| Malformed JSON | Invalid `links.json` could fail opaquely | Explicit JSON error handling with clear exit message | Resolved |

## 2. Human-in-the-Loop (HITL) Control
- Validate input data, inspect generated QR images, and verify target URLs under **HITL** before publishing.

---
[<- Back to Home](../README.md) | [Previous: Explanatory Guide](./EXPLANATORY_GUIDE.md) | [Next: Tests and Measurements ->](./TESTS_AND_MEASUREMENTS.md)
