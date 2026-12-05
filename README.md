# Generador de códigos QR para enlaces

Herramienta local y de código abierto en Python que genera un PNG por cada enlace válido de `links.json`. No necesita base de datos, servidor, backend ni servicios externos: codifica directamente las URL en los QR, sin añadir íconos encima.

## Requisitos

- Python 3.9 o posterior
- `pip`

## Instalación y uso

Crea y activa un entorno virtual desde la raíz del repositorio:

```bash
python -m venv .venv
source .venv/bin/activate
```

En Windows PowerShell, activa el entorno así:

```powershell
.venv\Scripts\Activate.ps1
```

Instala la dependencia y ejecuta el generador:

```bash
python -m pip install -r requirements.txt
python generate_qrs.py
```

El script lee `links.json` desde la raíz y guarda las imágenes en `qrs/`. Solo acepta URL `http` y `https`. Los nombres de archivo son seguros y, si se repiten, se agrega un sufijo determinista basado en el nombre y la URL. Al finalizar, muestra los archivos generados y los errores encontrados por elemento.

## Configuración

Edita `links.json` y agrega o quita elementos de la lista `links`:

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

Cada elemento requiere `url`; `name` es opcional. Los elementos con formato incorrecto o URL inválida se informan en el resumen y se omiten.

## Licencia

Este proyecto se distribuye bajo la licencia [MIT](./LICENSE).
