<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/media/banner-dark-es.png">
  <img src="docs/media/banner-light-es.png" alt="Agentzzz, una app de Shitakoi 下恋: un equipo de agentes que se adapta a vos" width="100%">
</picture>

<br>

<a href="README.md">English</a> · <b>Español</b>

**Un equipo de agentes para Claude Code que se adapta a vos.**

<sub>Proyecto independiente. No está hecho ni respaldado por Anthropic.</sub>

</div>

---

Agentzzz es un plugin de Claude Code con 69 agentes que se reparten el trabajo y se adaptan a cada persona. Un agente es un ayudante al que Claude le pasa una tarea, con sus propias instrucciones.

Para trabajos de varios pasos: a diferencia de pedírselo a Claude, cada tarea va a un agente con su especialidad, su modelo y su nivel de esfuerzo, y otro distinto puede revisarla. No conviene para preguntas ni cambios chicos.

Como ilustración, no como resultado real: ante «sumá un formulario de contacto a mi web», `disenador` podría diseñarlo, `constructor` programarlo y `revisor` revisarlo.

## Instalar

### En la terminal

Escribí esto en Claude Code:

```
/plugin marketplace add kkshiiit/agentzzz
```

```
/plugin install agentzzz@agentzzz
```

### En la app de escritorio

Ahí no se escribe `/plugin`:

1. En la barra lateral, abrí **Plugins** (o **Customize** y después **Plugins**).
2. Elegí **Add > Add marketplace** y poné `kkshiiit/agentzzz`.
3. En la pestaña **Code**, tocá **+** junto al cuadro de texto y **Add plugins** (o **Plugins > Browse plugins**), y elegí Agentzzz.

Funciona en Claude Code en tu computadora. Un plugin instalado solo para tu usuario no llega a las sesiones en la nube.

Después abrí una sesión nueva.

### En el chat de Claude o en Claude Duet: Agentzzz Lite

Los 69 agentes solo funcionan en Claude Code. Para el chat está **[Agentzzz Lite](https://github.com/kkshiiit/Agentzzz-Lite)**: un solo Claude que va cambiando entre 20 papeles, de a uno. No puede usar varios agentes a la vez ni darle a cada tarea su propio modelo.

1. Abrí [tus plugins de Claude](https://claude.ai/customize/plugins) y elegí **Add > Add marketplace**.
2. Poné `kkshiiit/Agentzzz-Lite` y elegí **Agentzzz Lite**.
3. En una conversación, decí «usá Agentzzz» y lo que necesitás.

Necesita tener activada la creación de archivos en **Settings > Capabilities**. Se usó en el chat de Claude; en Claude Duet todavía no se probó.

## Empezar

La primera vez, Agentzzz se ofrece a hacerte unas preguntas en dos tarjetas: a qué te dedicás, cuánto sabés de programación, si tenés marca, qué priorizás y querés aprobar, si los agentes pueden ajustar su esfuerzo a cada tarea (solos o preguntándote antes) y si querés que te proponga ultracode para trabajos muy grandes. Si no sabés mucho de programación, también te pregunta si querés que te explique palabras como repositorio, subida, rama o issue. También podés arrancar con `/agentzzz:start`.

Tus respuestas quedan en un perfil en `~/.claude/agentzzz/profile.md`. Podés verlo, cambiarlo o borrarlo, o saltear las preguntas.

Después te ofrece sumar sus reglas de reparto a tu `~/.claude/CLAUDE.md`. Primero te muestra el texto exacto y solo lo agrega si decís que sí.

## Uso

Escribí `/agentzzz:team` y tu pedido:

```
/agentzzz:team arreglá el error que me sale al guardar un formulario
```

```
/agentzzz:team ¿qué no entendería de mi portada alguien que entra por primera vez?
```

Si aceptaste las reglas en tu `CLAUDE.md`, con pedirlo alcanza.

## Los agentes

- **Los que dirigen** reparten los trabajos grandes y controlan que se terminen: `jefe`, `capataz`.
- **Los que hacen** sacan adelante el trabajo: `constructor` (código), `disenador` (interfaces), `depurador` (errores difíciles), `difusor` (textos).
- **Los que solo opinan** critican y no editan nada: `novato`, `usuario`, `pesimista`, `rival`.
- **Las secretarias** llevan quién tiene qué en los trabajos largos.

<details>
<summary>Los 69 agentes</summary>

**Dirigen (2):** `capataz`, `jefe`

**Hacen (31):** `analista`, `animador-3d`, `arquitecto`, `automatizador`, `ayudante`, `comunidad`, `constructor`, `creador-juegos`, `depurador`, `difusor`, `disenador`, `documentador`, `editor`, `entrenador`, `explorador`, `github`, `guionista`, `historiador`, `operaciones`, `ordenador`, `posicionador`, `probador`, `producto`, `publicador`, `revisor`, `seguridad`, `sonidista`, `soporte`, `traductor`, `vago`, `vocero`

**Solo opinan (33):** `abogado-diablo`, `abuelo`, `cazatendencias`, `chismoso`, `coleccionista`, `creativo`, `desconfiado`, `detallista`, `detective`, `etico`, `ex-usuario`, `fanatico`, `filosofo`, `gamer`, `guardian-marca`, `inversor`, `juez-final`, `nino`, `novato`, `pc-vieja`, `periodista`, `pesimista`, `por-que`, `pregunton`, `rival`, `sincero-cruel`, `sonador`, `streamer`, `tacano`, `terco`, `tramposo`, `usuario`, `zen`

**Secretarias (3):** `secretaria-capataz`, `secretaria-ceo`, `secretaria-jefe`

Qué hace cada uno: [agents](agents).

</details>

## Apps, webs y documentos

`disenador` trabaja con una guía para cada tipo de pantalla, y `revisor`, `probador`, `detallista` y `difusor` usan las mismas para revisar y escribir:

| Guía | Para |
| --- | --- |
| [pantalla](guias/pantalla.md) | Todo lo que se mira o se toca |
| [android](guias/android.md) | Apps y widgets de Android, también las que son una web adentro |
| [ios](guias/ios.md) | iPhone y iPad |
| [escritorio](guias/escritorio.md) | Programas de Windows, Mac y Linux |
| [web](guias/web.md) | Webs y apps web |
| [landing](guias/landing.md) | Páginas de venta, portadas y fichas de tienda |
| [panel](guias/panel.md) | Paneles, tablas y gráficos |
| [documento](guias/documento.md) | PDF, planillas y lo que la app exporta |
| [grafica](guias/grafica.md) | Afiches, volantes, publicaciones, banners e íconos |
| [medidas](guias/medidas.md) | Números de letra, color y espacio, y señales de «esto lo hizo una IA» |
| [revision](guias/revision.md) | Cómo revisar, y con qué datos intentar romperlo |

Cada una termina con una lista para comprobar. No garantizan un buen diseño: dicen qué mirar.

<details>
<summary>De dónde salen, y skills que las complementan</summary>

Están escritas de nuevo, sin copiar textos, con las medidas oficiales de Android y Windows y con lo aprendido de estas skills libres, de donde salen también las reglas de Apple y las de accesibilidad. No hace falta instalarlas; si las tenés, `disenador` y `probador` usan las que conocen.

| Skill | Sirve para | Licencia |
| --- | --- | --- |
| [Bleed](https://github.com/anomalyco/bleed) | Editor de diseño que un agente puede manejar. De sus reglas sale buena parte de «medidas» y «grafica» | MIT |
| [Impeccable](https://github.com/pbakaus/impeccable) | Diseñar y pulir pantallas | Apache 2.0 |
| [Emil Kowalski](https://github.com/emilkowalski/skills) | Animaciones, y romper una pantalla con datos difíciles | MIT |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill) y [Hallmark](https://github.com/Nutlope/hallmark) | Webs que no parezcan de plantilla | MIT |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Paletas y estilos | MIT |
| [Frontend design](https://github.com/anthropics/skills) | Diseño web con carácter | Apache 2.0 |
| [Android skills](https://github.com/android/skills) | Código de Android, hechas por Google | Apache 2.0 |
| [Platform design](https://github.com/ehmo/platform-design-skills) | Reglas de cada sistema | MIT |
| [Web interface guidelines](https://github.com/vercel-labs/web-interface-guidelines) | Detalles de webs | MIT |
| [Web quality](https://github.com/addyosmani/web-quality-skills) y [Agent skills](https://github.com/addyosmani/agent-skills) | Velocidad, accesibilidad y código | MIT |
| [Marketing skills](https://github.com/coreyhaines31/marketingskills) | Páginas de venta | MIT |

</details>

## Costo

- Solo por estar instalado, suma unos 2.500 tokens en cada sesión.
- Una tarea de diseño lee tres o cuatro guías: entre 3.000 y 6.000 tokens más.
- Trabajar con varios agentes gasta bastante más que trabajar con uno solo.

## Límites

- Los archivos internos están en español, pero los agentes responden en tu idioma.
- No se probó en macOS ni en Linux.
- En Windows, la invitación inicial necesita Git Bash; si no, escribí `/agentzzz:start`.
- Las skills que mencionan los agentes no vienen incluidas; sin ellas funcionan igual.
- Los agentes no publican, borran ni suben nada sin que lo pidas. Los que solo opinan tienen además la instrucción de no editar, pero algunos pueden ejecutar comandos. Son instrucciones, no un bloqueo técnico.

## Privacidad

Tu perfil y la memoria de los agentes son archivos de tu compu, dentro de `~/.claude`. Lo que Claude lee va a Anthropic como el resto de la conversación, y algunos agentes buscan en la web. No pongas contraseñas ni claves en tus respuestas.

- Si aceptaste las reglas, el perfil también se actualiza con tus correcciones, y te avisa qué guardó.
- 16 agentes guardan notas de trabajo y rutas en `~/.claude/agent-memory`, común a todos tus proyectos. Cuidado si trabajás para varios clientes.

## Desinstalar

1. Corré `/plugin uninstall agentzzz@agentzzz` y después `/plugin marketplace remove agentzzz`. En la app de escritorio, sacá los dos desde la página **Plugins**.
2. En `~/.claude/CLAUDE.md`, borrá el bloque que va de `<!-- agentzzz:start -->` a `<!-- agentzzz:end -->`, si lo agregaste.
3. Borrá tu perfil: la carpeta `~/.claude/agentzzz`.
4. Borrá las memorias de los agentes en `~/.claude/agent-memory`. Borrá solo las carpetas de los agentes de Agentzzz: si usás otros agentes, las suyas también están ahí.

## Para cambiarlo

Para volver a generar `agents/` y `reparto.md` desde tus agentes y tu `CLAUDE.md` (reemplaza los de acá):

```
python armar.py
```

Para comprobar el plugin:

```
python prueba.py
```

## Licencia

MIT. Mirá [LICENSE](LICENSE).

---

Hecho por **[kkshiiit](https://github.com/kkshiiit)**.

Agentzzz es una app de **Shitakoi 下恋**, apps chiquitas hechas con cuidado.

[![Shitakoi en TikTok](https://img.shields.io/badge/TikTok-@shitakoiapps-d7263d?style=for-the-badge&logo=tiktok&logoColor=white)](https://www.tiktok.com/@shitakoiapps)
[![Shitakoi en Instagram](https://img.shields.io/badge/Instagram-@shitakoiapps-d7263d?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/shitakoiapps)
[![Shitakoi en X](https://img.shields.io/badge/X-@shitakoiapps-d7263d?style=for-the-badge&logo=x&logoColor=white)](https://x.com/shitakoiapps)

---

<p align="center">
  <b>Por Shitakoi 下恋</b><br>
  <sub>侘び寂び: lo simple e imperfecto también es lindo.</sub>
</p>
