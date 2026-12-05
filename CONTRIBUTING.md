# Cómo contribuir / How to contribute

Gracias por ayudar. Esta guía mejora cuando alguien prueba los pasos en su propio equipo.

## Qué ayuda más

- Probar la guía en Windows 10 y 11 y reportar dónde falla.
- Confirmar o corregir el bloque JSON del paso 4 con tu versión de Claude Desktop.
- Actualizar límites gratuitos y modelos cuando cambien (con enlace a la fuente oficial).
- Agregar un error real a `docs/solucion-de-problemas.md` con síntoma, causa y arreglo.
- Traducciones y correcciones del README en inglés.
- Guías equivalentes para macOS o Linux (en archivos separados).

Los issues marcados `good first issue` son un buen punto de partida.

## Proceso

1. Abre un issue (plantilla de bug o de mejora) o comenta uno existente.
2. Haz un fork, crea una rama con nombre claro (`fix-puerto-3001`) y cambia solo lo necesario.
3. Corre `python scripts/verificar.py`. Debe terminar sin errores.
4. Abre un pull request que explique qué cambia y cómo lo probaste.

## Reglas

- **Nunca incluyas claves, tokens, `.env` ni capturas del panel de Keys.** Ver [docs/seguridad.md](docs/seguridad.md).
- Cada dato (límite, fecha, modelo) lleva fuente o prueba reproducible.
- Cambios pequeños y claros; nada de pull requests triviales, duplicados o automáticos sin revisar.
- Si usas una IA para redactar, entiende y verifica cada línea que envías.
- Mantén el README en español y en inglés sincronizados.
- Sé respetuoso: [Código de Conducta](CODE_OF_CONDUCT.md).

## Licencia

Al contribuir aceptas que tu aporte se publique bajo la licencia [MIT](LICENSE).
