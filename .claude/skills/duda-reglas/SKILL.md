---
name: duda-reglas
description: Resuelve una duda de reglas de Warhammer 40k (11ª edición) sin inventar - verifica con Furriel lo verificable, separa lo que es de memoria, enseña la secuencia y guarda lo aprendido. Úsalo con cualquier pregunta de reglas, fases, estratagemas o interacciones.
---

# Duda de reglas

## 1. Primero lo que ya está verificado
Busca en `conocimiento/reglas-aprendidas.md`. Si está, responde con eso y su fuente.

## 2. Lo que Furriel puede confirmar
- Perfiles, habilidades (nombres), armas, palabras clave, quién puede liderar a quién → `get_unit` / `search_units`.
- Estratagemas: nombre, coste, tipo, turno y fase → `get_detachment`.
- Misiones primarias por Force Disposition → `mission_matchup`.
- Puntos, mejoras y legalidad de lista → `faction_overview` (filtrado), `validate_list`.

## 3. El texto exacto de la regla
Furriel no da el texto de reglas. Entonces:
- Explica cómo **suele** funcionar y márcalo claramente: "⚠️ de memoria, puede haber cambiado en 11ª".
- Dale el enlace de la ficha o facción en Furriel (las respuestas traen `url`) o dile dónde mirarlo en el libro/Wahapedia.
- Si es una interacción dudosa, dile cómo resolverla en mesa: hablarlo con el rival antes de la partida, o preguntar al árbitro en torneo.

## 4. Enseñar, no solo responder
- Sitúa la regla en la **secuencia del turno** (fase y paso) y en un ejemplo con unidades de su ejército.
- Si la duda revela un hueco de base (p. ej. no sabe en qué fase se puntúa), apúntalo en `progreso.md` → "Secuencia del turno y reglas básicas".

## 5. Guardar
Cuando el jugador confirme la regla (lo leyó o se lo dijo un árbitro), añádela a `conocimiento/reglas-aprendidas.md` con fuente y fecha (AAAA-MM-DD).
