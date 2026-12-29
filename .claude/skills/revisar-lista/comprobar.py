#!/usr/bin/env python3
"""Suma los puntos de una ficha de listas/ y avisa si algo no cuadra.

Uso: python3 comprobar.py listas/<fichero>.md
No sabe de reglas: solo suma y compara. La legalidad la da Furriel (validate_list).
"""
import re
import sys
from collections import Counter
from pathlib import Path

UNIDAD = re.compile(r"^([A-Z][^()•]*?)(?: x\d+)? \((\d+)(?: points)?\)")
FIN_BLOQUE = ("ATTACHED", "EMBARKED")


def puntos_tabla(texto: str) -> tuple[int, int | None]:
    seccion = re.search(r"^## Lista\n(.*?)(?=^## |\Z)", texto, re.S | re.M)
    suma, total = 0, None
    for linea in (seccion.group(1) if seccion else "").splitlines():
        celdas = [c.strip(" *") for c in linea.strip().strip("|").split("|")]
        if not celdas[-1].isdigit():
            continue
        if celdas[0].lower() == "total":
            total = int(celdas[-1])
        else:
            suma += int(celdas[-1])
    return suma, total


def unidades_bloque(texto: str) -> list[tuple[str, int]]:
    bloque = re.search(r"```\n(.*?)```", texto, re.S)
    unidades: list[tuple[str, int]] = []
    for linea in (bloque.group(1) if bloque else "").splitlines()[1:]:
        if linea.startswith(FIN_BLOQUE):
            break
        hallado = UNIDAD.match(linea)
        if hallado and "Strike Force" not in linea and "Incursion" not in linea:
            unidades.append((hallado.group(1).strip(), int(hallado.group(2))))
    return unidades


def revisar(ruta: Path) -> list[str]:
    texto = ruta.read_text(encoding="utf-8")
    limite = int(m.group(1)) if (m := re.search(r"-(\d{3,4})\.md$", ruta.name)) else 2000
    suma, total = puntos_tabla(texto)
    unidades = unidades_bloque(texto)
    bloque = sum(p for _, p in unidades)
    print(f"{ruta.name}: tabla {suma} (dice {total}) · bloque {bloque} · límite {limite} · {len(unidades)} unidades")
    fallos = []
    if not suma or not unidades:
        fallos.append("no encuentro la tabla «## Lista» o el bloque para copiar")
    if total is not None and suma != total:
        fallos.append(f"la tabla suma {suma} y pone {total}")
    if suma != bloque:
        fallos.append(f"la tabla ({suma}) y el bloque ({bloque}) no coinciden")
    if max(suma, bloque) > limite:
        fallos.append(f"se pasa de {limite}")
    for nombre, copias in Counter(n for n, _ in unidades).items():
        if copias > 3:
            fallos.append(f"{nombre}: {copias} copias; solo vale si es BATTLELINE o DEDICATED TRANSPORT (máx. 6)")
    return fallos


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    errores = [f for a in sys.argv[1:] for f in revisar(Path(a))]
    print("\n".join(f"  FALLO: {e}" for e in errores) or "  OK")
    sys.exit(bool(errores))
