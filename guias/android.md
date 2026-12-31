# Android

La prueba: ¿alguien que usa Android todos los días la siente de Android, o un iPhone o una web disfrazados? Material 3 pone la estructura; la marca entra por colores, letra, formas e íconos.

## Estructura

- Barra de abajo con 3 a 5 destinos, siempre con texto. En tableta o plegable abierto, pasa a una barra lateral y el contenido se reparte en dos columnas en vez de estirarse.
- El gesto y el botón Atrás del sistema funcionan en toda pantalla: cierran primero la ventana o el teclado, después vuelven. Usa la API de Atrás predictivo, no interceptes la tecla.
- Dibuja de borde a borde y respeta los márgenes del sistema: barra de estado, barra de gestos, cámara y teclado. Ningún botón debajo de la barra de gestos ni tapado por el teclado.
- Como mucho un botón flotante, para la acción principal de la pantalla.
- Aviso breve abajo para lo que ya pasó, con «Deshacer» si se puede. Ventana solo para decidir algo que no puede esperar.

## Medidas

- Todo lo que se toca mide 48 × 48 dp como mínimo, aunque el dibujo sea menor, con 8 dp entre vecinos.
- Texto en sp, con los estilos de la app, para que siga el tamaño que eligió la persona. Se prueba al 130, al 150 y al 200 %: lo primero que falla es la barra de abajo, con los nombres pisados o fuera de la pantalla.
- Colores por función (superficie, principal, error y su color de encima), no el código del color suelto: así el oscuro sale solo. El oscuro se diseña y se mira, no se invierte. Colores del fondo de pantalla solo si la marca lo permite, con los propios de reserva.

## Permisos, avisos y arranque

- Pide el permiso en el momento en que se usa y di para qué. Si lo niegan, la app sigue con lo que pueda.
- Un canal por tipo de aviso, y tocarlo abre justo eso.
- La pantalla de carga, el ícono (también el de un solo color) y la primera pantalla son la misma marca. Es donde suele quedar el logo viejo.

## Widgets

- Funciona apenas se pone, sin configurar. La configuración es opcional y se puede volver a abrir.
- Cada tamaño tiene su diseño: el chico responde una sola pregunta; el mediano suma una acción; el grande, una lista o un gráfico. No es el mismo achicado.
- Llena su lugar en la grilla y usa el redondeo del sistema, no uno propio.
- Vista previa real en el selector, y claro y oscuro.
- Dice cuándo se actualizó si el dato puede estar viejo. Sin datos, explica qué tocar para empezar.
- Ofrece ocultar montos y datos privados: la pantalla de inicio la ve cualquiera.

## Si es una web dentro de una app

Un APK con una web adentro delata su origen en cosas chicas:

- Sin destello gris al tocar, y con un estado apretado propio en cada control.
- El efecto de «encima» solo donde hay ratón; si no, queda pegado después de tocar.
- Alto de pantalla con la unidad que descuenta las barras (dvh), no con vh.
- Letra de 16 px o más en los campos, y el teclado correcto para números, montos o correo.
- El texto de los botones no se selecciona al mantener apretado; el del contenido, sí.
- Atrás cierra lo que está abierto antes de salir de la app.
- Exportar, compartir y elegir archivos usan las pantallas del sistema.

## Terminado

- [ ] Vista en un teléfono chico (360 dp de ancho) y en uno grande; en tableta, si se ofrece.
- [ ] Letra al 200 %, tema oscuro, gestos y tres botones, teclado abierto, pantalla girada.
- [ ] TalkBack nombra cada control y sigue un orden lógico.
- [ ] Di qué viste en un teléfono, qué en un emulador y qué solo en un navegador: los gestos y la fluidez no se comprueban en el navegador.

Capturas: `adb exec-out screencap -p > foto.png`. Tema oscuro: `adb shell cmd uimode night yes`. Letra: `adb shell settings put system font_scale 2.0`. Lee los valores antes y déjalos como estaban.
