# Generador de códigos QR para enlaces

Herramienta pequeña y local en Python que genera un PNG por cada enlace de `links.json`. No necesita base de datos, servidor, backend ni servicios externos: los QR codifican directamente las URL indicadas.

## Requisitos

- Python 3.9 o posterior
- Dependencias indicadas en `requirements.txt`

## Instalación y uso

```bash
python -m pip install -r requirements.txt
python generate_qrs.py
```

El script lee `links.json` desde la raíz y guarda las imágenes en `qrs/`. Solo genera QR para URL válidas con esquema `http` o `https`; los nombres se convierten en nombres de archivo seguros. La carpeta de salida no se versiona.

## Configuración

Edita `links.json` y agrega o quita elementos de la lista `links`:

```json
{
  "links": [
    {
      "name": "Mi sitio",
      "url": "https://example.com"
    },
    {
      "name": "Mi perfil",
      "url": "https://github.com"
    }
  ]
}
```

Cada elemento requiere `url`; `name` es opcional y, si falta, se usa `enlace`. Los elementos con URL inválida se omiten con un aviso.
