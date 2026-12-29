---
name: preparar-partida
description: Prepara una partida de Warhammer 40k antes de jugarla - qué Force Disposition elegir, misión primaria resultante, secundarias (Fijas o Tácticas), mesa y despliegue, amenazas del rival, plan de despliegue y de rondas, y chuleta para la mesa. Úsalo cuando el jugador diga que va a jugar, que tiene partida o torneo, o pida un plan.
---

# Preparar partida

Objetivo: que el jugador llegue a la mesa sabiendo **cómo va a puntuar**, **qué le puede matar** y **qué hace cada unidad**. Nada de reglas de memoria (ver CLAUDE.md).

Lee antes: el **plan de batalla** de su lista en `listas/` (parte de ahí y adáptalo a este rival y esta mesa; no lo rehagas desde cero), `conocimiento/misiones/primarias.md`, `secundarias.md`, `mesas-y-despliegues.md`, y `conocimiento/macro.md` / `micro.md` para justificar las decisiones.

## 1. Recoger datos (pregunta solo lo que falte, en un único mensaje)
- Su lista: la **vigente** según `listas/README.md` (confirma en una línea que juega esa), otro fichero de `listas/`, lista de Furriel (`my_lists` → `get_my_list`) o texto pegado.
- Rival: facción, y su lista si la conoce. Mira si hay ficha en `conocimiento/rivales/`.
- Tamaño de partida y si es amistosa o torneo (en torneo la disposición suele fijarse al entregar la lista).
- Destacamentos del rival si los sabe → qué Force Dispositions tiene disponibles (`get_detachment` / `faction_overview` filtrado).
- Mesa (color o layout de escenografía) y despliegue, si los saben.

## 2. Misión
1. **Elegir disposición:** el jugador puede elegir entre las disposiciones de sus destacamentos (ver su ficha en `listas/`). Para cada disposición posible del rival, mira en la matriz de `primarias.md` qué primaria le tocaría con cada opción suya. Recomienda una, con el porqué, y di contra qué disposición rival sale peor. Si el rival tiene varias opciones, cubre las 2 más probables.
2. **Primaria:** con las dos disposiciones (o la más probable), `mission_matchup`. Explica en 3-4 frases qué puntúa él, qué puntúa el rival y dónde chocan (`contested`). Traduce a decisiones con momento: "necesitas 2 objetivos fuera de casa **al final de tu fase de Mando** desde ronda 2, o sea, que aguanten el turno rival".
3. **Secundarias:** recomienda Fijas o Tácticas para esta partida según `secundarias.md` (para un novato suelen ser más sencillas las Fijas, salvo que el fichero diga otra cosa). Si son Fijas, propone las 2 cartas que mejor encajan con su lista y contra este rival. Si son Tácticas, dile qué cartas descartar casi siempre (por 1 PM) con su lista.
4. **Mesa y despliegue:** con `mesas-y-despliegues.md`, explica dónde están casa y objetivos centrales, cuánta distancia hay hasta la zona rival y qué tipo de escenografía hay (dónde esconderse, por dónde cargan). Si no sabe la mesa, prepara la más probable y avisa.

## 3. Ejércitos
0. **Combos:** saca de la ficha de la lista y de `conocimiento/combos-<faccion>.md` los 3-4 que sirven contra este rival, con la fase y el **orden** de activación, y mételos en la chuleta.
1. **Su lista:** asigna rol a cada unidad (ancla / martillo / pantalla / mensajero, ver `conocimiento/fundamentos.md` §2), pensando en la primaria y las secundarias elegidas. Si una unidad no tiene rol claro, dilo.
2. **Amenazas del rival:** las 2-3 unidades que más le pueden hacer daño o quitar puntos. Usa `get_unit` para M, alcance de armas y daño; da el **alcance de amenaza** aproximado (movimiento + alcance) para que mida en mesa.
3. **Estratagemas:** de sus destacamentos (`get_detachment` y `conocimiento/reglas-11ed-<faccion>.md`), elige 3-4 útiles para *esta* partida, con coste y fase. Para el texto exacto, enlace de Furriel/Wahapedia.
4. **Reglas de ejército por ronda:** si su facción elige algo cada ronda (p. ej. las doctrinas de combate de los Marines Espaciales), plan orientativo de qué usar en cada una.

## 4. Plan
- **Despliegue:** qué va escondido, qué va delante, qué va en reserva y por qué. Qué pasa si empieza él / si empieza el rival.
- **Rondas 1-2:** qué objetivos toma, qué unidad hace qué, qué secundaria busca.
- **Rondas 3-5:** cómo cierra la partida; qué tiene que seguir vivo al final (ojo a lo que se puntúa al final de la batalla y a la ronda 5, que suele puntuar al final del turno).
- **Si sale mal:** 1 plan B (p. ej. "si pierdes el centro en ronda 2, cambia a…").

## 5. Chuleta
Escríbela en `diario/partidas/AAAA-MM-DD-<faccion-rival>-plan.md` (fecha absoluta) en **una página**:
- Disposición elegida y por qué; primaria de cada uno en 3 líneas, con **cuándo** se puntúa.
- Secundarias: Fijas (cuáles) o Tácticas (cuáles descartar).
- Mesa/despliegue: casa, centrales, coberturas clave.
- Roles de unidades, 3-4 estratagemas (nombre · PM · fase · cuándo), y la regla de ejército de cada ronda si su facción tiene (p. ej. doctrinas).
- Amenazas rivales con su alcance.
- Los 2 puntos del **foco actual** de `progreso.md` como recordatorio ("este turno: ¿qué me da puntos?").

Antes de entregarla, comprueba que cada unidad y estratagema de la chuleta está en la lista **que juega hoy**, no en una anterior, y que las doctrinas caben en su límite de usos.

Termina diciendo que después de jugar use `/analizar-partida`.
