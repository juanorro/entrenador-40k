---
name: revisar-lista
description: Revisa una lista de ejército de Warhammer 40k con Furriel (legalidad, puntos, qué puede dañar y aguantar) y la explica en lenguaje de novato con mejoras concretas. Úsalo cuando el jugador pegue una lista, pregunte si su lista es buena o quiera montar una.
---

# Revisar lista

## 1. Obtener la lista
Texto pegado, fichero de `listas/` o lista de Furriel (`my_lists` → `get_my_list`). Si quiere montar una desde cero, pregunta qué miniaturas tiene (`my_collection` o `perfil.md`) y el tamaño de partida; **solo propón unidades que tenga o diga que va a comprar**. Excepción: en Tabletop Simulator puede usar cualquier miniatura, así que no limites la lista a su colección.

Antes de proponer nada, lee en `perfil.md` su competición, tamaño y disposición. Si cuestiona una unidad, contesta con el motivo (misión, habilidad, número); no lo conviertas en un veto.

## 1b. Formato para Furriel
La app de GW en español exporta nombres que Furriel **no reconoce** (p. ej. "Dreadnought Redentor"). Antes de validar:
- Traduce cada unidad a su nombre inglés (`search_units` con el nombre español la encuentra: "Guardianes de Ultramar" → Wardens of Ultramar; "Precursores" no existe en Furriel, en la app son Inceptor Squad).
- Cabecera: solo la facción más concreta (p. ej. `Ultramarines`, no `Space Marines` + `Ultramarines`: si van las dos, Furriel toma la general y no reconoce a los personajes de la subfacción), **un destacamento por línea** y `Strike Force (2000 Points)`. Pasa también `faction: "<facción>"`.
- Mejoras con `• Enhancements: <nombre inglés>`.
- **Incluye las armas que cuestan puntos** (p. ej. en Marines: Banner of Macragge +15 en la Victrix, Macro Plasma Incinerator en el Redentor). Si las quitas, el total sale más bajo.
- **Traduce por la ficha, no por el parecido del nombre.** Comprueba con `get_unit` que el armamento y el número de miniaturas encajan (tamaños de escuadra válidos) antes de dar la traducción por buena.
- **Los puntos son los de Furriel.** Si no cuadran con tu suma o con la lista exportada, revisa la traducción y las armas que faltan, y compáralo con el MFM (https://mfm.warhammer-community.com/en).

Las traducciones que compruebes de la facción del jugador apúntalas en **su** fichero `conocimiento/unidades-<faccion>.md` (sección «Nombres app GW → Furriel»), no aquí: este fichero se actualiza desde la plantilla. Ejemplos ya verificados de Marines Espaciales:

| App GW (es) | Furriel (en) |
|---|---|
| Escuadra de Veteranos de Ferreaguardia | Bladeguard Veteran Squad (no Sternguard) |
| Escuadra de Precursores | Inceptor Squad |
| Guardianes de Ultramar | Wardens of Ultramar |
| Dreadnought Redentor | Redemptor Dreadnought |
| Escuadra de Exploradores | Scout Squad |
| Intercesores de Asalto con propulsores de salto | Assault Intercessors with Jump Packs |
| Estandarte de Macragge | Banner of Macragge |
| Asalto furioso | Furious Assault |
- **Exterminadores de la Deathwatch como aliados** (2026-12-29): Furriel cambia los cañones de plasma por cañones de asalto y cuenta 1 miniatura, así que faltan 10 puntos por cañón y el puño sierra (5), y el análisis sale bajo. Súmalos a mano y dilo.
- Furriel no lee la Force Disposition del texto y da el error MISSING_FORCE_DISPOSITION aunque la lista esté bien: ignóralo.
- Si ya existe en `listas/` una versión en inglés, úsala.
- **Que Furriel lea bien la lista no se da por hecho:** compara miniaturas, armas y puntos de cada unidad de su respuesta con los tuyos antes de fiarte del total o de los percentiles.

## 2. Comprobaciones con Furriel
**Sin Furriel:** dilo al principio. Los puntos, del MFM oficial; las fichas, de Wahapedia 11ª con enlace (si no puedes leer la web, pide una captura de la ficha en la app). **No des percentiles, daño esperado ni CO total que no hayas calculado**: si hace falta, calcula a mano con los perfiles (impactar → herir → salvar → daño) y enseña la cuenta. Salta los pasos que solo existen en Furriel.

1. `validate_list`: puntos, Detachment Points, mejoras, señor de la guerra, líderes, transportes, máximos. Explica cada problema en palabras sencillas.
2. `analyse_list`: daño esperado por tipo de objetivo, heridas totales, Control de Objetivo y percentiles frente a listas de torneo. Traduce: "matas infantería ligera mejor que el 70 % de listas de torneo, pero contra tanques estás en el 15 %: te falta antitanque".
3. Si tiene colección registrada, `collection_gaps` para ver qué le falta.
4. Para comparar dos versiones, `compare_lists`.
Cita las fuentes (Munitorum Field Manual, BSData).

## 2b. Puerta de misión y combos (obligatoria antes de enseñar una lista o un cambio)
No enseñes una lista, ni un cambio de una sola unidad, sin pasar estos ocho puntos. Si un punto no se ha podido comprobar, dilo.
1. **Misión primero.** Lee `conocimiento/misiones/primarias.md` y mira las **cinco** primarias de su disposición. Para cada una: qué paga, **cuándo** se cobra y qué unidad lo consigue. Si se cobra al final de tu fase de Mando, cuenta lo que **aguanta** el turno rival, no lo que llega.
2. **Lee la habilidad real de cada unidad** (perfil y armas con `get_unit`; el texto de la habilidad, en `conocimiento/` o Wahapedia 11ª), y las reglas, mejoras y estratagemas de sus destacamentos. No valores una unidad solo por puntos, heridas o CO.
3. **Tabla de combos:** combo · piezas · fase y orden · qué se gana (con número) · verificado o ⚠️. Mira siempre: personaje + escuadra, doctrina o regla de ejército + estratagema, transporte + carga, mejora + unidad, y quién marca objetivos para otros.
4. **Lo que se pisa:** reglas repetidas en la misma unidad, repeticiones que no suman, bonos que excluyen a su objetivo habitual y estratagemas que compiten por los mismos PM.
5. **Que se pueda hacer:** quién puede unirse a quién (Leader y Support), plazas del transporte, límite de copias (3; 6 en línea de batalla y transporte asignado), mejoras permitidas y exclusiones por palabra clave.
6. **Compara lo que entra con lo que sale** en las cinco primarias, en combos, aguante, antitanque y velocidad. Di también qué se pierde.
7. **Cada unidad se gana su sitio.** Tabla unidad · puntos · qué pierdes si la quitas, con número. Si un combo aporta menos de lo que cuesta, fuera: que funcione no basta. Si una unidad se repite 3 veces, justifica la tercera frente a otra cosa del mismo precio.
8. **Una sola lista.** Entrega una recomendación cerrada, no dos opciones para que elija el jugador.

**Si copias una lista de torneo**, di de quién es, en qué evento y qué has cambiado y por qué. Lo que has cambiado no está probado: dilo.

Cuentas cortas con los perfiles. Nada de simulaciones largas salvo que el jugador las pida. Los combos comprobados se guardan en `conocimiento/combos-<faccion>.md`: léelo antes y amplíalo después.

## 3. Explicación
- Rol de cada unidad (ancla / martillo / pantalla / mensajero, `conocimiento/fundamentos.md` §2) y huecos: ¿quién aguanta objetivos? ¿quién mata blindados? ¿quién hace acciones baratas?
- Encaje con el destacamento (`get_detachment`) y su Force Disposition: qué misión primaria le va a tocar y si la lista sabe jugarla.
- **Máx. 3 cambios** propuestos, por prioridad, con puntos exactos de Furriel. Para un novato, prefiere listas **sencillas y redundantes** a combos frágiles.
- Recuérdale: mejor jugar la misma lista varias partidas que cambiarla cada vez (fundamentos §10).

## 3b. Plan de batalla (obligatorio)
Toda revisión de lista termina con su **plan de batalla** dentro de la ficha de `listas/`. **Ajusta el tamaño al nivel** (`perfil.md`): con menos de ~10 partidas, escribe solo las secciones 1, 2, 4, 5, 6 y 11 en una página y deja el resto para cuando las domine; con más experiencia, las 11. El de `listas/ejemplos/ultramarines-gravis-asalto-ironstorm-2000.md` sirve de modelo. Usa `conocimiento/macro.md`, `micro.md`, `unidades-<faccion>.md` (habilidades reales, no de memoria), `reglas-basicas-11ed.md` y `misiones/`. Secciones:
1. La idea en una frase (cómo gana esta lista).
2. Papel de cada unidad y su micro (habilidades que cambian cómo se juega).
3. Recursos: PM por ronda y presupuesto, 4 estratagemas de destacamento + las de reglamento útiles (Rapid Ingress, Heroic Intervention, Overwatch, Smokescreen, Explosives), reglas de ejército que se eligen cada ronda si las hay (p. ej. doctrinas de los Marines), checklist antes de desplegar.
4. El mapa y la cuenta de PV: qué unidad va a casa, a tu expansión, al centro, a su expansión y a su casa, y cuántos PV por ronda salen.
5. Lado fuerte y lado débil: cómo se elige con esta lista y qué va en cada uno.
6. Expansión y giro, ronda a ronda (tabla por lado fuerte / centro / lado débil y reservas / qué tiene que estar vivo).
7. Interceptar su giro.
8. Reservas y Rapid Ingress: qué va en reserva, cuándo entra, cuándo sí y cuándo no Rapid Ingress.
9. Primero o segundo.
10. Ajustes por primaria y por despliegue (lado fuerte en cada mapa).
11. Errores a evitar con esta lista.
Todo el macro sale de `conocimiento/macro.md` (fuentes en `macro-fuentes.md`): nada de principios genéricos inventados.
Marca ⚠️ lo que dependa de una regla sin verificar. Si la ficha de una unidad no está en `conocimiento/unidades-<faccion>.md` (créalo si no existe), búscala en Wahapedia 11ª y añádela allí antes de escribir el plan.

## 4. Guardar
Si la acepta, guárdala en `listas/<nombre>-<puntos>.md` según `listas/README.md`. **Una sola lista vigente:** márcala en la tabla de `listas/README.md` y pon las demás como antiguas o descartadas. Si cambia la lista, revisa también la chuleta y los consejos de `misiones/secundarias.md` §4.

Antes de enseñarla, ejecuta `python3 .claude/skills/revisar-lista/comprobar.py listas/<fichero>.md`: suma los puntos de la tabla y del bloque para copiar y mira que coincidan y no pasen del límite. Ofrece guardarla también en Furriel con `create_list` (**enséñale el texto antes de guardar**).

## 5. Chuleta por fases
Ofrece una **chuleta por fases** de la lista en `listas/chuleta-fases-<faccion>.md` (modelo: `listas/ejemplos/chuleta-fases-ultramarines.md`): antes de la partida, inicio de ronda, pasivas por unidad, y cada fase de su turno y del rival con las habilidades y estratagemas (nombre, PM, cuándo, qué hace en una línea), prioridad de PM y tabla de armas. Solo con datos de Furriel y de `conocimiento/`; lo que falte, con «?» o ⚠️, nunca de memoria.
