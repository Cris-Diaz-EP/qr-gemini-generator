[<- Volver a la portada](../README.md) | [Siguiente: Errores y mejoras ->](./ERRORES_Y_MEJORAS.md)

# Guia explicativa: `qr-gemini-generator`

Guia practica de uso, reglas de entrada y supervision humana (`HITL`) para generar codigos QR de forma local y determinista en `qr-gemini-generator`.

## 1. Proposito del proyecto
`qr-gemini-generator` lee entradas definidas en `links.json` y genera codigos QR de forma local y predecible mediante `generate_qrs.py`, evitando colisiones en nombres de archivo ante duplicados sin depender del orden del archivo de entrada.

## 2. Flujo de trabajo local
1. Preparar `links.json` (y variables de entorno en `.env` a partir de `.env.example`, si aplica).
2. Instalar dependencias declaradas en `requirements.txt`:
   ```bash
   pip install -r requirements.txt