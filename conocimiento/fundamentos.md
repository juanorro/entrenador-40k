# Fundamentos tácticos (temario)

Principios que valen en cualquier edición. Las **reglas concretas** de 11ª (alcances, costes, cómo puntúa cada misión) se consultan siempre en Furriel o en el libro; esto es *cómo pensar*.

Orden recomendado para un novato: 1 → 2 → 3 → 4, el resto según lo que salga en las partidas.

---

## 1. Se gana por puntos de victoria, no por muertes
- La partida la decide quién puntúa más primaria y secundarias. Matar solo importa si te da puntos o te quita puntos al rival.
- Antes de cada fase pregúntate: **"¿qué me da puntos este turno y qué se los da a él?"**
- Mira la carta de tu Force Disposition y la del rival (`/preparar-partida` usa `mission_matchup`): lo que pedís los dos es donde va a estar la pelea.
- Fíjate en **cuándo** puntúa cada cosa: «al final de tu fase de Mando» = lo que aguantaste durante el turno rival; «al final de tu turno» = adonde llegaste. Detalle de las 25 primarias en `misiones/primarias.md`.
- Las secundarias pesan tanto como la primaria (hasta 45 PV cada una): elige Fijas o Tácticas con un plan, no por costumbre (`misiones/secundarias.md`).
- Error típico de novato: perseguir una unidad rival por la mesa mientras el rival puntúa tranquilo en el centro.

## 2. Cada unidad tiene un trabajo
Antes de desplegar, asigna un rol a cada unidad:
- **Ancla:** se queda en un objetivo y aguanta (tropas de línea, unidades duras con mucho Control de Objetivo).
- **Martillo:** mata lo que amenaza tus puntos (vehículos, unidades de élite, personajes con escolta).
- **Pantalla:** ocupa espacio para que el rival no llegue/aterrice donde no quieres.
- **Mensajero:** unidades baratas y rápidas que hacen acciones y roban objetivos lejanos.
- Una unidad que acaba la partida sin haber hecho su trabajo son puntos tirados. En el análisis, revisa: ¿qué hizo cada unidad?

## 3. Despliegue: sobrevivir al primer turno rival
- Asume que el rival dispara primero. ¿Qué ve su ejército desde su zona de despliegue tras moverse?
- Usa escenografía que bloquee la visión; esconde lo valioso, deja visible lo que no te importa perder.
- No despliegues todo en primera línea "para llegar antes". Lo que muere en ronda 1 no llega nunca.
- Despliega con un plan para ronda 1 y 2: qué objetivos tomas, qué unidades se mueven y cuáles esperan.
- Piensa en las reservas (las tuyas y las del rival): deja huecos que puedas negar con pantallas.

## 4. Selección de objetivos
Orden de preguntas antes de disparar o cargar:
1. ¿Qué unidad rival me está quitando puntos o me los va a quitar el próximo turno? → esa primero.
2. ¿Qué unidad rival puede matar a la mía más valiosa? → reducir su daño.
3. ¿Puedo **acabar** una unidad? Una unidad al 50 % sigue puntuando y pegando casi igual; destruirla no.
4. ¿Estoy usando el arma correcta contra el objetivo correcto? (antitanque a vehículos, mucho volumen de ataques a infantería).
- Declara todos los disparos de una unidad antes de tirar y empieza por las armas que pueden cambiar a qué dispara el resto.

## 5. Intercambios (*trading*)
- Toda unidad acabará muriendo; la pregunta es **qué te llevas a cambio**.
- Un buen intercambio: tu unidad de 80 pts muere pero quita del objetivo a una de 200, o te deja puntuar.
- Mantén una unidad de reserva cerca para **contraatacar** a lo que mate a tu unidad adelantada.
- No regales unidades gratis: si avanzas solo, sin apoyo, el rival mata sin pagar nada.

## 6. Movimiento, escenografía y línea de visión
- Mide siempre antes de decidir, no después. Usa los alcances de amenaza del rival (movimiento + carga/alcance de armas).
- Termina los movimientos fuera de la visión de lo que más daño hace al rival, si puedes.
- Ocupar un objetivo con el mínimo necesario de Control de Objetivo y dejar el resto a cubierto.
- Consulta las reglas de escenografía de 11ª en el libro/Furriel: cambian entre ediciones y son de las que más partidas deciden.

## 7. Puntos de Mando y estratagemas
- Elige 3-4 estratagemas clave de tu destacamento y apréndetelas (`get_detachment`). No intentes usar todas.
- Guarda PM para momentos que salvan o ganan puntos (defensivas en el turno rival, reacción a una carga), no para "un poco más de daño" en ronda 1.
- Antes de la partida, apunta en la chuleta: estratagema, coste, fase, cuándo usarla.

## 8. Conocer al rival
- Antes de la partida pide ver la lista del rival y pregúntale qué hacen sus unidades clave. Es normal y en torneo es obligatorio que la lista sea pública.
- Identifica las **2-3 amenazas** de su lista: qué mata a tus unidades caras y qué puntúa por él.
- `/estudiar-rival` prepara una ficha por facción.

## 9. Tiempo y hábitos de mesa (torneo)
- Las partidas de torneo tienen tiempo: una partida sin terminar suele perder puntos de las últimas rondas.
- Rutina por fase: decide → mide → tira. No muevas modelos "a ver qué pasa".
- Lleva una chuleta de una página (`/preparar-partida` la genera).
- Comunica: di al rival lo que vas a hacer antes de hacerlo; evita discusiones y fallos de reglas.

## 10. Construcción de listas (más adelante)
- Primero aprende una lista y juégala varias veces; cambiar la lista cada partida impide saber si fallas tú o la lista.
- Comprueba con `/revisar-lista` que tienes: unidades para aguantar objetivos, para matar blindados, para matar infantería, y unidades baratas para acciones.
- Pocas unidades de cada tipo pero redundancia en lo esencial: si tu único antitanque muere en ronda 1, te quedas sin respuesta.

---

## Errores típicos de novato (checklist para el análisis)
- [ ] No sabía qué pedía su misión primaria o la del rival.
- [ ] Unidades desplegadas a la vista y muertas en ronda 1 sin hacer nada.
- [ ] Disparos repartidos entre muchos objetivos sin matar ninguno.
- [ ] Unidades que no hicieron nada en toda la partida.
- [ ] PM gastados pronto en algo poco importante, sin PM cuando hacía falta.
- [ ] Sorpresa por una regla rival que se podía haber preguntado antes.
- [ ] Persecución de muertes en vez de puntuar.
- [ ] Partida sin terminar por tiempo.
