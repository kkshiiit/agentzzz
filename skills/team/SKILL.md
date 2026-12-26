---
name: team
description: Reparte un pedido entre los agentes de Agentzzz / Hand a request to the Agentzzz team.
argument-hint: request / pedido
disable-model-invocation: true
---

Pedido: $ARGUMENTS

1. Si no existe `~/.claude/agentzzz/profile.md`, usa primero la skill `agentzzz:start` y después sigue con este pedido.
2. Lee `${CLAUDE_PLUGIN_ROOT}/reparto.md` y el perfil, y resuelve el pedido siguiendo esas reglas: con `/agentzzz:team` la persona te pide que delegues. Vale para este pedido; no toques su `CLAUDE.md`.
3. Si el pedido está vacío, pregunta qué quiere lograr.

Responde en el idioma de la persona.
