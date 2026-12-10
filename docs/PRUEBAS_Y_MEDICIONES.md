[<- Volver a la portada](../README.md) | [Anterior: Errores y mejoras](./ERRORES_Y_MEJORAS.md)

# Pruebas y mediciones: `qr-gemini-generator`

Registro de ejecucion de pruebas unitarias y mediciones verificadas en `qr-gemini-generator`.

## 1. Ejecucion de pruebas unitarias
- **Suite:** `tests/test_generate_qrs.py` (`4` pruebas unitarias con `unittest`).
- **Comando:**
  ```bash
  python -m unittest discover -s tests -v
  ```

## 2. Mediciones registradas
| Concepto / Corte | Valor registrado | Observacion |
| :--- | :--- | :--- |
| Suite de pruebas del repositorio | 4 pruebas unitarias (`tests/test_generate_qrs.py`) | Ejecutadas sin fallos (`OK`) mediante `python -m unittest discover -s tests -v` |
| Ultima medicion de ejecucion local | `0.086s` (10-12-2026) | Verificado en prueba general (`Ran 4 tests in 0.086s - OK`; medicion previa: `0.132s`) |
| Corrida de generacion local (`generate_qrs.py`) | 2 archivos generados / 0 errores (10-12-2026) | Genero `qrs/sitio_de_ejemplo.png` y `qrs/documentaci_n_de_ejemplo.png` sin incidencias |

## 3. Criterios de verificacion
- Todas las pruebas unitarias en `tests/test_generate_qrs.py` deben ejecutarse sin fallos (`OK`).
- Las entradas con URLs invalidas o `links.json` mal formado deben manejarse de forma segura sin romper el flujo esperado.
- Todo cambio o publicacion final de archivos generados pasa por validacion **HITL**.

---
[<- Volver a la portada](../README.md) | [Anterior: Errores y mejoras](./ERRORES_Y_MEJORAS.md)