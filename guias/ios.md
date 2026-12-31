# iPhone y iPad

La prueba: ¿quien usa iPhone confía en ella, o nota una web o un Android portado? La estructura la pone el sistema; la marca, el color de acento, la letra de los momentos grandes y el contenido.

## Estructura

- Barra de abajo con 2 a 5 secciones (lugares, no acciones). Adentro, pantallas que se apilan; lo que se hace y se termina, en una hoja que sube.
- El gesto de volver desde el borde izquierdo funciona siempre. La hoja se cierra bajándola, salvo que se pierda algo: entonces pregunta.
- Todo dentro de la zona segura: ni bajo la cámara ni bajo la raya de abajo.
- Título grande en las pantallas principales, que se achica al bajar.
- Listas agrupadas para ajustes, no tarjetas inventadas.

## Medidas

- 44 × 44 pt como mínimo en todo lo que se toca.
- Estilos de texto del sistema, para que sigan el tamaño que eligió la persona: el cuerpo es 17 pt y nada baja de 11.
- Colores del sistema por función; el oscuro y el contraste alto salen de ahí. Un solo color de acento, para lo que se toca.
- Controles e íconos del sistema: interruptor, selector de fecha, menú, hoja de compartir. Rehacerlos es lo que más delata.

## Terminado

- [ ] Vista en el iPhone más chico y en el más grande que soporta; en iPad, si se ofrece, con el espacio aprovechado y no estirada.
- [ ] Letra de accesibilidad grande, modo oscuro, reducir movimiento, teclado abierto.
- [ ] VoiceOver nombra cada control y sigue un orden lógico.
- [ ] Di qué viste en un iPhone, qué en el simulador y qué en ninguno. Sin una Mac no hay simulador: dilo antes de prometer.

Capturas: `xcrun simctl io booted screenshot foto.png`. Oscuro: `xcrun simctl ui booted appearance dark`.
