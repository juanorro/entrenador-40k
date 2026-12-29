# Reglas básicas de Warhammer 40.000, 11ª edición (micro y macro)

> Investigado el 2026-11-25 y revisado el 2026-12-29 con el reglamento completo. Resumen con palabras propias, no es el texto oficial.
> Fuente principal: Wahapedia, Core Rules 11ª: https://wahapedia.ru/wh40k11ed/the-rules/core-rules/ (los números entre corchetes, como [09.06], son las secciones de esa página).
> Complementos: artículos #New40k de Warhammer Community (2026). Lo que solo sale en webs secundarias va marcado como tal.
> **SIN VERIFICAR** = no lo encontré en una página de 11ª, o la extracción era ambigua. Antes de enseñarlo como regla, confírmalo con el reglamento o la app.

## Dónde está cada regla

Texto completo, con sus FAQ: `python3 .claude/skills/duda-reglas/regla.py <número o término en inglés>`.

| Tema | Aquí | Reglamento |
|---|---|---|
| Turno, fases y PM | §1, §10 | [07], [08] |
| Coherencia, medir, zona de amenaza | §2 | [01.04], [03] |
| Movimiento, avanzar, retroceder | §3 | [09] |
| Reservas y Deep Strike | §4 | [20], [24.09] |
| Transportes y desembarcos | §4 | [18] |
| Atacar: impactar, herir, salvar, daño | §5 | [04], [05], [06] |
| Terreno, cobertura, Hidden | §5 | [13] |
| Palabras clave de armas | §5 | [24] |
| Carga | §6 | [11] |
| Combate | §7 | [12] |
| Objetivos y acciones | §8 | [14], [16] |
| Battle-shock | §9 | [01.07], [08.03] |
| Estratagemas | §10 | [15] |
| Personajes y unidades unidas | §11 | [19] |
| Montar el ejército, mejoras | «Montar el ejército» | [25] |
| Misiones y despliegue | `misiones/` | https://wahapedia.ru/wh40k11ed/the-rules/mission-deck-2026-27/ |
| Casos raros y definiciones | — | https://wahapedia.ru/wh40k11ed/the-rules/rules-appendix/ |

## Chuleta de cifras clave

| Concepto | Cifra 11ª | Sección |
|---|---|---|
| Coherencia | 2" en horizontal y 5" en vertical de al menos otro modelo, **y** 9" en horizontal y 5" en vertical de todos los demás | [03.03] |
| Zona de amenaza (engagement range) | **2"** en horizontal y 5" en vertical | [03.04] |
| Declarar carga | Tener un enemigo a 12" o menos. Se tiran 2D6 y los objetivos se eligen **después** de tirar | [11.02] |
| Pile-in / consolidación | Hasta **3"** cada una | [12.02], [12.07] |
| Pile-in sin estar trabado | Hacia enemigos a 5" o menos | [12.02] |
| Consolidar hacia objetivo o hacia enemigo | Hay que estar a 3" o menos de él | [12.08] |
| Deep Strike / entrada de reservas | A **más de 8"** en horizontal de todo enemigo | [24.09], [20.04] |
| Reservas estratégicas | Desde la ronda 2. A 6" o menos de un borde. Nada en la zona de despliegue rival antes de la ronda 3. Si no han entrado al final de la ronda 3, se destruyen | [20.03], [20.04] |
| Límite de reservas | 50 % de los puntos de la partida | [20.01] |
| Infiltrators / Scouts | A más de 8" de enemigos (Infiltrators, además, a más de 8" de la zona de despliegue rival) | [24.20], [24.32] |
| Rango de objetivo con marcador | 3" en horizontal y 5" en vertical | [14.01.01] |
| Objetivo de terreno | Cuenta estar dentro del área de terreno | [14.02] |
| Hidden (detección) | 15" | [13.09] |
| Lone Operative | No es visible a más de 12" (o X") | [24.24] |
| PM | Ambos jugadores ganan 1 PM en **cada** fase de Mando, así que son 2 PM por ronda cada uno | [08] |
| Tirada de peligro (hazard) | D6: con 1-2 falla y causa 1 herida mortal (3 si todos los modelos son MONSTER/VEHICLE) | [06.03] |

---

## 1. Secuencia de la ronda y del turno

Fuente: https://wahapedia.ru/wh40k11ed/the-rules/core-rules/ ([07], [08])

- **Partida:** suele durar 5 rondas de batalla. La misión fija cuántas y quién juega primero [07.03].
- **Ronda de batalla:** Inicio de ronda → turno de cada jugador → Final de ronda. En el inicio y el final se resuelven primero las reglas que no son de misión y después las de la misión.
- **Turno de un jugador:** paso de Inicio de turno → **Mando → Movimiento → Disparo → Carga → Combate** → paso de Final de turno.
- **Final de turno:** primero se resuelven las reglas que no son de misión, después la puntuación de la misión. Aquí cada unidad que esté fuera de coherencia pierde modelos hasta recuperarla [03.03].
- **Fase de Mando, por pasos:**
  1. Inicio de fase.
  2. **Gain Core CP:** los **dos** jugadores ganan 1 PM.
  3. **Battle-shock step:** el jugador activo hace una tirada de battle-shock por cada unidad suya que ya esté en battle-shock o que esté a la mitad de su fuerza o por debajo.
  4. Habilidades de mando (otras reglas de la fase).
  5. Final de fase.
- **Fase de Movimiento:** se eligen las unidades de una en una. **Todas** deben elegirse antes de acabar la fase, aunque sea para quedarse quietas. Las reservas también se eligen aquí; ya no hay un paso de "Refuerzos" aparte [09.02.03].
- **Fase de Disparo:** se elige cada unidad y un tipo de disparo (ver la sección 5).
- **Fase de Carga:** se declaran y resuelven las cargas unidad por unidad (sección 6).
- **Fase de Combate:** primero todos los pile-in, después el paso de Combate y al final todas las consolidaciones (sección 7).

## 2. Coherencia, medición y peanas

Fuente: https://wahapedia.ru/wh40k11ed/the-rules/core-rules/ ([03.03], [03.04], [17.02])

- **Coherencia:** cada modelo tiene que estar a 2" en horizontal (5" en vertical) de al menos otro modelo de su unidad **y** a 9" en horizontal (5" en vertical) de todos los demás. La unidad debe formar un único grupo continuo. Se comprueba al desplegar y al final de cada movimiento.
- **Si se pierde la coherencia:** en el Final de turno se retiran modelos de uno en uno hasta recuperarla. Cuentan como destruidos, pero no activan reglas de "al ser destruido". Una FAQ dice que sí cuentan para las misiones.
- **Número de modelos:** la regla es la misma para todas las unidades, sin excepciones por tamaño [03.03].
- **Medir:** en pulgadas, desde y hasta la parte más cercana de la **peana**, salvo que una regla diga otra cosa.
- **Modelos sin peana (palabra clave FRAME):** se mide a su punto más cercano. Al moverlos se pueden girar sobre su eje central [17.02].
- **Zona de amenaza (engagement range): 2" en horizontal y 5" en vertical.** Si un modelo tuyo está dentro de la zona de amenaza de un enemigo, las dos unidades están **trabadas** (engaged). Pasar por la zona de amenaza enemiga durante un movimiento **no** traba a la unidad (FAQ).

## 3. Movimiento

Fuente: https://wahapedia.ru/wh40k11ed/the-rules/core-rules/ ([09.04]–[09.07], [03.01], [13.06], [17.01], [21.03]) · cambio de zona de amenaza: https://www.warhammer-community.com/en-gb/articles/m3son4il/new40k-combat-changes-shake-up-fighting-in-the-new-edition/

| Tipo | Distancia máxima | Requisito | Qué impide después |
|---|---|---|---|
| Quedarse quieto | 0 | Ninguno | Nada. Activa, por ejemplo, el +1 de [HEAVY] y la mejor tirada de Indirect |
| Movimiento normal | M | Empezar y acabar sin estar trabado. Uno por fase | Nada. Se puede disparar con normalidad y cargar |
| Avanzar | M + 1D6 | No estar trabado | No puede cargar ni empezar acciones en todo el turno. No puede hacer disparo normal: solo **disparo de asalto** con armas [ASSAULT] |
| Retroceder (fall back) | M | Estar trabado y acabar sin estarlo | En todo el turno no puede **disparar, cargar ni empezar acciones** |

- **Dos formas de retroceder:**
  - **Ordered Retreat:** solo si la unidad no está en battle-shock.
  - **Desperate Escape:** obligatoria si está en battle-shock. Cada modelo hace una tirada de peligro (1-2 = 1 herida mortal) y puede atravesar modelos enemigos. Si la unidad la usa sin estar en battle-shock, después tiene que hacer una tirada de battle-shock.
- **Atravesar modelos:** puedes pasar a través de modelos amigos y por cualquier hueco por el que quepa la peana. **No** puedes atravesar peanas enemigas ni acabar encima de otro modelo.
  - Durante el movimiento sí puedes pasar por la zona de amenaza enemiga, pero no acabar dentro de ella (solo cargando se acaba trabado).
- **MONSTER/VEHICLE [17.01]:** en movimiento normal y en avance pueden atravesar modelos amigos y enemigos, incluidos MONSTER/VEHICLE amigos (desde diciembre de 2026), pero no MONSTER/VEHICLE **enemigos**. Una FAQ lo extiende a otros tipos de movimiento.
- **Super-Heavy Walker [24.35]:** atraviesa modelos (salvo TITANIC) y terreno de 4" de alto o menos.
- **Escenografía [13.02], [13.06]:**
  - **Expuesta** (cráteres, alambradas) y **ligera** (barricadas, muretes): cualquier modelo la cruza sin problema.
  - **Densa** (edificios, ruinas, bosques): INFANTRY, BEASTS, SWARM y MOBILE la atraviesan en horizontal; INFANTRY, BEASTS y SWARM también pueden subir y bajar por dentro.
  - El resto de modelos solo cruzan en horizontal las partes de 2" de alto o menos. Si son más altas tienen que trepar por fuera, sin atravesar suelos ni techos, y no pueden acabar en un piso que no sea el de abajo.
  - **Movimiento vertical:** se mantiene a 1/2" o menos en horizontal del elemento y cuenta para la distancia total.
- **Volar (FLY), "take to the skies" [21.03]:** se declara antes de mover, y antes de tirar si es avance o carga. Vale para movimiento normal, avance, retroceso y carga.
  - Se restan **2"** a la distancia máxima. La habilidad **Hover** quita esta penalización [24.17].
  - No se cuenta la distancia vertical.
  - Se atraviesan todos los modelos (también enemigos y MONSTER/VEHICLE) y todo el terreno.
  - Ejemplo de la FAQ: con una carga de 9" volando, la distancia máxima es 7".
- **Surge move [21.02]:** solo existe si una regla la activa. La unidad no puede estar en battle-shock ni trabada, ni haber movido en esa fase. Se mueve hacia el enemigo más cercano e intenta acabar trabada con él.
- **AIRCRAFT [23]:** empiezan siempre en reservas estratégicas y solo hacen movimientos de entrada (ingress). Al final del turno del rival vuelven a reservas. Cualquiera puede atravesarlos. Estar trabado solo con un AIRCRAFT no impide moverse.

## 4. Reservas, despliegues especiales y transportes

Fuente: https://wahapedia.ru/wh40k11ed/the-rules/core-rules/ ([18], [20], [24.09], [24.20], [24.31], [24.32], [15.07]) · ingress a 8": https://www.warhammer-community.com/en-gb/articles/m3son4il/new40k-combat-changes-shake-up-fighting-in-the-new-edition/

**Reservas estratégicas [20]**
- Se colocan en el paso Declare Battle Formations. Las FORTIFICATION no pueden ir a reservas.
- **Límite:** las unidades en reservas, contando las que van dentro de transportes en reservas, no pueden sumar más del **50 %** de los puntos de la partida. Este límite solo se aplica antes de la batalla.
- **Llegada:** con un **ingress move**, desde la **2ª ronda** salvo que una regla diga otra cosa. Se hace en la fase de Movimiento.
- **Ingress move:**
  - La unidad tiene que quedar **completamente a 6" o menos** de algún borde del tablero.
  - Tiene que quedar a **más de 8"** en horizontal de todo enemigo.
  - **Antes de la 3ª ronda** no puede poner ningún modelo en la zona de despliegue rival.
- **Después del ingress:** la unidad no puede hacer ningún otro tipo de movimiento hasta el inicio de la siguiente fase de Carga. Así que **sí puede cargar** ese turno, pero necesita sacar al menos 9 en la carga (WC).
  - Disparar no le está prohibido: el ingress no cuenta como avance.
  - [HEAVY] no da el +1 porque la unidad se ha desplegado ese turno.
- **Si no llegan:** al final de la **3ª ronda** se destruyen las unidades que no hayan hecho su ingress (salvo excepciones de transportes y unidades recolocadas). Y al final de la partida se destruye todo lo que siga en reservas.
- **Rapid Ingress** (estratagema, 1 PM): al final de la fase de Movimiento del rival, una unidad en reservas hace su ingress. No se puede usar en la 1ª ronda.

**Deep Strike [24.09]**
- Solo si **todos** los modelos de la unidad tienen la habilidad.
- Su ingress puede ponerla **en cualquier punto** a más de 8" en horizontal de los enemigos, **incluida la zona de despliegue rival**.
- Sigue llegando desde la 2ª ronda y se destruye si no ha entrado al final de la 3ª.

**Infiltrators [24.20]**
- Solo si todos los modelos la tienen.
- Al desplegar, la unidad se puede poner en cualquier sitio a **más de 8"** en horizontal de la zona de despliegue rival **y** de todo enemigo.

**Scouts X" [24.31], [24.32]**
- Solo si todos los modelos la tienen. En el paso de habilidades previas a la batalla, la unidad puede hacer una de estas tres cosas:
  - Si estaba en reservas, desplegarse completamente dentro de tu zona de despliegue.
  - Si está completamente dentro de tu zona, hacer un **scout move** de hasta X" y acabar a **más de 8"** en horizontal de los enemigos.
  - Si va en un DEDICATED TRANSPORT y todos los embarcados tienen Scouts, mover el transporte.

**Transportes [18]**
- En Declare Battle Formations, cada DEDICATED TRANSPORT tiene que llevar una unidad dentro. Si queda vacío, se destruye.
- **Embarcar:** a partir de la 1ª ronda, después de un movimiento normal, un avance o un retroceso. Todos los modelos tienen que estar a **3"** o menos del transporte, la unidad no puede haberse desplegado ese turno y tiene que haber sitio dentro. Una unidad embarcada "no está en el campo de batalla".
- **Desembarcar** (solo en tu fase de Movimiento):
  - No se puede si la unidad ha embarcado en esa fase.
  - No se puede si el transporte ha **avanzado o retrocedido** en esa fase.
  - El tipo de desembarco depende de lo que haya hecho el transporte:

| Tipo | Cuándo | Distancia | Qué pasa después |
|---|---|---|---|
| **Táctico** | El transporte se ha quedado quieto o aún no ha movido | 3" | La unidad hace a continuación un movimiento normal o un avance |
| **Rápido** | El transporte ha hecho un movimiento normal o un ingress | 3" | Sigue las mismas restricciones que el transporte (por ejemplo, más de 8" de enemigos tras un ingress). **No puede cargar** ese turno |
| **De combate** | En los demás casos | 6" | Cada modelo hace una tirada de peligro. Puede quedar trabado con los enemigos que estén trabados con el transporte. La unidad queda en **battle-shock** y **no puede cargar** |
| **De emergencia** | El transporte es destruido | 6" | Tirada de peligro por modelo. Se colocan lo más cerca posible, mejor sin quedar trabados. El modelo que no quepa se destruye. La unidad queda en battle-shock y no puede cargar |

- **Assault Disembark y Shock Disembark** (3"): [18.06], [18.07]: los da la ficha del transporte. Ejemplos: Assault Ramp (Land Raider) y Rapid Disembarkation (Impulsor, tras avanzar). Lee esa ficha y las reglas 18.06-18.07 para lo que se puede hacer después.
- **Disparar tras un desembarco rápido:** sí. Solo prohíbe declarar cargas [18.04], y el disparo normal pide no estar trabado y no haber avanzado [10.04].
- **Firing Deck X [24.14]:** hasta X modelos embarcados prestan un arma cada uno al transporte. Esas unidades ya no pueden disparar ese turno.

## 5. Disparo

Fuente: https://wahapedia.ru/wh40k11ed/the-rules/core-rules/ ([04], [05], [06], [10], [13.07]–[13.11], [17.03], [22.05], [24]) · cobertura y Hidden: https://www.warhammer-community.com/en-gb/articles/xlppkx5s/new40k-take-cover-with-updated-terrain-rules/

**Tipos de disparo [10.04]–[10.07]**

| Tipo | Requisitos | Qué permite |
|---|---|---|
| **Normal** | No estar trabado y no haber avanzado | Disparar con normalidad. Después no puede empezar acciones en esa fase |
| **De asalto** | No estar trabado, haber avanzado y tener armas [ASSAULT] | Solo dispara con las armas [ASSAULT] |
| **A quemarropa (close-quarters)** | Estar trabado, no haber avanzado y tener armas [CLOSE-QUARTERS] o ser MONSTER/VEHICLE | Dispara a las unidades con las que está trabada. Los MONSTER/VEHICLE tienen **-1 a impactar**, salvo con un arma [CLOSE-QUARTERS] contra la unidad trabada. Los demás modelos solo usan armas [CLOSE-QUARTERS] contra enemigos trabados |
| **Indirecto** | No estar trabado, no haber avanzado y tener armas [INDIRECT FIRE] | Puede apuntar a unidades que no ve, pero el objetivo tiene cobertura y no se repiten las tiradas para impactar. **Falla con un 1-5 natural**; solo con 1-3 si la unidad se quedó quieta y alguna unidad amiga ve al objetivo |

- **"Big Guns Never Tire" ya no existe con ese nombre.** Su papel lo cumple el disparo a quemarropa de MONSTER/VEHICLE.
- **[PISTOL] equivale a [CLOSE-QUARTERS]** y se está sustituyendo por esa palabra clave [24.27].
  - Con otro tipo de disparo, cada modelo que no sea MONSTER/VEHICLE elige: o dispara sus armas [CLOSE-QUARTERS] o el resto, no ambas.
- **A quién se puede disparar [04.02]:** a unidades **visibles**, **a alcance** y **no trabadas**.
  - **Excepción [17.03]:** a un MONSTER/VEHICLE enemigo trabado sí se le puede disparar, con -1 a impactar y **nunca con [BLAST]**. La salvedad es un ataque [CLOSE-QUARTERS] de una unidad trabada con él.
- **Visibilidad [06.01]:** la línea de visión va de cualquier parte del modelo que mira a cualquier parte del objetivo, sin tener en cuenta los modelos de las dos unidades implicadas.
  - "Visible" = se ve alguna parte del modelo.
  - "Totalmente visible" = se ve todo lo que da hacia el que mira.
- **Escenografía y visión:**
  - **Obscuring [13.10]:** las áreas con terreno ligero o denso tapan la visión. Si **todas** las líneas de visión cruzan un área así, los modelos no se ven. No cuentan las áreas en las que estén los propios modelos.
  - **Solid [13.11]:** el terreno denso no deja ver a través de huecos cerrados que estén a 3" o menos del suelo.
- **Cobertura [13.08]:** la unidad la tiene si **todos** sus modelos cumplen una de estas condiciones:
  - Son INFANTRY, BEASTS o SWARM y están dentro de un área de terreno.
  - No son totalmente visibles por culpa del terreno que hay en medio.
  - **Efecto: el atacante empeora su BS en 1.** Se comprueba con cada modelo que dispara.
- **Hidden [13.09]:** los modelos INFANTRY, BEASTS o SWARM dentro de un área con terreno ligero o denso están ocultos si su unidad **no ha disparado ni este turno ni el anterior**.
  - Un modelo oculto solo se ve desde **15"** o menos (rango de detección).
  - Gone to Ground resta 3" a ese rango.
  - En el primer turno se considera que nadie disparó "el turno anterior", así que **todo empieza oculto** [13.09.01].
- **Plunging Fire [22.05]:** +1 a la BS contra unidades visibles con modelos a ras de suelo en estos casos:
  - El que dispara está sobre una pieza de terreno de 3" o más de altura.
  - El que dispara es TOWERING y el objetivo está a 12" o menos.
  - No afecta a los AIRCRAFT.
- **Lone Operative [24.24]:** si no va unida a otra unidad, no es visible a más de 12" (o X"). Tampoco se le puede disparar con [INDIRECT FIRE] desde más lejos.
  - Una unidad unida solo la tiene si todos sus modelos la tienen.
- **Stealth [24.33]:** si todos los modelos la tienen, la unidad tiene cobertura contra todos los ataques a distancia.
- **Ignores Cover [24.18]:** anula la cobertura, **salvo la de Stealth** (cambio de diciembre de 2026).

**Secuencia de ataque y reparto de heridas [05]**
- El orden es impactar → herir → salvar → daño.
  - Impactar: un 1 natural siempre falla y un 6 natural es **crítico**.
  - Herir: se compara la Fuerza con la Resistencia.
- **Grupos de asignación [05.03]:** el defensor hace un grupo por cada modelo CHARACTER y otro por cada conjunto de modelos con iguales W, Sv e InSv. Después fija el orden:
  - Primero los grupos que no son CHARACTER y tienen modelos heridos.
  - Los CHARACTER nunca van antes que los demás grupos.
  - Un CHARACTER herido va antes que uno sin heridas.
- **Las salvaciones se tiran todas juntas** y se resuelven **de la tirada más baja a la más alta** contra el grupo que toque. Si se destruye todo el objetivo, los ataques que sobran se pierden.
- **Heridas mortales [06.02]:** las asigna el dueño, de una en una, en este orden: no-CHARACTER herido → otro no-CHARACTER → CHARACTER herido → CHARACTER. El daño normal se resuelve antes que las mortales.
- **Tabla de herir [05.02]:** F ≥ 2×R: 2+ · F > R: 3+ · F = R: 4+ · F < R: 5+ · F ≤ R/2: 6+. Un 1 natural falla siempre y un 6 natural es **herida crítica**.
- **Salvar [05.03], [05.04]:** tira **el defensor**, un dado por ataque que hiere. Un 1 natural siempre recibe el daño. Se salva si el dado iguala o supera la invulnerable (el FP no le afecta) o si, tras restar el FP, iguala o supera la Sv. Ejemplo: Sv 3+ contra FP -1 necesita un 4.

**Palabras clave de armas y habilidades [24]**

| Palabra clave | Qué hace |
|---|---|
| [ASSAULT] | Permite el disparo de asalto (tras avanzar) |
| [HEAVY] | +1 a impactar si la unidad no está trabada, no se ha desplegado este turno y ningún modelo ha movido más de 3" |
| [RAPID FIRE X] | +X ataques si el objetivo está a la mitad del alcance o menos |
| [BLAST] / [BLAST X] | +1 (o +X) ataque por cada 5 modelos de la unidad objetivo, redondeando hacia abajo. No se puede usar contra MONSTER/VEHICLE trabados |
| [CLEAVE X] | En cuerpo a cuerpo, +X ataques por cada 5 modelos del objetivo si todos los ataques van a una sola unidad |
| [TORRENT] | Impacta automáticamente. No puede tener [INDIRECT FIRE] ni [PRECISION] |
| [MELTA X] | +X al daño si el objetivo estaba a la mitad del alcance o menos |
| [LANCE] | +1 a herir si la unidad ha cargado este turno |
| [PRECISION] | Si el objetivo tiene un CHARACTER visible, el jugador activo puede hacer que el grupo de ese personaje sea el primero en recibir |
| [DEVASTATING WOUNDS] | La herida crítica corta la secuencia y causa tantas heridas mortales como el Daño del arma, después del daño normal. Cada crítico solo puede matar **un** modelo |
| [LETHAL HITS] | El impacto crítico puede herir automáticamente. Entonces no hay tirada para herir, así que no puede ser herida crítica (no activa Devastating) |
| [SUSTAINED HITS X] | Cada impacto crítico genera X impactos más |
| [TWIN-LINKED] | Permite repetir la tirada para herir |
| [HAZARDOUS] | Después de atacar, una tirada de peligro por cada arma de este tipo usada. Con 1-2, 1 herida mortal (3 si la unidad es MONSTER/VEHICLE) |
| [ANTI-X Y+] | Contra la palabra clave X, una tirada para herir natural de Y+ es crítica |
| [INDIRECT FIRE] | Permite el disparo indirecto (ver arriba) |
| [CLOSE-QUARTERS] / [PISTOL] | Permite el disparo a quemarropa |
| [IGNORES COVER] | El objetivo no tiene cobertura |
| [ONE SHOT] | Se puede usar una vez por partida |
| [PSYCHIC] | Ignora los modificadores de BS/WS y los de la tirada para impactar |
| [EXTRA ATTACKS] | Se usa además de otra arma de combate |
| Feel No Pain X+ | Cada vez que se perdería una herida, se tira un D6; con X+ no se pierde |

## 6. Carga

Fuente: https://wahapedia.ru/wh40k11ed/the-rules/core-rules/ ([11], [15.08], [15.09], [15.11]) · https://www.warhammer-community.com/en-gb/articles/m3son4il/new40k-combat-changes-shake-up-fighting-in-the-new-edition/

- **Quién puede declarar:** una unidad en el tablero, **a 12" o menos de algún enemigo**, no trabada y que **no haya avanzado ni retrocedido** este turno.
  - Tampoco puede declarar si ha hecho un desembarco rápido, de combate o de emergencia, ni si ha empezado una acción.
- **Tirada:** 2D6; el resultado es la distancia máxima. **Primero se tira y después se eligen los objetivos**: una o más unidades enemigas a 12" o menos y a la distancia sacada o menos.
- **Mientras se mueve:**
  - Cada modelo tiene que acabar más cerca de un objetivo.
  - Si puede acabar a **1"** o menos de un objetivo, tiene que hacerlo. Si no llega a 1", le basta con quedar trabado (2").
- **Al terminar:** la unidad tiene que estar trabada con **todos** sus objetivos y con **ninguna** otra unidad enemiga. Cada modelo gana **Fights First** hasta el final del turno.
- **Si fallas:** la unidad no se mueve.
  - Un 2 sin modificadores no basta nunca, porque no se puede empezar la carga a 2" o menos.
  - Saliendo de un Deep Strike (más de 8") hace falta sacar al menos 9.
- **Disparo defensivo, Fire Overwatch (1 PM):** **solo al final de la fase de Movimiento del rival**. Ya no se hace durante la fase de Carga.
  - Una unidad amiga no trabada y no TITANIC hace un **snap shooting**.
  - Snap shooting: un único objetivo visible a **24"** o menos. **Solo impacta con un 6 natural**, sin tener en cuenta BS ni modificadores; esos impactos no son críticos y no se repiten.
  - ⚠️ Con [TORRENT] el texto no aclara si impacta solo o necesita el 6 (ver «Huecos» al final).
- **Heroic Intervention (1 PM):** al final de la fase de Carga del rival, una unidad tuya no trabada que esté a 12" o menos de algún enemigo hace una carga. Los VEHICLE solo pueden si son CHARACTER o WALKER. Antes de tirar se elige una modalidad:
  - **Leap to Defend** (sin coste extra): solo contra unidades que han cargado en esa fase.
  - **Into the Fray** (+1 PM): contra cualquier enemigo a 6" o menos, pero la tirada de carga se limita a un máximo de 6.
- **Crushing Impact (1 PM),** el antiguo Tank Shock: lo usa un MONSTER/VEHICLE justo después de cargar. Tira tantos D6 como su Resistencia contra una unidad trabada:
  - Cada 5+ hace 1 herida mortal al enemigo, con un máximo de 6.
  - Cada 1 hace 1 herida mortal a tu propia unidad.

## 7. Combate

Fuente: https://wahapedia.ru/wh40k11ed/the-rules/core-rules/ ([04], [12], [15.03], [15.12]) · https://www.warhammer-community.com/en-gb/articles/m3son4il/new40k-combat-changes-shake-up-fighting-in-the-new-edition/

- **Orden de la fase:** pile-in de todos → paso de Combate → consolidación de todos.
- **Pile-in [12.02], [12.03]:**
  - **Quién lo hace:** unidades trabadas, que hayan cargado este turno o que vayan a hacer un overrun fight.
  - **Cómo:** hasta **3"**, una vez por unidad. Empieza el jugador activo y luego se alterna.
  - **Hacia dónde:** si la unidad está trabada, hacia todos los enemigos con los que lo está. Si no, hacia uno o más enemigos a **5"** o menos.
  - **Restricciones:** los modelos en contacto de peana no se mueven. Cada modelo acaba más cerca del objetivo más cercano y trabado si puede. Quien estaba trabado tiene que seguir trabado con el mismo enemigo.
- **Quién lucha:** las unidades trabadas (o que lo estaban al empezar el paso) y las que han cargado. Es obligatorio luchar; el pile-in y la consolidación son opcionales.
  - Cada modelo elige un arma de combate, y **cada objetivo tiene que estar trabado con ese modelo**, es decir, a 2" o menos.
  - Un modelo no puede elegir más objetivos que ataques (A) tiene. Si reparte, al menos 1 ataque a cada objetivo.
  - No hay regla para luchar a través de un amigo: solo pega el modelo que está a 2" del objetivo [04.02].
- **Orden de combate [12.04]:**
  1. Primero las unidades con **Fights First** (todas las que han cargado lo tienen), alternando y empezando por el jugador activo.
  2. Después el resto, alternando y empezando por el jugador al que le toque.
  3. Si alguna unidad gana Fights First mientras tanto, se vuelve al punto 1.
  - **Pasar [12.04.01]:** si todas tus unidades elegibles están a más de 5" de cualquier enemigo, puedes pasar y esperar a que el pile-in rival te las acerque.
- **Overrun fight [12.06]:** una unidad que puede luchar pero ya no está trabada hace otro pile-in y luego lucha.
- **Consolidación [12.07], [12.08]:** hasta **3"**, una vez por unidad; empieza el jugador activo. El modo depende de la situación, en este orden:
  1. **Ongoing:** si sigue trabada, se queda con sus enemigos (los modelos en contacto no se mueven).
  2. **Engaging:** si tiene enemigos a 3" o menos, puede trabarse con ellos. Si esa unidad aún no ha luchado, luchará.
  3. **Objective:** si tiene un objetivo a 3" o menos, acaba **sin estar trabada** y dentro del rango del objetivo.
- **Salir del combate:** se retrocede en tu fase de Movimiento (sección 3). Después no se puede disparar, cargar ni empezar acciones.
- **Estratagemas de combate:**
  - **Epic Challenge (1 PM):** un CHARACTER que lucha da [PRECISION] a sus armas de combate durante esa fase.
  - **Counteroffensive (2 PM):** en la fase de Combate del rival, justo después de que ataque una de sus unidades, una unidad tuya gana Fights First y tiene que ser la siguiente en luchar.

## 8. Objetivos y acciones

Fuente: https://wahapedia.ru/wh40k11ed/the-rules/core-rules/ ([14], [16]) · https://www.warhammer-community.com/en-gb/articles/lxzwueun/new40k-terrain-objectives-make-the-battlefield-your-mission/

- **Objetivos de terreno [14.01]:** en 11ª, la mayoría de los objetivos son **áreas de terreno** que marca el mapa de despliegue. Un modelo está "en rango" si está **dentro de esa área**. Según WC, hay 5 o 6 objetivos por misión.
  - **Objetivo con marcador** (si la misión lo usa): rango de **3" en horizontal y 5" en vertical** [14.01.01].
  - Al ser terreno, muchos objetivos dan cobertura o Hidden a la infantería que se queda dentro sin disparar.
- **Control [14.02]:**
  - **Cuándo:** al final de cada fase y de cada turno, antes que cualquier otra regla de final de fase.
  - **Cómo:** se suma el OC de los modelos de cada ejército en rango; gana el que tenga más.
  - **Empate:** nadie controla el objetivo, salvo que esté asegurado.
  - **Battle-shock:** una unidad en battle-shock tiene OC "-" y no suma.
- **Objetivos asegurados ("sticky") [14.03]:** si una regla asegura un objetivo, lo sigues controlando aunque no tengas a nadie en rango. Dura hasta que, al final de una fase, el control del rival supere al tuyo.
- **Acciones [16.01]:**
  - **Para empezar una:** la unidad tiene que estar en el tablero, no ser AIRCRAFT ni FORTIFICATION, no estar en battle-shock, tener OC mayor que 0 y no estar trabada (salvo TITANIC). Además, no puede haber avanzado ni retrocedido este turno ni haber empezado otra acción.
  - **Qué impide:** hasta el final del turno, la unidad **no puede disparar** (salvo TITANIC) **ni declarar cargas**.
  - **Cuándo falla:** si la unidad hace cualquier movimiento (salvo pile-in o consolidación), sale del tablero o entra en battle-shock, la acción no se completa.

## 9. Moral (battle-shock)

Fuente: https://wahapedia.ru/wh40k11ed/the-rules/core-rules/ ([01.06], [01.07], [08.03])

- **Cuándo se tira:** en el Battle-shock step de **tu** fase de Mando, por cada unidad que esté **ya en battle-shock** o **a la mitad de su fuerza inicial o por debajo**. Ejemplos: 5 de 10 modelos ya obliga a tirar; con 2 de 5 está por debajo de la mitad.
  - Normalmente solo se tira una vez por unidad en ese paso.
- **Otros momentos:** tras una Desperate Escape sin estar en battle-shock; tras un desembarco de combate o de emergencia (quedas en battle-shock directamente); con un 1 en la tirada de Super-Heavy Walker.
- **Tirada:** 2D6; se pasa si sacas **igual o más** que el Ld de la unidad.
  - Si pasas y estabas en battle-shock, sales de él. Así que el estado **dura hasta que pases una tirada posterior**.
  - Una web secundaria lo presenta como un cambio respecto a 10ª.
- **Efectos:**
  - OC "-".
  - No se le pueden aplicar estratagemas (ni las tuyas).
  - No puede empezar acciones, y la que haya empezado no se completa.
  - Si retrocede, tiene que usar la Desperate Escape.
- **Insane Bravery (1 PM):** antes de una tirada de battle-shock en tu Mando, la pasas automáticamente. **Una vez por partida.**

## 10. Puntos de Mando y estratagemas básicas

Fuente: https://wahapedia.ru/wh40k11ed/the-rules/core-rules/ ([08.02.01], [15])

- **Ganancia:** en **cada** fase de Mando (la tuya y la del rival), los dos jugadores ganan 1 PM. Eso hace **2 PM por ronda** para cada uno.
- **PM extra por el señor de la guerra:** desde diciembre de 2026 todas las facciones tienen personajes que dan +1 PM por ronda si son el señor de la guerra y siguen vivos (Strategic Commander; en Marines, Estratega transhumano). Cuenta con que el rival tenga 3 PM por ronda. Fuente: https://www.tabletopbattles.com/40k-the-december-2026-balance-update-overview
- **Límite de PM extra por ronda:** en torneo, **1 PM extra por ronda** (Event Companion, ver `misiones/secundarias.md` §4). En el reglamento básico no lo encontré.
- **Reglas de uso [15.01]:**
  - Cada estratagema se puede usar **una sola vez por fase**, aunque varias veces en la partida.
  - Una unidad no puede recibir **más de una estratagema por fase**, salvo que se diga otra cosa.
  - El coste nunca baja de 0 PM.

| Estratagema | Coste | Cuándo | Qué hace |
|---|---|---|---|
| Command Re-roll | 1 | Cualquier fase | Repites una tirada de avance, carga (entera), daño, peligro, impactar, salvar, herir o número de ataques |
| Insane Bravery | 1 | Tu Battle-shock step | Pasas una tirada de battle-shock sin tirar. 1 vez por partida |
| Explosives | 1 | Tu fase de Disparo | Una unidad EXPLOSIVES/GRENADES que no esté trabada ni haya avanzado elige un enemigo no trabado y visible a 8" o menos. Tira 6D6: cada 4+ es 1 herida mortal |
| Fire Overwatch | 1 | Final del Movimiento rival | Snap shooting (solo impacta con 6, a 24" o menos) |
| Rapid Ingress | 1 | Final del Movimiento rival | Una unidad en reservas hace su ingress. No en la ronda 1 |
| Smokescreen | 1 | Inicio del Disparo rival | Una unidad SMOKE da cobertura a sí misma y a las que tapa |
| Crushing Impact | 1 | Tu Carga, tras cargar con MONSTER/VEHICLE | Tantos D6 como su R: con 5+, herida mortal al enemigo (máximo 6); con 1, herida mortal a ti |
| Heroic Intervention | 1 (+1 con Into the Fray) | Final de la Carga rival | Cargas con una unidad a 12" o menos de algún enemigo |
| Epic Challenge | 1 | Al elegir un CHARACTER para luchar | Sus armas de combate ganan [PRECISION] |
| Counteroffensive | 2 | Combate rival, tras atacar una unidad enemiga | Tu unidad gana Fights First y lucha la siguiente |

## 11. Personajes: Leader, Support y Lone Operative

Fuente: https://wahapedia.ru/wh40k11ed/the-rules/core-rules/ ([19], [24.22], [24.24], [24.28], [24.34])

- **Cuándo se unen:** antes de la batalla, en el paso Muster Armies. Cada unidad Leader o Support puede ir con **una** unidad guardaespaldas (bodyguard), y juntas forman una **unidad unida** que cuenta como una sola a todos los efectos.
  - Cada guardaespaldas admite **1 Leader + 1 Support**, salvo que se diga otra cosa.
- **Resistencia:** se usa la R **más alta de los guardaespaldas**, aunque el líder tenga otra. Si ya solo quedan líderes, la más alta de ellos.
- **¿Se puede apuntar al personaje?** No por separado. Los grupos CHARACTER se asignan **después** de los demás.
  - **Solo con [PRECISION]** (o con Epic Challenge en combate) puede el atacante mandar los impactos a un CHARACTER visible.
  - Las heridas mortales de un ataque con [PRECISION] y Devastating van primero al personaje elegido.
- **Si muere el guardaespaldas [19.01.01]:** cuando una regla lo indica, el líder vuelve a ser una unidad separada con su fuerza inicial. Si no, sigue siendo la misma unidad.
  - La unidad unida solo cuenta como "destruida" cuando muere el último modelo que empezó en ella.
  - El líder conserva sus habilidades "mientras lidera" si empezó la partida unido. Las habilidades que daban los guardaespaldas se pierden cuando muere el último de ellos.
- **Palabras clave [19.03]:** la unidad unida tiene las de todos sus modelos vivos. Si muere un PSYKER, por ejemplo, la unidad deja de tener esa palabra clave.
- **Lone Operative:** ver la sección 5. Si se queda sola tras perder a los guardaespaldas, vuelve a tenerla.

## 12. Vehículos y monstruos

Fuente: https://wahapedia.ru/wh40k11ed/the-rules/core-rules/ ([10.06], [17], [24.08], [24.39], [15.06])

- **Disparar estando trabados:** con el disparo a quemarropa (ver la sección 5). Pueden usar todas sus armas, con **-1 a impactar** salvo las [CLOSE-QUARTERS] contra la unidad con la que están trabados.
- **Dispararles cuando están trabados:** se puede desde unidades que no estén trabadas con ellos, con -1 a impactar y sin [BLAST] [17.03].
- **Damaged X [24.39]:** mientras le queden X heridas o menos, el modelo tiene **-1 a impactar**.
- **Deadly Demise X [24.08]:** al ser destruido, y después de los desembarcos de emergencia, se tira 1D6. Con un **6**, cada unidad a **6"** o menos sufre X heridas mortales.
- **Moverse a través [17.01]:** en movimiento normal o avance pueden atravesar modelos amigos y enemigos, pero no MONSTER/VEHICLE **enemigos**. Con el terreno denso, ver la sección 3.
- **Cobertura:** las reglas de terreno solo dan cobertura por estar dentro del área a INFANTRY, BEASTS y SWARM. Un vehículo o monstruo solo la tiene si **no es totalmente visible** por el terreno que hay en medio. Según WC, vehículos y monstruos no usan las áreas de terreno para tener cobertura, pero sí pueden ponerse detrás de ruinas o árboles.
- **Heroic Intervention:** un VEHICLE solo puede hacerla si además es CHARACTER o WALKER.
- **Crushing Impact:** ver la sección 10.

---

## Montar el ejército [25]

| Tamaño | Puntos | DP | Mejoras | Copias por ficha |
|---|---|---|---|---|
| Incursion | 1000 | 2 | 2 | 2 |
| Strike Force | 2000 | 3 | 4 | 3 |

- BATTLELINE y DEDICATED TRANSPORT: el doble de copias. EPIC HERO: 1 siempre.
- **Mejoras:** una por unidad (también en unidades unidas) y solo a CHARACTER. Los modelos EPIC HERO no pueden llevarlas. No se repiten.
- **Upgrade:** es una mejora que también puede ir en unidades que no son CHARACTER. Hasta 3 iguales, que cuentan como una para el límite y se pagan todas.
- Un EPIC HERO puede unirse a una unidad que tenga una mejora (FAQ).
- El señor de la guerra es un CHARACTER con la palabra clave de tu facción. Cada unidad Support tiene que ir unida a una guardaespaldas.
- Un DEDICATED TRANSPORT que empiece sin nadie dentro se destruye [18.01].

## Cambios importantes respecto a 10ª (solo los que una fuente de 11ª menciona explícitamente)

1. **Zona de amenaza de 1" a 2"** (en vertical sigue en 5"). Ahora se puede atravesar la zona de amenaza enemiga al mover, pero no acabar dentro sin cargar. Fuente: WC, artículo de combate.
2. **Los objetivos de carga se eligen después de tirar** y la carga es más permisiva: basta con quedar a 1" si se puede y, si no, trabado. Fuente: WC, combate.
3. **Los ingress (Deep Strike y reservas) pasan de más de 9" a más de 8"** de los enemigos. Se sigue necesitando un 9 para cargar. Fuente: WC, combate.
4. **Todos los pile-in se hacen antes de luchar**, y todas las consolidaciones al final, alternando. Nace el **overrun fight**. La consolidación puede ir hacia combate o hacia un objetivo. Fuente: WC, combate.
5. **Nuevo orden de combate:** se alterna empezando por el jugador activo, incluso cuando los dos tienen Fights First. Fuente: WC, combate.
6. **La cobertura pasa a ser -1 a la BS del atacante**, en vez de +1 a la salvación. Fuentes: WC, terreno y top 5.
7. **Nuevas reglas de Hidden** (detección a 15") y de **Plunging Fire** (+1 a la BS desde 3" de altura o con TOWERING a 12"). Según WC, Obscuring funciona casi igual que antes. Fuente: WC, terreno.
8. **La mayoría de los objetivos son áreas de terreno**, no marcadores. Fuente: WC, objetivos.
9. **[PISTOL] pasa a ser [CLOSE-QUARTERS]**, y Tank Shock pasa a llamarse Crushing Impact. Fuente: Wahapedia 11ª [24.27] y su fe de erratas.
10. Fuentes secundarias de 11ª (warhammerguild, Frontline Gaming, BoLS) además dicen que:
    - Fire Overwatch solo se usa al final del Movimiento rival.
    - El battle-shock dura hasta que pasas una tirada.
    - [HAZARDOUS] falla con 1-2.
    - Hay un máximo de 15 puntos de secundarias por turno.

## Huecos SIN VERIFICAR

Revisado el 2026-12-29 con el reglamento completo de Wahapedia. Quedan:
- **[TORRENT] en Fire Overwatch:** [24.37] dice que impacta automáticamente y [15.09] que en snap shooting solo se impacta con un 6. No hay FAQ que diga cuál gana. Háblalo con el rival antes de empezar.
- **Mejoras en unidades con algún modelo EPIC HERO** (p. ej. un Upgrade en las Victrix): [25.04] prohíbe darlas a modelos EPIC HERO y no aclara qué pasa con la unidad.
