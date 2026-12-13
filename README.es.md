# qr-gemini-generator

[English](README.md) | **Espanol** | [中文](README.zh.md)

Generador local determinista de codigos QR a partir de entradas configuradas en links.json, con validacion segura de entradas, nombres de archivo estables y supervision Humana en el Bucle (**HITL**).

## Documentacion (en orden)
1. [Guia explicativa](./docs/EXPLANATORY_GUIDE.md)
2. [Errores y mejoras](./docs/ERRORS_AND_IMPROVEMENTS.md)
3. [Pruebas y mediciones](./docs/TESTS_AND_MEASUREMENTS.md)

## Arquitectura y seguridad
- [Arquitectura](ARCHITECTURE.md) — Validacion de URLs, saneamiento de nombres y resolucion SHA-256 independiente del orden.
- [Politica de seguridad](SECURITY.md) — Modelo de amenazas, controles defensivos y flujo HITL.

## Requisitos e inicio rapido
- Python 3.10+ y dependencias de equirements.txt (pip install -r requirements.txt).
- Ejecuta python generate_qrs.py y verifica con python -m unittest discover -s tests -v.

## Alcance y HITL
- Conjunto oficial trilingue: README.md (EN), README.es.md (ES) y README.zh.md (ZH).
- Valida URLs HTTP(S), normaliza nombres seguros con respaldo y evita colisiones dependientes del orden en nombres duplicados.
- Verifica siempre las URLs destino y los QR generados bajo **HITL** antes de publicar.

## Autor y contacto
**Cris Díaz** (@Cris-Diaz-EP)
- GitHub: https://github.com/Cris-Diaz-EP
- Correo: azimut.protocol@proton.me

Copyright (c) 2026 Cris Díaz. **Todos los derechos reservados.** Ver [LICENSE](LICENSE).