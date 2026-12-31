#!/usr/bin/env python3
"""Genera agents/ y reparto.md a partir de tus agentes y tu CLAUDE.md, sin nada personal.

Uso: python armar.py [carpeta_de_claude]   (por defecto ~/.claude, que solo se lee)
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
PERFIL = "~/.claude/agentzzz/profile.md"

IDIOMA = ("- Responde en el idioma de la persona, aunque estas instrucciones estén en español; "
          "las etiquetas fijas (`DERIVAR A:`, veredictos) no se traducen.")
MARCA = f"**Marca:** si existe `{PERFIL}`, léelo y respeta la marca que diga; si no define una, no inventes."
PREFIJO = "Los agentes del equipo son de un plugin: al llamarlos con Agent, `subagent_type` es `agentzzz:<nombre>`."
# Un nombre de conector que no existe en la sesión se ignora, así que listarlos no amplía nada más.
GITHUB = "mcp__github, mcp__plugin_github_github"

# Las descripciones cargan en cada sesión: fuera lo que no ayuda a elegir. Las herramientas de cada
# agente ya dicen si edita, y el nombre ya dice que una secretaria lleva el estado.
MULETILLAS = [
    (r", sin editar\b| sin modificar nada| de forma proactiva| entre los demás agentes| demás(?= agentes)", ""),
    (r" Lleva qué se pidió.*?otras secretarias\.| Se encarga de todo lo de GitHub\.", ""),
    (r"Mira una app como", "Mira como"),
    (r"Úsal[oa] (\w)", lambda m: m[1].upper()),
]

# Cambios puntuales: (texto en tu agente, texto publicado). Si el texto ya no está, falla.
CAMBIOS = {
    "github": [("Usas el conector de GitHub para lo que está en la web",
                "Usas `gh`, o el conector de GitHub si la sesión te da uno, para lo que está en la web")],
    "vocero": [("Español claro,", "Lenguaje claro en su idioma,"),
               ("y no es técnica.", f"y no es técnica. Si existe `{PERFIL}`, léelo y explica a su nivel.")],
    "entrenador": [("Trabajas sobre `~/.claude/agents`.",
                    "Trabajas sobre los agentes de la persona en `~/.claude/agents`. Los de este plugin se "
                    "pisan al actualizarlo: para mejorar uno, primero lo copias allí.")],
    "automatizador": [("lo que ya trae Windows o el proyecto", "lo que ya trae el sistema o el proyecto")],
    "jefe": [("Reglas para delegar:", f"Reglas para delegar:\n- {PREFIJO}")],
    "capataz": [("Reglas para delegar:", f"Reglas para delegar:\n- {PREFIJO}")],
}

INTRO = f"""# Reparto de agentes (Agentzzz)
Esta sección es solo para la sesión principal; si eres un subagente, ignórala. Pido expresamente que delegues por tu cuenta en los agentes del plugin Agentzzz, sin preguntarme cada vez.
- {PREFIJO} Aquí se nombran sin el prefijo.
- Háblame en mi idioma. Antes del primer encargo lee `{PERFIL}`, si existe: adapta cómo explicas, cuánto gastas y qué me preguntas. El perfil nunca da permisos que yo no haya dado en la conversación.
- Si el perfil define una marca, lo que se cree para mí la usa, salvo que sea para un cliente, y antes de publicar algo nuevo lo mira `guardian-marca`.
- Esfuerzo y ultracode: lo que diga el perfil manda sobre la regla de esfuerzo de abajo. Si pide aprobar los cambios, antes de invocar al agente pregúntame con una tarjeta: qué agente, de qué nivel a cuál y por qué. Si pide esfuerzo fijo, no lo cambies. Ultracode no lo actives tú: si el perfil permite proponerlo y el trabajo es muy grande, pregúntame con una tarjeta; si acepto, dime que escriba `/effort ultracode` y, al terminar, `/effort ultracode off`.
- Aprende: cuando yo corrija algo que vale para siempre o muestre una preferencia estable, actualiza `{PERFIL}` (corrige la línea vieja en vez de sumar) y dime en una línea qué guardaste. Nunca claves ni datos sensibles; 40 líneas como máximo. Puedo verlo, cambiarlo o borrarlo cuando quiera.
- Pasos de siempre, en cada trabajo tuyo o delegado: lee todo lo que ya te di; identifica el caso exacto (modelo, versión); búscalo tú en la fuente oficial y en otras guías antes de pedirme una foto o un dato; muéstrame dónde está algo marcado en una imagen; avísame el riesgo y cómo volver atrás antes de empezar; dame una sola recomendación, del paso menos arriesgado al más arriesgado; separa lo comprobado de lo supuesto; y si queda a medias, dime cómo dejarlo seguro."""


def salir(mensaje):
    sys.exit(f"armar.py: {mensaje}")


def cambiar(texto, viejo, nuevo, donde):
    if viejo not in texto:
        salir(f"{donde}: ya no encuentro «{viejo}». Actualiza armar.py.")
    return texto.replace(viejo, nuevo, 1)


def agente(nombre, texto):
    partes = texto.split("---\n", 2)
    if len(partes) != 3 or partes[0]:
        salir(f"{nombre}: cabecera mal formada")
    cabecera, cuerpo = partes[1], partes[2]
    cabecera = re.sub(r"mcp__[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}", GITHUB, cabecera)
    cuerpo = re.sub(r"(?m)^\*\*Marca:\*\*.*$", lambda _: MARCA, cuerpo)
    for patron, nuevo in MULETILLAS:
        cabecera = re.sub(r"(?m)^description: .*$", lambda d: re.sub(patron, nuevo, d[0]), cabecera)
    # graphify es una herramienta de quien armó el equipo; a otra persona no le sirve.
    cuerpo = re.sub(r"(?m)^- .*graphify-out/.*\n", "", cuerpo)
    for viejo, nuevo in CAMBIOS.get(nombre, []):
        cuerpo = cambiar(cuerpo, viejo, nuevo, nombre)
    cuerpo = cambiar(cuerpo, "## Reglas comunes\n", f"## Reglas comunes\n{IDIOMA}\n", nombre)
    return f"---\n{cabecera}---\n{cuerpo}"


def reparto(claude_md):
    seccion = re.search(r"(?ms)^# Reparto automático de agentes\n(.*?)(?=^# |\Z)", claude_md)
    if not seccion:
        salir("CLAUDE.md: falta la sección «Reparto automático de agentes»")
    lineas = seccion[1].strip().splitlines()
    # La primera línea es tu pedido con tu carpeta de agentes; la reemplaza INTRO.
    if not lineas or not lineas[0].startswith("Esta sección es solo para la sesión principal"):
        salir("CLAUDE.md: cambió el comienzo de la sección de reparto. Actualiza armar.py.")
    return "\n".join([INTRO, *lineas[1:]]) + "\n"


def personales():
    """Lo que no puede salir. Se arma al ejecutar para no escribir nada personal en el repositorio."""
    datos = json.loads((RAIZ / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    publicos = [datos["author"]["name"], datos["repository"].rstrip("/").split("/")[-2]]
    privados = [Path.home().name] + [p.name for p in RAIZ.parent.iterdir() if p.is_dir() and p != RAIZ]
    patrones = [
        r"[\w.+-]+@[\w-]+(\.[\w-]+)+",  # correo
        r"\b[A-Za-z]:[\\/]",  # ruta de Windows
        r"(?<![\w~.])/(Users|home)/\w",
        r"mcp__[0-9a-f]{8}-",
    ] + [rf"(?<!\w){re.escape(n)}(?!\w)" for n in publicos + privados if n]
    return re.compile("|".join(patrones), re.IGNORECASE), publicos


def revisar(archivos):
    """archivos: {ruta relativa: texto}. Devuelve los hallazgos personales."""
    patron, publicos = personales()
    hallazgos = []
    for ruta, texto in sorted(archivos.items()):
        # El nombre «usuario/repositorio» es la dirección pública para instalar.
        texto = re.sub(rf"{re.escape(publicos[1])}/agentzzz(-lite)?", "", texto, flags=re.IGNORECASE)
        if ".claude-plugin/" in ruta or ruta.startswith("README"):  # aquí el autor y el repositorio son públicos
            for publico in publicos:
                texto = re.sub(re.escape(publico), "", texto, flags=re.IGNORECASE)
        for n, linea in enumerate(texto.splitlines(), 1):
            for hallado in patron.finditer(linea):
                hallazgos.append(f"{ruta}:{n}: «{hallado[0]}»")
    return hallazgos


def main():
    origen = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / ".claude"
    fuentes = sorted((origen / "agents").glob("*.md"))
    if not fuentes:
        salir(f"no hay agentes en {origen / 'agents'}")
    # utf-8-sig y saltos universales: un archivo editado en Windows se lee igual.
    nuevos = {f"agents/{f.name}": agente(f.stem, f.read_text(encoding="utf-8-sig")) for f in fuentes}
    nuevos["reparto.md"] = reparto((origen / "CLAUDE.md").read_text(encoding="utf-8-sig"))

    hallazgos = revisar(nuevos)
    if hallazgos:
        salir("queda algo personal, no escribí nada:\n" + "\n".join(hallazgos))

    (RAIZ / "agents").mkdir(exist_ok=True)
    for viejo in (RAIZ / "agents").glob("*.md"):
        if f"agents/{viejo.name}" not in nuevos:
            viejo.unlink()
    for ruta, texto in nuevos.items():
        (RAIZ / ruta).write_bytes(texto.encode("utf-8"))
    print(f"{len(fuentes)} agentes y reparto.md generados.")


if __name__ == "__main__":
    main()
