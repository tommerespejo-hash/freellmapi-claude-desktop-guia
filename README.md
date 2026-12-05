# FreeLLMAPI + Claude Desktop en Windows

Guía paso a paso para conectar [FreeLLMAPI](https://github.com/tashfeenahmed/freellmapi) (un proxy local que reparte tus pedidos entre modelos de IA gratuitos) a **Claude Desktop en Windows** como servidor MCP local, para que Claude pueda delegar tareas pesadas a otros modelos sin gastar tu límite.

[English version](README.en.md) · [Solución de problemas](docs/solucion-de-problemas.md) · [Seguridad](docs/seguridad.md)

> Proyecto independiente. No está afiliado a FreeLLMAPI, Anthropic, Google, OpenRouter ni Cloudflare. Las claves y los límites gratuitos cambian: verifica siempre en la página oficial de cada proveedor.

## Problema

Los modelos gratuitos son muchos, pero cada uno tiene su propia clave, su propio límite y sus propias caídas. Conectarlos a Claude Desktop en Windows tiene además tropiezos que casi nadie documenta: puerto distinto según cómo instales, `npx` que no se ejecuta sin `cmd /c`, `localhost` que resuelve a IPv6, modelos que devuelven 404, 429 o respuestas vacías.

## Solución

1. Instalar FreeLLMAPI en tu PC (escucha solo en tu máquina).
2. Cargarle 2 o 3 claves gratuitas (Gemini, OpenRouter, Cloudflare), sin tarjeta.
3. Registrar un puente MCP en `claude_desktop_config.json`.
4. Pedirle a Claude que use las herramientas `ask_freellmapi`, `list_models`, `healthcheck`, etc.

## Requisitos

- Windows 10 u 11.
- Claude Desktop instalado.
- Node.js LTS (incluye `npx`): <https://nodejs.org>. Compruébalo con `node -v` en PowerShell.
- Una cuenta en cada proveedor cuya clave quieras usar (ver paso 2).
- Un editor de texto (el Bloc de notas sirve).

## Paso 1. Instalar FreeLLMAPI

Elige **una** opción.

**Opción A (recomendada en Windows): app de Microsoft Store.** Busca FreeLLMAPI en la Microsoft Store e instálala. Según el README original, está firmada (Smart App Control la deja ejecutar) y se actualiza sola. La app escucha en `http://127.0.0.1:31415`. Los instaladores que no son de la Store no están firmados: SmartScreen puede avisar; usa "Más información" y "Ejecutar de todos modos" solo si descargaste desde el repositorio oficial.

**Opción B: Docker o código fuente.** El servidor escucha en `http://localhost:3001`.

```powershell
# Con Docker (según el README original)
curl -fsSL https://freellmapi.co/install.sh | bash

# Desde el código fuente
git clone https://github.com/tashfeenahmed/freellmapi
cd freellmapi
npm install && npm run dev
```

Anota tu puerto: **31415 (Store)** o **3001 (Docker/código)**. En el resto de la guía se usa 31415; cambia el número si elegiste B.

## Paso 2. Obtener claves gratuitas (sin tarjeta)

Con una sola clave ya funciona; con tres tienes respaldo cuando una se agota. Límites publicados por cada proveedor a noviembre de 2026 (cambian: confirma en su página).

| Proveedor | Dónde crear la clave | Límite gratis (referencia) | Tarjeta |
|---|---|---|---|
| Google Gemini (AI Studio) | <https://aistudio.google.com/apikey> | 5 a 15 pedidos por minuto, 20 a 1.500 por día según modelo | No |
| OpenRouter | <https://openrouter.ai/keys> | 20 por minuto y 50 por día en modelos `:free` (1.000 por día con US$ 10 de recarga) | No |
| Cloudflare Workers AI | <https://dash.cloudflare.com> > Workers AI: copia tu **Account ID** y crea un **API token** con permiso Workers AI | 10.000 neuronas por día | No |

Reglas:

- La clave se muestra una sola vez: cópiala en ese momento.
- Pégala **solo** en el panel de FreeLLMAPI (Keys), nunca en este repositorio. Ver [docs/seguridad.md](docs/seguridad.md).
- Evita proveedores que hoy exigen pago: Mistral ya no incluye API en su plan Free (crear claves exige facturación prepagada) y GitHub Models se retiró el 30/07/2026.

## Paso 3. Cargar las claves en FreeLLMAPI

1. Abre el panel: `http://127.0.0.1:31415` (Store) o `http://localhost:3001` (Docker/código).
2. Ve a **Keys**, agrega cada proveedor y pega su clave (Cloudflare pide además el Account ID).
3. Ordena la **Fallback Chain**: pon primero los modelos que más usarás (ver [modelos recomendados](#modelos-recomendados)).
4. Copia la **clave unificada** del encabezado de Keys: es la que usan tus herramientas locales, distinta de las claves de los proveedores.

## Paso 4. Configurar Claude Desktop (MCP)

Claude Desktop lee servidores MCP locales desde `claude_desktop_config.json`, que ejecutan un comando (stdio). FreeLLMAPI expone MCP por HTTP en la ruta `/mcp`, así que se usa el puente `mcp-remote`.

1. En Claude Desktop: **Configuración > Desarrollador > Editar configuración**. Se abre la carpeta `%APPDATA%\Claude\`.
2. Edita `claude_desktop_config.json` (si ya tiene otros servidores, solo agrega el bloque `freellmapi` dentro de `mcpServers`):

```json
{
  "mcpServers": {
    "freellmapi": {
      "command": "cmd",
      "args": [
        "/c",
        "npx",
        "-y",
        "mcp-remote",
        "http://127.0.0.1:31415/mcp",
        "--allow-http"
      ]
    }
  }
}
```

Puntos que evitan errores reales (detalle en [solución de problemas](docs/solucion-de-problemas.md)):

- `"command": "cmd"` con `"/c", "npx"`: en Windows `npx` es un script `.cmd` y Claude Desktop no siempre lo ejecuta directo.
- `127.0.0.1` y no `localhost`: `localhost` puede resolver a IPv6 (`::1`) y fallar.
- Puerto 31415 (Store) o 3001 (Docker/código).
- La URL va **sin `/v1`**: `/v1` es para clientes compatibles con OpenAI; el MCP usa `/mcp`.
- No pongas claves ni tokens dentro de la URL ni de este archivo si lo vas a compartir.
- Hay un ejemplo listo en [ejemplos/claude_desktop_config.example.json](ejemplos/claude_desktop_config.example.json).

3. Cierra Claude Desktop **por completo** (bandeja del sistema > Salir) y ábrelo otra vez. Los cambios no se aplican hasta reiniciar.

Alternativa: FreeLLMAPI trae un generador de configuración para otros clientes (`npx freellmapi setup-claude --url http://localhost:3001 --api-key <clave-unificada> --dry-run`); revisa su salida antes de aplicarla y úsala como referencia para Claude Code.

## Paso 5. Verificar (healthcheck)

1. En Claude Desktop, abre el menú de herramientas del chat: debe aparecer `freellmapi`.
2. Escribe: `Usa freellmapi healthcheck`.
3. Resultado esperado (ejemplo real del 04/12/2026, con 6 proveedores):

```json
{
  "status": "ready",
  "mcp_enabled": true,
  "default_model": "auto",
  "available_models": 52,
  "configured_providers": 6,
  "healthy_providers": 5
}
```

`status: ready` y `healthy_providers >= 1` significan que Claude ya puede delegar. El healthcheck no gasta cuota de los proveedores.

Herramientas disponibles: `healthcheck`, `provider_list`, `provider_health`, `list_models`, `ask_freellmapi`, `routing_info`, `set_routing_strategy`, `quota_outlook`, `usage_summary`, `cache_stats`, `clear_cache`, `compression_stats`, `web_search`.

## Paso 6. Usarlo desde Claude

Ejemplos de pedidos:

- `Con freellmapi, resume este texto en 5 viñetas` (tarea larga y barata: la hace otro modelo).
- `Usa freellmapi list_models y dime cuáles sirven ahora`.
- `Pide a freellmapi clasificar estas 20 frases en positivas y negativas, max_tokens 10`.

Reglas prácticas, aprendidas probando:

- Pide trabajos **cortos y por partes** (3 a 6 filas por llamada). Las respuestas largas se cortan.
- **Verifica todo número y todo dato** que devuelva un modelo gratuito: se equivocan en cálculos y a veces inventan cifras, clientes o programas.
- No dejes que un modelo escriba texto para terceros sin revisión (por ejemplo, menciones `@usuario` que notificarían a una persona real).

## Modelos recomendados

Resultados de pruebas propias del 27 al 29 de noviembre de 2026. Los catálogos cambian: confirma con `list_models`.

| Uso | Modelo (proveedor) | Por qué | Cuidado |
|---|---|---|---|
| Principal, redacción y razonamiento | `gpt-oss-120b` (Cloudflare) | Fue el más estable: respondió en la mayoría de corridas cuando los demás daban 429 o timeout | Gasta 640 a 800 tokens razonando: usa `max_tokens` de 900 a 1500 y pide por partes |
| Clasificar o etiquetar | `mistral-small-3.1-24b` (Cloudflare) | 5 de 5 clasificaciones con `max_tokens 10` y temperatura 0 | No lo uses para cálculo |
| Respaldo general | `llama-3.3-70b` (OVH), `mistral-small-3.2-24b` (OVH) | Responden cuando no están en cuota | Caen en 429 por horas; el id debe ir completo |
| Razonamiento con presupuesto amplio | `qwen3.8-27b` | Responde bien con margen | Devuelve su razonamiento: `max_tokens` mínimo 800 |
| Evitar como único respaldo | `gemini-flash` | Falló en 3 corridas seguidas | Tiene una sola ruta y se agota: "All models exhausted, 1 route" |

## Límites conocidos

- Cuotas diarias y por minuto bajas; un 429 puede durar entre 2 y 24 horas.
- Respuestas largas cortadas por `max_tokens` (`finish_reason: length`).
- Calidad variable: errores de cálculo y datos inventados.
- Los modelos y proveedores gratuitos aparecen y desaparecen; este repositorio se fecha en el [CHANGELOG](CHANGELOG.md).
- Esta guía fue escrita y probada en Windows; macOS y Linux pueden diferir.

## Estado de verificación

- Verificado contra una instalación real de FreeLLMAPI: `healthcheck` y `provider_list` el 04/12/2026; `ask_freellmapi` en las corridas del 27 al 29/11/2026.
- El bloque JSON del paso 4 usa el puente `mcp-remote` y debe confirmarse en tu equipo. Si algo falla, abre un issue con la plantilla de bug.

## Resultado

Con la guía completa tendrás a Claude Desktop delegando tareas largas a modelos gratuitos, con respaldo automático entre proveedores y sin que ninguna clave salga de tu PC.

## Contribuir

Lee [CONTRIBUTING.md](CONTRIBUTING.md). Busca los issues marcados `good first issue`. Todo participante acepta el [Código de Conducta](CODE_OF_CONDUCT.md).

## Licencia

[MIT](LICENSE) © 2026 Andy Espejo.
