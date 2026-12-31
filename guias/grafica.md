# Afiches, volantes, publicaciones, banners e íconos

La prueba: alguien la ve dos segundos, en chico o de lejos, y sabe qué es y qué hacer.

## Antes de dibujar

- Dónde se va a ver, desde qué distancia y en qué tamaño exacto. De ahí sale todo lo demás.
- **Un** mensaje. Escríbelo en una frase antes de elegir colores.
- Junta lo real: logo original, captura o foto verdadera, y datos confirmados. Una persona, un auto o una comida piden una foto con permiso, no un dibujo hecho con figuras simples. Anota de dónde salió cada imagen y con qué licencia.
- De una referencia se toma la idea: el orden, el ritmo, el contraste. La obra, el logo y el personaje son de su dueño.

## Orden

- Algo domina con claridad: una foto, una cifra o una frase. Tres niveles alcanzan: lo que frena, lo que explica y lo que hay que hacer.
- Márgenes iguales, y todo apoyado en dos o tres líneas que no se ven.
- Lo que tapa a otra cosa o se sale del borde lo hace de forma evidente. Por poco, parece un error.

## Publicaciones y banners

- Se lee en 400 px de ancho, con 25 palabras como máximo.
- Las redes recortan: nada importante cerca del borde.
- Tamaños usuales: 1080 × 1350 para una publicación, 1080 × 1920 para una historia, 1200 × 630 para la vista previa de un enlace. Confírmalos: cambian.

## Para imprimir

- Tamaño real en milímetros, 3 mm de más en cada lado que se corta, y lo importante a 5 mm o más hacia adentro.
- 300 puntos por pulgada al tamaño final; con 150 alcanza en un afiche que se ve de lejos.
- El título de un afiche mide el 8 % del alto o más.
- Los colores muy vivos salen apagados en papel: pide una prueba antes de la tirada.
- Un código QR se prueba impreso, a su tamaño y con un teléfono.

## Íconos y logos

- Se diseñan mirándolos a 16 y 24 px. Por debajo de 32, sin letras.
- Se reconocen en un solo color, sobre claro y sobre oscuro.
- En Android el sistema recorta la forma: lo importante va en los 66 dp del centro, de 108.

## Si tienes Bleed

[Bleed](https://bleed.build) es un editor de diseño gratis que un agente puede manejar, con el conector `bleed` o con el comando `bleed`. Sirve para entregar algo que la persona después edita sola.

1. Crea el archivo con `project_create` o `bleed new afiche.bleed`. El marco lleva su tipo en el nombre (Poster, Social, Landing, Dashboard, Mobile, Icon): de ahí elige sus reglas.
2. Arma con textos y figuras editables (`node.create_tree`), no con una sola imagen pegada, y pon la descripción de cada imagen con `node.set_alt_text`.
3. Repite: dibujar (`bleed render` o `render.png`), mirar, `rules.check`, arreglar.
4. Mira siempre la letra. Con letra de píxeles o cuadrados en lugar de tildes, la fuente no cargó: `fonts.missing` la nombra en `unloaded`. El comando necesita Chrome para dibujar con la letra real, y su puntaje no avisa de esto.
5. Entrega el `.bleed` y un PNG. Es un programa muy nuevo: guarda copia, y abre lo que exporte antes de mandarlo.

El código que empieza con `bdp_` abre ese archivo a quien lo tenga: no lo repitas ni lo guardes.

## Terminado

- [ ] Vista en chico, al ancho de un teléfono, y a tamaño real.
- [ ] En dos segundos se entiende qué es y qué hacer.
- [ ] Fecha, lugar, precio, teléfono y dirección web revisados letra por letra.
- [ ] Tildes, ñ y signos dibujados con la letra elegida.
- [ ] Cada imagen tiene origen y permiso.
- [ ] Tamaño, formato y peso son los pedidos.
- [ ] Cumple también `medidas.md`.
