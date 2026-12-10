[<- Volver a la portada](../README.md) | [Anterior: Guia explicativa](./GUIA_EXPLICATIVA.md) | [Siguiente: Pruebas y mediciones ->](./PRUEBAS_Y_MEDICIONES.md)

# Errores y mejoras: `qr-gemini-generator`

Registro de incidencias, diagnostico y mejoras aplicadas en `qr-gemini-generator`.

## 1. Incidencias y mejoras aplicadas
| Area / Aspecto | Problema / Riesgo detectado | Mejora aplicada | Estado |
| :--- | :--- | :--- | :--- |
| Nombres de archivo con duplicados | Colisiones o resultados dependientes del orden en la lista de entrada | Generacion de nombres de archivo deterministas e independientes del orden ante nombres duplicados | Resuelto |
| Normalizacion y *fallback* | Nombres vacios o con caracteres no seguros al generar archivos de salida | Saneamiento de nombres y uso de *fallback* controlado cuando el nombre queda vacio | Resuelto |
| Validacion de URLs | Entradas con URLs invalidas podian romper o contaminar la corrida | Deteccion, reporte claro y omision segura de URLs invalidas sin detener el lote valido | Resuelto |
| Entrada JSON mal formada | Archivos `links.json` corruptos o con sintaxis invalida podian fallar de forma opaca | Manejo explicito de JSON mal formado con salida de error comprensible | Resuelto |

## 2. Control y supervision humana (HITL)
- El script automatiza la lectura, validacion y generacion local de codigos QR, pero la aprobacion de los datos de entrada y la verificacion visual/funcional de cada QR antes de publicarlo requieren validacion **HITL**.

---
[<- Volver a la portada](../README.md) | [Anterior: Guia explicativa](./GUIA_EXPLICATIVA.md) | [Siguiente: Pruebas y mediciones ->](./PRUEBAS_Y_MEDICIONES.md)