#!/usr/bin/env python3
"""Verifica el repositorio: (1) ninguna cadena con forma de clave, (2) enlaces relativos existentes.

Uso: python scripts/verificar.py
Sale con codigo 1 si encuentra algun problema.
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SALTAR = {".git", "node_modules", "__pycache__"}

PATRONES_CLAVE = {
    "sk-": r"\bsk-[A-Za-z0-9_-]{16,}",
    "AIza": r"\bAIza[0-9A-Za-z_-]{20,}",
    "AQ.": r"\bAQ\.[A-Za-z0-9_-]{20,}",
    "gsk_": r"\bgsk_[A-Za-z0-9]{16,}",
    "nvapi-": r"\bnvapi-[A-Za-z0-9_-]{16,}",
    "hf_": r"\bhf_[A-Za-z0-9]{20,}",
    "ghp_/github_pat_": r"\b(?:ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})",
    "clave unificada freellmapi-": r"\bfreellmapi-[0-9a-f]{16,}",
    "Bearer largo": r"Bearer\s+[A-Za-z0-9._-]{24,}",
    "hex de 32+": r"\b[0-9a-f]{32,}\b",
    "asignacion KEY/TOKEN/SECRET": r"(?i)\b(?:api[_-]?key|token|secret|password)\b\s*[:=]\s*[\"']?[A-Za-z0-9._-]{20,}",
}

ENLACE_MD = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


def archivos():
    for p in RAIZ.rglob("*"):
        if p.is_file() and not (set(p.relative_to(RAIZ).parts) & SALTAR):
            yield p


def main():
    problemas = []
    for p in archivos():
        if p.name == "verificar.py":
            continue
        try:
            texto = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        rel = p.relative_to(RAIZ)
        for nombre, patron in PATRONES_CLAVE.items():
            for m in re.finditer(patron, texto):
                linea = texto.count("\n", 0, m.start()) + 1
                problemas.append(f"CLAVE? {rel}:{linea} patron '{nombre}'")
        if p.suffix == ".md":
            en_bloque = False
            for n, linea in enumerate(texto.splitlines(), 1):
                if linea.strip().startswith("```"):
                    en_bloque = not en_bloque
                    continue
                if en_bloque:
                    continue
                for m in ENLACE_MD.finditer(linea):
                    destino = m.group(1)
                    if re.match(r"^(https?:|mailto:|#)", destino):
                        continue
                    ruta = destino.split("#")[0]
                    if ruta and not (p.parent / ruta).resolve().exists():
                        problemas.append(f"ENLACE ROTO {rel}:{n} -> {destino}")
    # anclas internas del README
    for nombre in ("README.md", "README.en.md"):
        f = RAIZ / nombre
        if not f.exists():
            problemas.append(f"FALTA {nombre}")
            continue
        texto = f.read_text(encoding="utf-8")
        titulos = {re.sub(r"[^\w\- ]", "", t.lower()).strip().replace(" ", "-")
                   for t in re.findall(r"^#+\s+(.*)$", texto, re.M)}
        for a in re.findall(r"\]\(#([^)]+)\)", texto):
            if a not in titulos:
                problemas.append(f"ANCLA ROTA {nombre} -> #{a}")
    if problemas:
        print("\n".join(problemas))
        print(f"\n{len(problemas)} problema(s).")
        return 1
    print("OK: sin patrones de clave y sin enlaces relativos rotos.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
