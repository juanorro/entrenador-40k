#!/usr/bin/env python3
"""Busca en las reglas de 11ª de Wahapedia y enseña el apartado que toca.

Uso:
  python3 regla.py 18.04              -> apartado por número
  python3 regla.py "rapid disembark"  -> apartados que contienen esas palabras
  python3 regla.py --indice           -> lista de apartados
Descarga la página y la guarda 7 días en la carpeta temporal del sistema.
"""
import html
import re
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

BASE = "https://wahapedia.ru/wh40k11ed/the-rules/"
PAGINAS = ("core-rules", "rules-appendix", "mission-deck-2026-27")
CADUCA = 7 * 24 * 3600
MAXIMO = 6
TITULO = re.compile(r"^(?:(?P<a>\d\d(?:\.\d\d){0,2})\s+(?P<ta>[A-Z\[].{2,90})|(?P<tb>[A-Z\[0-9].{2,90}?)\s+(?P<b>\d\d(?:\.\d\d){1,2}))$")


def a_texto(pagina: str) -> str:
    pagina = re.sub(r"(?s)<(script|style).*?</\1>", "", pagina)
    pagina = re.sub(r'<div class="cruD(\d)"></div>', r" \1", pagina)
    pagina = re.sub(r"(?i)<br\s*/?>|</(p|div|li|h\d|tr|td|ul)>", "\n", pagina)
    texto = html.unescape(re.sub(r"<[^>]+>", " ", pagina)).replace("\u00ad", "")
    return "\n".join(l for l in (re.sub(r"\s+", " ", x).strip() for x in texto.splitlines()) if l)


def cargar(nombre: str) -> str:
    cache = Path(tempfile.gettempdir()) / f"wh40k11ed-{nombre}.txt"
    if cache.exists() and time.time() - cache.stat().st_mtime < CADUCA:
        return cache.read_text(encoding="utf-8")
    peticion = urllib.request.Request(f"{BASE}{nombre}/", headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(peticion, timeout=60) as respuesta:
        texto = a_texto(respuesta.read().decode("utf-8", "replace"))
    cache.write_text(texto, encoding="utf-8")
    return texto


def apartados(nombre: str) -> list[tuple[str, str, str]]:
    """Devuelve (número, título, cuerpo). Lo anterior al primer título numerado se ignora."""
    partes: list[tuple[str, str, list[str]]] = []
    for linea in cargar(nombre).splitlines():
        t = TITULO.match(linea)
        if t:
            partes.append((t["a"] or t["b"], t["ta"] or t["tb"], []))
        elif nombre == "mission-deck-2026-27" and linea.isupper() and len(linea) > 4:
            partes.append(("misiones", linea, []))
        elif partes:
            partes[-1][2].append(linea)
    vistos: dict[tuple[str, str], str] = {}
    for numero, titulo, cuerpo in partes:
        texto = "\n".join(cuerpo)
        if len(texto) > len(vistos.get((numero, titulo), "")):
            vistos[(numero, titulo)] = texto
    return [(n, t, c) for (n, t), c in vistos.items()]


def buscar(consulta: str) -> list[tuple[str, str, str, str]]:
    todos = [(p, *a) for p in PAGINAS for a in apartados(p)]
    if re.fullmatch(r"\d\d(\.\d\d){0,2}", consulta):
        return [x for x in todos if x[1] == consulta]
    palabras = consulta.lower().split()
    def puntos(x: tuple[str, str, str, str]) -> int:
        titulo, cuerpo = x[2].lower(), x[3].lower()
        if not all(p in titulo or p in cuerpo for p in palabras):
            return 0
        return 100 * (consulta.lower() in titulo) + 10 * sum(p in titulo for p in palabras) + 5 * (consulta.lower() in cuerpo) + 1
    return sorted((x for x in todos if puntos(x)), key=puntos, reverse=True)


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    consulta = " ".join(sys.argv[1:])
    if consulta == "--indice":
        for pagina in PAGINAS:
            for numero, titulo, _ in apartados(pagina):
                print(numero, titulo)
        return 0
    try:
        hallados = buscar(consulta)
    except OSError as error:
        print(f"No he podido leer Wahapedia ({error}). Abre {BASE}core-rules/ a mano.")
        return 1
    for pagina, numero, titulo, cuerpo in hallados[:MAXIMO]:
        print(f"\n## [{numero}] {titulo}  ({BASE}{pagina}/)\n{cuerpo[:2500]}")
    if len(hallados) > MAXIMO:
        print("\nMás apartados:", " · ".join(f"[{n}] {t}" for _, n, t, _ in hallados[MAXIMO:30]))
    if not hallados:
        print("Nada. Prueba con el término en inglés o con --indice.")
    return 0 if hallados else 1


if __name__ == "__main__":
    sys.exit(main())
