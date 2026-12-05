# Cómo publicar este repositorio (para Andy)

Pasos desde VS Code, con tu GitHub ya conectado (`tommerespejo-hash`).

1. **Revisar antes de subir.** En una terminal dentro de la carpeta: `python scripts/verificar.py`. Debe decir `OK`. Lee `README.md` una vez completo y confirma que puedes explicar cada paso (regla de la skill de código abierto).
2. **Abrir la carpeta en VS Code** (`Archivo > Abrir carpeta` > `freellmapi-claude-desktop-guia`). En el panel Control de código fuente pulsa **Inicializar repositorio**. Revisa la lista de archivos que se van a subir: no debe aparecer ningún `.env` ni notas con claves.
3. **Primer commit.** Escribe el mensaje `docs: guía v1.0.0 FreeLLMAPI + Claude Desktop en Windows` y confirma (commit) todos los cambios.
4. **Publicar en GitHub.** Pulsa **Publicar rama / Publish to GitHub**, elige **repositorio público** y el nombre `freellmapi-claude-desktop-guia`. VS Code crea el repositorio y sube el código.
5. **Configurar en la web de GitHub.** En el repositorio: Settings > General, pon la descripción y el sitio; en el engranaje de "About" agrega los temas; activa Issues; en Issues crea 3 issues con la etiqueta `good first issue` (ver abajo). Opcional: crear un Release `v1.0.0` con el texto del CHANGELOG.

## Descripción (campo About)

`Guía en español e inglés para conectar FreeLLMAPI (proxy de LLMs gratis) a Claude Desktop en Windows como servidor MCP local.`

## Temas (topics)

`mcp` · `model-context-protocol` · `claude-desktop` · `freellmapi` · `llm` · `free-llm` · `windows` · `documentation` · `guide` · `spanish`

## Etiquetas (labels)

Ya existen `bug` y `enhancement`. Crea además: `good first issue`, `documentation`, `windows`, `provider-limits`, `help wanted`.

## Tres issues `good first issue` sugeridos

1. Probar el paso 4 en Windows 10 y reportar si `mcp-remote` funciona con y sin `--allow-http`.
2. Verificar los límites gratuitos de Gemini, OpenRouter y Cloudflare contra su página oficial y actualizar la tabla.
3. Revisar la traducción `README.en.md` y corregir frases poco naturales.

## Después de publicar

- Quita de cualquier lugar que no sea FreeLLMAPI las claves que tengas en archivos de notas (ver reporte del obrero).
- No compres estrellas ni uses bots; difunde en comunidades donde la guía resuelva un problema real.
