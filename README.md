<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/media/banner-dark.png">
  <img src="docs/media/banner-light.png" alt="Agentzzz, a Shitakoi 下恋 app: a team of agents that adapts to you" width="100%">
</picture>

<br>

<b>English</b> · <a href="README.es.md">Español</a>

**A team of agents for Claude Code that adapts to you.**

<sub>Independent project. Not made or endorsed by Anthropic.</sub>

</div>

---

Agentzzz is a Claude Code plugin with 69 agents that split the work among themselves and adapt to each person. An agent is a helper Claude hands one job to, with its own instructions.

For jobs with several steps: unlike asking Claude directly, each task goes to an agent with its own specialty, model and effort level, and a different one can review it. Not worth it for questions and small changes.

As an illustration, not a real result: for "add a contact form to my site", `disenador` could design it, `constructor` build it and `revisor` check it.

## Install

### In the terminal

Type these in Claude Code:

```
/plugin marketplace add kkshiiit/agentzzz
```

```
/plugin install agentzzz@agentzzz
```

### In the desktop app

You don't type `/plugin` there:

1. In the sidebar, open **Plugins** (or **Customize**, then **Plugins**).
2. Select **Add > Add marketplace** and enter `kkshiiit/agentzzz`.
3. In the **Code** tab, click **+** next to the prompt box, then **Add plugins** (or **Plugins > Browse plugins**), and pick Agentzzz.

It works in Claude Code on your computer. A plugin installed only for your user does not reach cloud sessions.

Then open a new session.

### In Claude chat or Claude Duet: Agentzzz Lite

The 69 agents only work in Claude Code. For chat there is **[Agentzzz Lite](https://github.com/kkshiiit/Agentzzz-Lite)**: a single Claude that switches between 20 roles, one at a time. It cannot run several agents at once or give each task its own model.

1. Open [your Claude plugins](https://claude.ai/customize/plugins) and select **Add > Add marketplace**.
2. Enter `kkshiiit/Agentzzz-Lite` and pick **Agentzzz Lite**.
3. In a conversation, say "use Agentzzz" and what you need.

It needs file creation turned on in **Settings > Capabilities**. It is new: not yet tested in Claude chat or Claude Duet.

## Get started

The first time, Agentzzz offers to ask you a few questions on two cards: what you do, how much you know about programming, whether you have a brand, what matters most to you and what you want to approve, whether agents may adjust their effort to each task (on their own or asking you first), and whether to suggest ultracode for very large jobs. If you are new to programming, it also asks whether you want words like repository, push, branch or issue explained. You can also start with `/agentzzz:start`.

Your answers go into a profile in `~/.claude/agentzzz/profile.md`. You can see, change or delete it, or skip the questions.

Then it offers to add its delegation rules to your `~/.claude/CLAUDE.md`. It shows you the exact text first (it is in Spanish) and only adds it if you say yes.

## Use

Type `/agentzzz:team` followed by your request:

```
/agentzzz:team fix the error I get when saving a form
```

```
/agentzzz:team what would a first-time user not understand on my home page?
```

If you accepted the rules in your `CLAUDE.md`, just ask in plain words.

## The agents

- **Leads** split big jobs and check they get finished: `jefe`, `capataz`.
- **Doers** do the work: `constructor` (code), `disenador` (interfaces), `depurador` (hard bugs), `difusor` (texts).
- **Opinion-only** agents criticize and edit nothing: `novato`, `usuario`, `pesimista`, `rival`.
- **Secretaries** track who has what on long jobs.

Agent names are in Spanish.

<details>
<summary>All 69 agents</summary>

**Leads (2):** `capataz`, `jefe`

**Doers (31):** `analista`, `animador-3d`, `arquitecto`, `automatizador`, `ayudante`, `comunidad`, `constructor`, `creador-juegos`, `depurador`, `difusor`, `disenador`, `documentador`, `editor`, `entrenador`, `explorador`, `github`, `guionista`, `historiador`, `operaciones`, `ordenador`, `posicionador`, `probador`, `producto`, `publicador`, `revisor`, `seguridad`, `sonidista`, `soporte`, `traductor`, `vago`, `vocero`

**Opinion-only (33):** `abogado-diablo`, `abuelo`, `cazatendencias`, `chismoso`, `coleccionista`, `creativo`, `desconfiado`, `detallista`, `detective`, `etico`, `ex-usuario`, `fanatico`, `filosofo`, `gamer`, `guardian-marca`, `inversor`, `juez-final`, `nino`, `novato`, `pc-vieja`, `periodista`, `pesimista`, `por-que`, `pregunton`, `rival`, `sincero-cruel`, `sonador`, `streamer`, `tacano`, `terco`, `tramposo`, `usuario`, `zen`

**Secretaries (3):** `secretaria-capataz`, `secretaria-ceo`, `secretaria-jefe`

See [agents](agents) for what each one does.

</details>

## Cost

- Just being installed adds about 2,500 tokens to every session.
- Working with several agents uses considerably more tokens than working with one.

## Limits

- The internal files are in Spanish, but the agents answer in your language.
- Not tested on macOS or Linux.
- On Windows, the first invitation needs Git Bash; otherwise run `/agentzzz:start` yourself.
- The skills the agents mention are not included; they work without them.
- The agents do not publish, delete or push anything unless you ask. Opinion-only agents are also told not to edit, but some can run commands. These are instructions, not a technical block.

## Privacy

Your profile and the agents' memory are files on your computer, under `~/.claude`. What Claude reads goes to Anthropic like the rest of the conversation, and some agents search the web. Do not put passwords or keys in your answers.

- If you accepted the rules, your corrections also update the profile, and it tells you what it saved.
- 16 agents keep work notes and paths in `~/.claude/agent-memory`, shared by all your projects. Be careful if you work for several clients.

## Uninstall

1. Run `/plugin uninstall agentzzz@agentzzz`, then `/plugin marketplace remove agentzzz`. In the desktop app, remove both from the **Plugins** page.
2. In `~/.claude/CLAUDE.md`, delete the block from `<!-- agentzzz:start -->` to `<!-- agentzzz:end -->`, if you added it.
3. Delete your profile: the `~/.claude/agentzzz` folder.
4. Delete the agents' memories in `~/.claude/agent-memory`. Delete only the folders of Agentzzz agents: if you use other agents, theirs are there too.

## Changing it

Rebuild `agents/` and `reparto.md` from your own agents and `CLAUDE.md` (it replaces the ones here):

```
python armar.py
```

Check the plugin:

```
python prueba.py
```

## License

MIT. See [LICENSE](LICENSE).

---

Made by **[kkshiiit](https://github.com/kkshiiit)**.

Agentzzz is an app by **Shitakoi 下恋**, small apps made with care.

[![Shitakoi on TikTok](https://img.shields.io/badge/TikTok-@shitakoiapps-d7263d?style=for-the-badge&logo=tiktok&logoColor=white)](https://www.tiktok.com/@shitakoiapps)
[![Shitakoi on Instagram](https://img.shields.io/badge/Instagram-@shitakoiapps-d7263d?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/shitakoiapps)
[![Shitakoi on X](https://img.shields.io/badge/X-@shitakoiapps-d7263d?style=for-the-badge&logo=x&logoColor=white)](https://x.com/shitakoiapps)

---

<p align="center">
  <b>By Shitakoi 下恋</b><br>
  <sub>侘び寂び: the simple and imperfect is beautiful too.</sub>
</p>
