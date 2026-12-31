# Webs y apps web

La prueba: ¿anda con el teclado, en un teléfono barato con mala señal y con la letra al doble?

## Estructura

- Primero el teléfono; al crecer se suman columnas, no se agrandan las mismas. Nada obliga a mover la página hacia el costado.
- Etiquetas de verdad: botón para hacer, enlace para ir, título con su nivel, tabla para datos. Lo de ARIA solo cuando no alcanza.
- La dirección guarda lo que importa: pestaña, filtro, página. Atrás vuelve al mismo lugar y a la misma altura.
- Un título de pestaña distinto por página, idioma declarado y «saltar al contenido».
- Siempre hay salida: el error 404, la búsqueda sin resultados y la sesión vencida dicen qué hacer.

## Tocar y escribir

- Lo que se toca mide 24 px como mínimo y 44 en el teléfono; la etiqueta y su casilla son una sola zona.
- Foco visible en todo, que ninguna barra fija tape. Una ventana abierta retiene el foco y, al cerrar, lo devuelve.
- Formularios: tipo de teclado correcto, autocompletado, permitir pegar y el gestor de contraseñas. Se valida al salir del campo o al enviar, no mientras se escribe; al fallar, el foco va al primer error. El botón queda activo hasta que empieza el envío.
- Campos de 16 px o más. Nunca bloquees el zoom.
- Lo que se arrastra también se puede hacer con un toque o con el teclado.

## Velocidad

- Lo principal visible antes de 2,5 s, respuesta a cada toque en menos de 200 ms y casi sin saltos al cargar (0,1 o menos). Mídelo; si no pudiste, dilo.
- Cada imagen con su tamaño reservado, en formato liviano, y las de abajo cargan después. Dos familias de letra como mucho.
- El esqueleto de carga tiene la forma de lo que va a aparecer.
- Mueve solo posición y opacidad, no ancho ni alto.

## Que la encuentren y se comparta

Título y descripción propios por página, imagen para compartir, dirección única de cada contenido, y nada importante solo dentro de una imagen.

## Terminado

- [ ] 320, 390, 768, 1280 y 1920 px de ancho, sin barra horizontal ni texto cortado.
- [ ] Tarea principal solo con teclado, y zoom al 200 %.
- [ ] Consola sin errores, y sin pedidos fallidos en la red.
- [ ] Claro, oscuro (si existe) y reducir movimiento.
- [ ] Velocidad medida con la herramienta que tengas, y dicho con cuál y en qué condiciones.
- [ ] Una revisión automática de accesibilidad y otra a mano: la automática no ve todo.
