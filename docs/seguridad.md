# Seguridad

[Volver al README](../README.md)

## Regla de oro

**Nunca subas una clave a un repositorio.** Un repositorio público lo leen bots en segundos y una clave expuesta puede gastarse o bloquearse aunque la borres después (queda en el historial).

## Qué no subir

- Claves de proveedores (Google, OpenRouter, Cloudflare, etc.).
- La clave unificada de FreeLLMAPI.
- Tokens de Cloudflare y el Account ID si los usas juntos.
- Archivos `.env`, bases de datos locales de FreeLLMAPI, copias de `claude_desktop_config.json` con valores reales.
- Notas personales donde hayas pegado claves (por ejemplo, un `.txt` suelto).
- Capturas de pantalla del panel de Keys.

El `.gitignore` de este repositorio bloquea `.env`, `*.key`, `*.pem`, `*.db` y `claude_desktop_config.json`. Úsalo, pero no confíes solo en él: revisa antes de cada commit.

## Antes de publicar o hacer commit

1. Corre `python scripts/verificar.py`: busca patrones con forma de clave y comprueba los enlaces relativos.
2. Revisa a ojo lo que `git status` y `git diff --staged` van a subir.
3. Mantén las claves reales solo en el panel de FreeLLMAPI o en variables de entorno, nunca en archivos del proyecto.
4. Si compartes tu configuración, usa el ejemplo `ejemplos/claude_desktop_config.example.json`.

## Si se filtró una clave: rotación

1. **Revócala de inmediato** en el panel del proveedor (Google AI Studio, OpenRouter, Cloudflare: eliminar o regenerar).
2. Crea una clave nueva y pégala en el panel de FreeLLMAPI, reemplazando la anterior.
3. Si era la clave unificada, regenérala en FreeLLMAPI y actualiza tus herramientas locales.
4. Revisa el uso del proveedor por actividad que no reconozcas.
5. Quitar el archivo con un commit nuevo **no basta**: la clave sigue en el historial. Revócala igual, y si el repositorio es tuyo, reescribe el historial o crea uno limpio.
6. Anota la fecha de rotación; conviene rotar cada 90 días aunque no haya filtración.

## Buenas prácticas

- FreeLLMAPI debe escuchar solo en `127.0.0.1`. No lo expongas a internet ni con túneles sin autenticación.
- Una clave por proveedor y por equipo; no compartas la misma entre personas.
- Usa permisos mínimos: el token de Cloudflare solo necesita Workers AI.
- No pegues datos personales ni confidenciales en modelos gratuitos: los proveedores pueden registrar los pedidos.

## Reportar una vulnerabilidad

No abras un issue público con la clave o el dato expuesto. Describe el problema sin incluir el secreto y abre un issue marcado como seguridad, o contacta a la persona mantenedora por el perfil de GitHub.
