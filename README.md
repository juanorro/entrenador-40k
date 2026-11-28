# Entrenador de Warhammer 40.000 (11ª edición) para Claude Code

Un entrenador personal de Warhammer 40k que vive en una carpeta y funciona con [Claude Code](https://claude.com/claude-code). No juega por ti ni te da listas «de red»: te ayuda a **entender por qué ganas o pierdes** y a mejorar partida a partida.

- Prepara cada partida: qué Force Disposition elegir, qué primaria te toca, secundarias, mesa, amenazas del rival y una chuleta para la mesa.
- Analiza tus partidas con una entrevista ronda a ronda y te deja **como mucho 3 lecciones**, no 15.
- Revisa tus listas con datos reales (puntos y fichas del Munitorum Field Manual a través de [Furriel](https://thefurriel.com)) y escribe un **plan de batalla** para cada una: qué va a cada objetivo, lado fuerte y débil, cuándo girar, reservas.
- Resuelve dudas de reglas **sin inventar**: lo que no puede comprobar, te lo dice.
- Lleva tu progreso: diario de partidas, nivel por habilidad y errores que se repiten.

Está en español y pensado para jugadores que empiezan (10-20 partidas) y quieren ir a torneos, pero se adapta a cualquier nivel y a cualquier facción.

## Qué necesitas

1. **Claude Code** con una suscripción de pago a Claude (Pro o Max). Sirve la app de escritorio de Claude (pestaña **Code**) o la terminal (`claude`).
2. **El conector de Furriel** (gratuito y no oficial), para que el entrenador consulte puntos, fichas, destacamentos y misiones en vez de tirar de memoria. Instrucciones oficiales: <https://thefurriel.com/es/mcp>.
   - **En la app de Claude** (web o escritorio): Ajustes → Conectores → *Añadir conector personalizado* → pega `https://thefurriel.com/mcp` y conecta. Te pedirá iniciar sesión en Furriel; así el entrenador también ve tus listas y tu colección guardadas allí.
   - **En la terminal:**
     ```bash
     claude mcp add --transport http furriel https://thefurriel.com/mcp
     ```
   - **Sin cuenta de Furriel:** usa `https://thefurriel.com/mcp/public`, que permite consultar fichas y puntos y validar listas, pero no guarda nada tuyo.
3. Recomendado: la **app oficial de Warhammer 40.000**, que es la que manda en puntos, y de la que puedes pasarle listas exportadas y capturas de la hoja de resultados.

## Cómo empezar

1. Crea tu copia. Pulsa **Use this template → Create a new repository** arriba en GitHub y elige **Private**: tu perfil, tu diario y tus listas (con nombres de tus amigos) acabarán en ese repositorio. Si no usas GitHub, descárgalo como zip (**Code → Download ZIP**) o clónalo:
   ```bash
   git clone https://github.com/juanorro/entrenador-40k.git
   cd entrenador-40k
   git remote rename origin upstream
   ```
   (El último comando evita que intentes subir tus datos a este repositorio y deja `upstream` listo para las actualizaciones.)
2. Abre la carpeta en Claude Code: en la app, elige la carpeta al crear la sesión; en la terminal, `cd entrenador-40k` y `claude`.
3. Escribe algo como: **«Hola, soy nuevo, ayúdame a rellenar mi perfil»**. El entrenador te preguntará qué ejército juegas, cuánta experiencia tienes, con quién juegas y qué miniaturas tienes.
4. Pégale tu lista (exportada desde la app oficial) y escribe `/revisar-lista`.

## Comandos

| Comando | Cuándo |
|---|---|
| `/preparar-partida` | Antes de jugar: disposición, primaria, secundarias, mesa, amenazas, plan y chuleta. |
| `/analizar-partida` | Después de jugar: entrevista, 1 acierto, 1-3 lecciones, diario y progreso. Si tienes la hoja de resultados de la app oficial, pásale una captura. |
| `/revisar-lista` | Valida tu lista, la explica y escribe su plan de batalla. |
| `/duda-reglas` | Una duda de reglas, resuelta sin inventar. |
| `/estudiar-rival` | Ficha de una facción rival: cómo gana, qué la para, qué no hacer. |
| `/entrenar` | 10-20 minutos de práctica sobre tus puntos débiles. |

## Qué hay en la carpeta

| Ruta | Qué es |
|---|---|
| `CLAUDE.md` | Las instrucciones del entrenador: cómo entrena y la regla de oro (nada de reglas ni puntos de memoria). |
| `perfil.md`, `progreso.md` | **Tuyos.** Quién eres y cómo vas. Los rellena el entrenador. |
| `diario/partidas/` | **Tuyo.** Una entrada por partida. |
| `listas/` | **Tuyo.** Tus listas con su análisis y plan. En `listas/ejemplos/` hay una de Ultramarines completa como modelo. |
| `conocimiento/macro.md`, `macro-fuentes.md` | Cómo se gana una partida de 11ª (expansión y giro, lado fuerte y débil, interceptar, reservas…), con las fuentes de cada idea. |
| `conocimiento/micro.md`, `fundamentos.md` | Técnica de mesa y temario de principios. |
| `conocimiento/reglas-basicas-11ed.md` | Reglamento básico de 11ª resumido, con cifras. |
| `conocimiento/misiones/` | Las 25 primarias, las 18 secundarias, los giros, despliegues y mesas por colores (Chapter Approved 2026-27). |
| `conocimiento/unidades-<faccion>.md`, `reglas-11ed-<faccion>.md` | Reglas de tu facción. Vienen las de Ultramarines como ejemplo; el entrenador crea las de la tuya la primera vez que las necesite. |
| `conocimiento/rivales/` | Fichas de las facciones contra las que juegas. |
| `.claude/skills/` | Los comandos. |

## Actualizaciones

Este repositorio se va mejorando con lo que se aprende entrenando. Para traerte las mejoras, pídeselo al entrenador: **«actualízate»**. Sabe qué ficheros son suyos (guías, comandos) y cuáles son tuyos (`perfil.md`, `progreso.md`, `diario/`, `listas/`, reglas aprendidas, fichas de rivales), y solo actualiza los suyos.

Las reglas cambian con cada dataslate y FAQ. Los ficheros de `conocimiento/` tienen fecha y marcan lo que está **SIN VERIFICAR**: si encuentras un error, abre un *issue* o un *pull request*.

## Aviso

Proyecto de aficionados, **no oficial**, sin relación con Games Workshop. Warhammer 40.000 y todos los nombres asociados son marcas de Games Workshop Ltd. Los ficheros de `conocimiento/` resumen las reglas con palabras propias y enlazan a las fuentes (Wahapedia, Warhammer Community, Munitorum Field Manual); para el texto exacto de una regla, consulta tus libros, la app oficial o Wahapedia. Furriel es también un proyecto de aficionados independiente.

Licencia: [MIT](LICENSE).
