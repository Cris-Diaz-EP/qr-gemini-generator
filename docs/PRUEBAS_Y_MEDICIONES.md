[<- Volver a la portada](../README.md) | [Anterior: Errores y mejoras](./ERRORES_Y_MEJORAS.md)

# Pruebas y mediciones: `qr-gemini-generator`

Registro de ejecucion de pruebas unitarias y mediciones verificadas en `qr-gemini-generator`.

## 1. Ejecucion de pruebas unitarias
- **Suite:** `tests/test_generate_qrs.py` (`4` pruebas unitarias con `unittest`).
- **Comando:**
  ```bash
  python -m unittest discover -s tests -v