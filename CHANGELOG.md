# Changelog

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/). Versionado semántico.

## [1.0.0] - 2026-12-04

### Agregado
- README en español e inglés: instalación en Windows (app de Microsoft Store o Docker/código), claves gratuitas (Gemini, OpenRouter, Cloudflare), configuración de `claude_desktop_config.json` con puente `mcp-remote`, verificación con `healthcheck`, uso, modelos recomendados y límites conocidos.
- `docs/solucion-de-problemas.md` con los errores reales vistos (429, 404, 502, timeouts, `max_tokens`, puerto, `cmd /c npx`, `127.0.0.1`).
- `docs/seguridad.md` (claves, `.env`, rotación).
- `ejemplos/claude_desktop_config.example.json` sin claves.
- `scripts/verificar.py`: busca patrones con forma de clave y comprueba enlaces relativos.
- LICENSE (MIT), CONTRIBUTING, CODE_OF_CONDUCT, plantillas de issues, `.gitignore`, `PUBLICAR.md`.

### Pendiente
- Confirmar el bloque JSON del paso 4 en otras instalaciones de Claude Desktop.
- Actualizar modelos y límites gratuitos cuando cambien.
