---
name: start
description: Bienvenida de Agentzzz / Agentzzz setup. Crea o cambia tu perfil para que el equipo se adapte a ti. Úsalo la primera vez o para cambiar preferencias.
---

Habla en el idioma de la persona. Si todavía no escribió nada, usa el de la conversación o su configuración; si no hay pista, pregunta en inglés y español a la vez.

## 1. Perfil
Lee `~/.claude/agentzzz/profile.md`. Si existe, muéstralo y pregunta qué quiere cambiar o borrar, y ofrece responder las preguntas de abajo que le falten; cambia solo eso y pasa al paso 2.

Si no existe, pregunta antes de hacer nada más, en una sola llamada a AskUserQuestion (tarjetas), con estas 4 preguntas traducidas. Si la herramienta no está, hazlas en un solo mensaje, con las opciones numeradas.
1. ¿Qué haces? Emprendimiento o negocio propio / Trabajo o equipo de otra persona / Estudio o aprendo / Proyectos personales. En «Otro» puede contar más.
2. ¿Cuánto sabes de programación y cómo te explico? Nada, explícame fácil y sin términos / Algo, explica lo nuevo / Bastante, corto y técnico.
3. ¿Tienes marca (nombre, colores, logo, tono)? Omitir / Sí, te la cuento / Todavía no.
4. ¿Qué priorizas y qué quieres aprobar? Gastar poco, y preguntarme antes de cambiar archivos / Equilibrado, preguntarme solo lo delicado / Máxima calidad, preguntarme solo lo delicado. Aclara que publicar, borrar, subir o gastar dinero se pregunta siempre.

Después haz una segunda llamada con estas preguntas. La 5, solo si en la 2 no eligió «Bastante»:
5. ¿Quieres que te explique palabras como repositorio, subida (push), rama, issue o commit? Sí, cada una la primera vez que aparezca / Sí, y explícame ahora las básicas / No hace falta.
6. ¿Quieres que el esfuerzo de los agentes (cuánto piensan antes de responder) se ajuste solo a cada tarea? Más esfuerzo suele dar mejor resultado y gasta más. Sí, automático / Sí, pero pregúntame antes de cada cambio / No, deja el de cada agente.
7. ¿Quieres usar ultracode en trabajos muy grandes? Reparte el trabajo en flujos más largos: tarda más y gasta bastante más. No usarlo / Proponérmelo cuando convenga y esperar mi aprobación.
El modelo no se pregunta: cada agente ya trae el suyo.

Si pide las básicas ahora, explica esas cinco en una línea cada una, con un ejemplo cotidiano y sin otros términos técnicos.

Si dijo que tiene marca y no la contó, pídele en un mensaje los datos que quiera dar. No inventes lo que falte.

Si no quiere responder, guarda igual el archivo con una sola línea, «sin perfil: prefirió no responder», para que no se le vuelva a preguntar, y dile que puede hacerlo después con `/agentzzz:start`.

Guarda `~/.claude/agentzzz/profile.md`: idioma, a qué se dedica, nivel y forma de explicar, si quiere que le expliques los términos técnicos (y cuáles ya le explicaste, para no repetir), esfuerzo (automático, preguntar cada cambio o fijo), ultracode (no o proponer), marca (o «sin marca»), prioridad y qué aprueba. Una línea por dato, 40 líneas como máximo, sin claves, contraseñas, documentos ni datos de salud o de pago. Muestra el archivo y dile que puede pedir verlo, cambiarlo o borrarlo cuando quiera.

## 2. Reglas de reparto (opcional)
Si `~/.claude/CLAUDE.md` ya tiene un bloque `<!-- agentzzz:start -->` igual al texto de `${CLAUDE_PLUGIN_ROOT}/reparto.md`, no hagas nada aquí.

Si no, lee `${CLAUDE_PLUGIN_ROOT}/reparto.md` y muestra el texto exacto que se agregaría, entero y sin resumir ni traducir, entre estas dos marcas:

```
<!-- agentzzz:start -->
(contenido de reparto.md)
<!-- agentzzz:end -->
```

Explica en una línea que con esto Claude reparte solo en todas las sesiones, que gasta más tokens y que se quita borrando el bloque. Sin esto puede usar `/agentzzz:team`. Pregunta si lo agrega y espera un sí claro.

Solo si acepta: agrega el bloque al final de `~/.claude/CLAUDE.md` (créalo si no existe). No reescribas ni cambies nada de lo que ya haya. Si ya hay un bloque entre esas marcas, reemplaza solo ese bloque. Si hay otras reglas de reparto fuera de las marcas, avisa que pueden contradecirse y deja que decida.

Termina con un ejemplo de `/agentzzz:team` relacionado con lo que hace.
