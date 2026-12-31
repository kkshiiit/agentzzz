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

It needs file creation turned on in **Settings > Capabilities**. It has been used in Claude chat; it has not been tested in Claude Duet yet.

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

## Apps, websites and documents

`disenador` works with one guide per kind of screen, and `revisor`, `probador`, `detallista` and `difusor` use the same ones to review and write. The guides are in Spanish.

| Guide | For |
| --- | --- |
| [pantalla](guias/pantalla.md) | Anything people look at or touch |
| [android](guias/android.md) | Android apps and widgets, including web apps in an APK |
| [ios](guias/ios.md) | iPhone and iPad |
| [escritorio](guias/escritorio.md) | Windows, Mac and Linux programs |
| [web](guias/web.md) | Websites and web apps |
| [landing](guias/landing.md) | Landing pages, home pages and store listings |
| [panel](guias/panel.md) | Dashboards, tables and charts |
| [documento](guias/documento.md) | PDFs, spreadsheets and whatever the app exports |
| [grafica](guias/grafica.md) | Posters, flyers, social posts, banners and icons |
| [medidas](guias/medidas.md) | Numbers for type, color and spacing, and signs that "an AI made this" |
| [revision](guias/revision.md) | How to review, and which data to break things with |

Each one ends with a checklist. They do not guarantee good design: they say what to look at.

<details>
<summary>Where they come from, and skills that go well with them</summary>

They are written from scratch, with no copied text, using the official Android and Windows measurements and what these open skills teach, which is also where the Apple and accessibility rules come from. You do not need to install them; if you have them, `disenador` and `probador` use the ones they know.

| Skill | Good for | License |
| --- | --- | --- |
| [Bleed](https://github.com/anomalyco/bleed) | A design editor an agent can drive. Much of "medidas" and "grafica" comes from its rules | MIT |
| [Impeccable](https://github.com/pbakaus/impeccable) | Designing and polishing screens | Apache 2.0 |
| [Emil Kowalski](https://github.com/emilkowalski/skills) | Animation, and breaking a screen with hard data | MIT |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill) and [Hallmark](https://github.com/Nutlope/hallmark) | Websites that do not look like templates | MIT |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Palettes and styles | MIT |
| [Frontend design](https://github.com/anthropics/skills) | Web design with character | Apache 2.0 |
| [Android skills](https://github.com/android/skills) | Android code, made by Google | Apache 2.0 |
| [Platform design](https://github.com/ehmo/platform-design-skills) | Rules for each system | MIT |
| [Web interface guidelines](https://github.com/vercel-labs/web-interface-guidelines) | Website details | MIT |
| [Web quality](https://github.com/addyosmani/web-quality-skills) and [Agent skills](https://github.com/addyosmani/agent-skills) | Speed, accessibility and code | MIT |
| [Marketing skills](https://github.com/coreyhaines31/marketingskills) | Landing pages | MIT |

</details>

## Cost

- Just being installed adds about 2,500 tokens to every session.
- A design task reads three or four guides: 3,000 to 6,000 more tokens.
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
