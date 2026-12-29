---
name: duda-reglas
description: Resuelve una duda de reglas de Warhammer 40k (11ª edición) sin inventar - verifica con Furriel lo verificable, separa lo que es de memoria, enseña la secuencia y guarda lo aprendido. Úsalo con cualquier pregunta de reglas, fases, estratagemas o interacciones.
---

# Duda de reglas

## 1. Primero lo que ya está en el proyecto
Busca con `grep` en este orden y responde con lo que encuentres y su fuente:
1. `conocimiento/reglas-aprendidas.md` (confirmado por el jugador: manda sobre lo demás).
2. `conocimiento/reglas-basicas-11ed.md` (fases, cargas, transportes, objetivos, estratagemas de reglamento).
3. `conocimiento/reglas-11ed-<faccion>.md`, `unidades-<faccion>.md` y `combos-<faccion>.md`.
4. `conocimiento/misiones/` si es de puntuación.

## 2. Lo que Furriel puede confirmar
- Perfiles, habilidades (nombres), armas, palabras clave, quién puede liderar a quién → `get_unit` / `search_units`.
- Estratagemas: nombre, coste, tipo, turno y fase → `get_detachment`.
- Misiones primarias por Force Disposition → `mission_matchup`.
- Puntos, mejoras y legalidad de lista → `faction_overview` (filtrado), `validate_list`.

## 3. El texto exacto de la regla
Furriel no da el texto de reglas. Si no está en el proyecto o necesitas la frase exacta, usa el buscador del reglamento:

`python3 .claude/skills/duda-reglas/regla.py "rapid disembark"` (o un número, `18.04`, o `--indice`)

Lee el reglamento, el apéndice y el mazo de misiones de Wahapedia 11ª, con sus FAQ. Cita el número y el enlace. Para fichas y facciones, `https://wahapedia.ru/wh40k11ed/`. Después añádelo al fichero de `conocimiento/` que toque.
- Solo si no puedes leerlo: dilo, pide una captura de la app o del libro y, si explicas algo, márcalo "⚠️ de memoria, puede haber cambiado en 11ª".
- Lee la frase completa: quién, cuándo, a qué distancia y qué excluye (palabras clave). La mayoría de los errores salen de saltarse una de esas cuatro.
- Si es una interacción dudosa, da tu lectura marcada ⚠️ y dile cómo resolverla en mesa: hablarlo con el rival antes de la partida, o preguntar al árbitro en torneo.
- **En plena partida:** primero la respuesta en una o dos frases; el porqué, después.

## 4. Enseñar, no solo responder
- Sitúa la regla en la **secuencia del turno** (fase y paso) y en un ejemplo con unidades de su ejército.
- Si la duda revela un hueco de base (p. ej. no sabe en qué fase se puntúa), apúntalo en `progreso.md` → "Secuencia del turno y reglas básicas".

## 5. Guardar
Cuando el jugador confirme la regla (lo leyó o se lo dijo un árbitro), añádela a `conocimiento/reglas-aprendidas.md` con fuente y fecha (AAAA-MM-DD).
