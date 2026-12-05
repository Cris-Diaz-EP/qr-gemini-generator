# qr-gemini-generator

Herramienta ligera y de código abierto en Python para generar códigos QR a partir de una lista de enlaces definida en un archivo `links.json`, diseñada para ejecución local, simplicidad y fácil auditoría.

## Características

- **Simple y liviano:** Funciona en local sin bases de datos, servidores complejos ni dependencias pesadas.
- **Basado en archivos:** Lee enlaces desde `links.json` y exporta imágenes QR en una carpeta de salida.
- **Nombres deterministas:** Evita colisiones entre nombres duplicados sin depender del orden en el archivo de entrada.
- **Salida clara:** Informa resumen de ejecución, archivos generados y errores por elemento.
- **Licencia abierta:** Distribuido bajo licencia MIT (ver archivo `LICENSE`).

## Requisitos

- Python 3.9 o superior.
- Dependencias definidas en `requirements.txt` (`qrcode` y `Pillow`).

## Instalación y entorno virtual

```bash
git clone https://github.com/Cris-Diaz-EP/qr-gemini-generator.git
cd qr-gemini-generator

python -m venv .venv
source .venv/bin/activate        # Linux / macOS
```

En Windows PowerShell, activa el entorno con:

```powershell
.venv\Scripts\Activate.ps1
```

Instala las dependencias:

```bash
python -m pip install -r requirements.txt
```

## Uso

Edita `links.json` con tus enlaces y ejecuta:

```bash
python generate_qrs.py
```

Los códigos QR se guardan como archivos PNG en `qrs/`. Solo se aceptan URL HTTP(S); el programa informa los archivos generados y los errores por elemento.

## Pruebas

Ejecuta las pruebas unitarias desde la raíz del repositorio, con el entorno virtual activado:

```bash
python -m unittest discover -s tests -v
```

Las pruebas cubren nombres de archivo, colisiones deterministas al reordenar enlaces, URL inválidas y JSON mal formado.

## Configuración de ejemplo

`links.json` usa esta estructura:

```json
{
  "links": [
    {
      "name": "Sitio de ejemplo",
      "url": "https://example.com"
    },
    {
      "name": "Documentación de ejemplo",
      "url": "https://example.org/docs"
    }
  ]
}
```

## Licencia

Este proyecto se distribuye bajo la licencia [MIT](./LICENSE).
