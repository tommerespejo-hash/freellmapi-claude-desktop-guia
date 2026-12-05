# Solución de problemas

Cada error de esta lista se vio de verdad entre el 27/11 y el 04/12/2026 usando FreeLLMAPI desde Claude. Formato: síntoma, causa, arreglo.

[Volver al README](../README.md)

## Conexión con Claude Desktop

| Síntoma | Causa | Arreglo |
|---|---|---|
| `freellmapi` no aparece en las herramientas de Claude | Claude Desktop no se reinició o el JSON es inválido | Cierra Claude desde la bandeja (Salir), revisa comas y llaves del JSON y ábrelo de nuevo. Los registros están en `%APPDATA%\Claude\logs` |
| "spawn npx ENOENT" o el servidor se cierra al instante | En Windows `npx` es un script `.cmd` | Usa `"command": "cmd"` con `"args": ["/c", "npx", "-y", "mcp-remote", ...]` |
| `npx` no se reconoce | Node.js no está instalado o no está en el PATH | Instala Node.js LTS, cierra y abre PowerShell y comprueba `node -v` |
| Conexión rechazada o timeout con `localhost` | `localhost` resuelve a IPv6 (`::1`) y el servidor escucha en IPv4 | Usa `127.0.0.1` en la URL |
| Conexión rechazada en el puerto 3001 o 31415 | Puerto equivocado: la app de la Store usa **31415**; Docker y código fuente usan **3001** | Abre el panel en ese puerto en el navegador y usa el mismo en el JSON |
| 404 en `/mcp/v1` o rutas raras | Se puso `/v1` en la URL. `/v1` es para clientes compatibles con OpenAI | Para Claude Desktop usa la raíz del servidor más `/mcp`, sin `/v1` |
| El puente se queja de usar `http` | `mcp-remote` espera `https` por defecto | Agrega `--allow-http` (solo para `127.0.0.1`) |
| SmartScreen bloquea el instalador | Los instaladores fuera de la Store no están firmados | Prefiere la app de la Store; si usas otro instalador, solo desde el repositorio oficial |

## Errores de modelos y proveedores

| Síntoma | Causa | Arreglo |
|---|---|---|
| **429** en `llama-3.3-70b`, `qwen3.8-27b`, `mistral-small-3.2-24b` | Cuota agotada; reinicio entre ~2 y ~24 h | Espera, o llama a otro modelo. Mira `quota_outlook` y `provider_health`. Agrega una segunda clave de otro proveedor |
| **404** con `gemini-2.5-flash` | Catálogo viejo: el modelo ya no existe | Corre `list_models` y usa un id que aparezca |
| **404** con `mistral-small-3.2` | Id corto | Usa el id completo: `mistral-small-3.2-24b` |
| **404** al chatear con NVIDIA aunque la clave lista modelos | Claves nuevas que listan modelos pero no sirven chat | Haz siempre un pedido de chat real al crear la clave |
| **502** o timeout de 60 s con `gemini-flash`, "All models exhausted, 1 route" | Un solo proveedor (google) y se agota | No lo uses como único respaldo; pon `gpt-oss-120b` (Cloudflare) |
| **502 empty_completion** o respuesta vacía en `gpt-oss-120b` | Fallo transitorio del proveedor | Reintenta: FreeLLMAPI reenvía solo a otra ruta (OVH) |
| Respuesta vacía o cortada con `finish_reason: length` | `gpt-oss-120b` gasta 640 a 800 tokens en razonar y el `max_tokens` es bajo | `max_tokens` de 900 a 1500; pide por partes (3 a 6 filas) |
| `qwen3.8-27b` gasta 200 de 200 tokens y no responde | Devuelve su razonamiento dentro del presupuesto | `max_tokens` mínimo 800 |
| JSON largo (~4000 tokens) con timeout | Pedido demasiado grande | Divide en lotes de 2 o 3 objetos |
| No se puede crear clave de Mistral gratis | Mistral Free ya no incluye API; exige facturación prepagada | No uses Mistral API; usa los modelos Mistral que sirve Cloudflare u OVH |
| GitHub Models no responde | Servicio retirado el 30/07/2026 | Quítalo de tu cadena de respaldo |

## Calidad de las respuestas (no son errores técnicos, pero fallan)

- Los modelos gratuitos se equivocan en cálculos (por ejemplo, 17 × 23 = 401 en vez de 391). Recalcula con código todo número.
- Pueden inventar precios, clientes, teléfonos y APIs "gratis". Revisa todo texto de venta.
- Pueden escribir menciones como `@usuario` en textos para GitHub: revísalas antes de publicar, notificarían a una persona real.
- Para pasar un conjunto de preguntas por dos modelos distintos y comparar ayuda a detectar reglas contradictorias.

## Si nada de esto sirve

Abre un issue con la plantilla de bug e incluye: versión de Windows, cómo instalaste FreeLLMAPI, puerto, el JSON de tu configuración **sin claves** y el texto exacto del error.
