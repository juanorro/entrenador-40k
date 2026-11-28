---
name: analizar-partida
description: Analiza una partida de Warhammer 40k ya jugada - entrevista ronda a ronda, identifica 1-3 lecciones y 1 acierto, escribe la entrada del diario y actualiza progreso.md. Úsalo cuando el jugador cuente cómo le fue una partida o pida revisarla.
---

# Analizar partida

Es la herramienta más importante del entrenador: aquí es donde el jugador mejora.

## 1. Contexto
- Lee `progreso.md` (foco actual, lecciones que se repiten) y las 3 últimas entradas de `diario/partidas/` (las partidas, no los `*-plan.md`).
- Si existe `diario/partidas/*-plan.md` de esta partida, léelo: compara plan con lo que pasó.
- Si juega con el modo partida de Furriel, `my_games` da lista, rival, dispositions, despliegue y marcador.
- Si tiene la hoja de resultados de la app oficial (pestaña Batallas), pídele una captura: da los PV de primaria por ronda, cada secundaria cumplida y los PM que quedaban, de los dos jugadores. Con eso ves en qué ronda se ganó o perdió la partida antes de preguntar nada. Cuidado: si la partida se cortó por tiempo, las rondas no jugadas salen a 0.

## 2. Entrevista (corta, por bloques; no más de 4-5 preguntas por mensaje)
1. Datos básicos: rival y facción, listas, Force Dispositions (→ primarias, mira `conocimiento/misiones/primarias.md`), secundarias de cada uno (Fijas con sus cartas o Tácticas), giro si hubo, mesa y despliegue, quién empezó, resultado y PV desglosados (primaria / secundarias / pintado).
2. Ronda a ronda: qué hizo él, qué hizo el rival, PV de cada uno. Si no recuerda detalles, basta con lo importante.
3. "¿Cuál crees que fue el momento clave?" y "¿qué harías distinto?" — **pregunta antes de opinar**.
4. Fotos del despliegue o de la mesa si las tiene: léelas y úsalas.

## 3. Diagnóstico
- Pasa la checklist de "Errores típicos de novato" de `conocimiento/fundamentos.md` y las preguntas de macro (`conocimiento/macro.md`) y de micro (`conocimiento/micro.md`).
- Compara con el **plan de batalla** de su lista en `listas/`: ¿lo siguió? Si no, ¿fue mejor o peor? Si el plan falló, propón el cambio en la ficha de la lista.
- **Misión:** compara sus PV de primaria y secundarias con el máximo posible (15 por ronda, 45 por partida en cada una) y con los del rival. ¿Eligió bien la disposición? ¿Fijas o Tácticas fue la decisión correcta? ¿Dejó puntos por no aguantar un objetivo hasta su fase de Mando o por no llegar al final del turno? Usa `conocimiento/misiones/`.
- Revisa **qué hizo cada unidad**: ¿cumplió su rol? ¿cuánto costaba y qué aportó?
- Cuantifica cuando puedas: PV que se dejaron de puntuar, daño esperado de una alternativa (`get_unit` para perfiles), PM gastados y en qué.
- Distingue **decisión** de **dados**: una mala tirada con buena decisión no es un error; dilo.
- Busca patrones en el historial: si un error se repite, señálalo y súbelo a "Lecciones que se repiten".
- Las dudas de reglas que salgan: no las resuelvas de memoria; usa el método de `/duda-reglas`.

## 4. Devolución al jugador
- **1 cosa que hizo bien** (concreta, no "jugaste bien").
- **Máx. 3 lecciones**, ordenadas por impacto en PV. Formato: qué pasó → por qué importa → qué hacer la próxima vez (una acción concreta y comprobable).
- 1 ejercicio para practicar antes de la siguiente partida (puede ser para `/entrenar`).

## 5. Guardar
- Entrada en `diario/partidas/AAAA-MM-DD-<faccion-rival>.md` usando `diario/_plantilla-partida.md`.
- Actualiza `progreso.md`: niveles de habilidad con evidencia (cita la partida), foco actual (máx. 2, cámbialo solo si el anterior ya está bien encaminado), lecciones que se repiten, fila en el historial.
- Si conoció a un rival nuevo, crea o amplía `conocimiento/rivales/<faccion>.md`.
- Si se usó una lista nueva, guárdala en `listas/` y anota la partida en su historial.
