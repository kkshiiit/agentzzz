#!/usr/bin/env python3
"""Comprueba el plugin. Uso: python prueba.py"""
import json
import re
import sys

import armar

# Campos que Claude Code admite en agentes de un plugin (plugins/components, «Agents»).
CAMPOS = {"name", "description", "model", "effort", "maxTurns", "autoCompactWindow", "tools",
          "disallowedTools", "skills", "memory", "background", "omitClaudeMd", "isolation", "color"}
# Palabras entre comillas invertidas que no son agentes.
NO_AGENTES = {"ayuda", "comprobada", "description", "effort", "gasto", "gh", "git", "hecha", "high", "low", "max", "pendiente", "trabada", "xhigh"}

SUPERFICIES = {"android", "ios", "escritorio", "web", "landing", "panel", "documento", "grafica"}

errores = []


def comprobar(ok, mensaje):
    if not ok:
        errores.append(mensaje)


def cabecera(ruta, texto):
    m = re.match(r"---\n(.*?)\n---\n(.*)", texto, re.DOTALL)
    if not m:
        errores.append(f"{ruta}: sin cabecera")
        return {}, texto
    campos = {}
    for linea in m[1].splitlines():
        clave, sep, valor = linea.partition(": ")
        # «: » o « #» dentro de un valor sin comillas rompen el YAML.
        comprobar(sep and valor and ": " not in valor and " #" not in valor, f"{ruta}: YAML inválido en «{linea[:40]}»")
        campos[clave] = valor
    return campos, m[2]


archivos = {p.relative_to(armar.RAIZ).as_posix(): p.read_text(encoding="utf-8")
            for p in armar.RAIZ.rglob("*")
            if p.is_file() and p.suffix in {".md", ".json", ".py"}}

guias = {r.removeprefix("guias/"): t for r, t in archivos.items() if r.startswith("guias/")}
comprobar({f"{s}.md" for s in SUPERFICIES | {"pantalla", "medidas", "revision"}} == guias.keys(), "guias/: falta o sobra una guía")
for nombre, texto in guias.items():
    # Un agente las lee enteras en cada encargo: cortas, y con un final que se pueda comprobar.
    comprobar(len(texto) < 6000, f"guias/{nombre}: {len(texto)} caracteres, el máximo es 6000")
    comprobar(nombre == "revision.md" or texto.count("\n- [ ] ", texto.find("\n## Terminado\n")) >= 4,
              f"guias/{nombre}: falta la lista «Terminado»")

solo_opinan = armar.opinan(archivos["reparto.md"])
nombres, descripciones = [], []
agentes = {r: t for r, t in archivos.items() if r.startswith("agents/")}
comprobar(agentes, "no hay agentes: ejecuta armar.py")
for ruta, texto in agentes.items():
    campos, cuerpo = cabecera(ruta, texto)
    nombre = campos.get("name", "")
    nombres.append(nombre)
    descripciones.append(f"agentzzz:{nombre}: {campos.get('description', '')}")
    comprobar(ruta == f"agents/{nombre}.md", f"{ruta}: name no coincide con el archivo")
    comprobar(campos.keys() <= CAMPOS, f"{ruta}: campos no admitidos {campos.keys() - CAMPOS}")
    comprobar(campos.get("description") and campos.get("model"), f"{ruta}: falta description o model")
    comprobar(armar.IDIOMA in cuerpo, f"{ruta}: falta la regla de idioma")
    comprobar("No hagas commit, push" in cuerpo, f"{ruta}: falta la regla de permisos")
    comprobar(("- Equipo: " in cuerpo) != (nombre in solo_opinan), f"{ruta}: la lista del equipo no corresponde a su grupo")
    for guia in re.findall(r"`(?:[^`\s]*/)?([a-z]+\.md)`", cuerpo):
        comprobar(guia in guias or guia == "profile.md", f"{ruta}: cita una guía que no existe: {guia}")
    comprobar("/guias" not in cuerpo or "Read" in campos.get("tools", ""), f"{ruta}: cita guías y no puede leer")
    if "Agent" in [t.strip() for t in campos.get("tools", "").split(",")]:
        comprobar(armar.PREFIJO in cuerpo, f"{ruta}: llama a otros sin el prefijo")
comprobar(len(nombres) == len(set(nombres)), "hay nombres repetidos")
comprobar(solo_opinan <= set(nombres), f"el reparto nombra a quien no existe: {solo_opinan - set(nombres)}")

for ruta, texto in archivos.items():
    if not ruta.endswith(".md") or ruta.startswith(("guias/", "docs/")):  # ahí nadie nombra agentes
        continue
    for linea in texto.splitlines():
        if not linea.startswith("Skill"):  # las líneas «Skill…» nombran skills, no agentes
            for citado in re.findall(r"`([a-z]+(?:-[a-z0-9]+)*)`", linea):
                comprobar(citado in nombres or citado in NO_AGENTES, f"{ruta}: cita un agente que no existe: {citado}")
    for citado in re.findall(r"agentzzz:([a-z][a-z0-9-]*)(?!-->)", texto):
        if not f"<!-- agentzzz:{citado} -->" in texto:
            comprobar(citado in nombres or citado in {"start", "team"}, f"{ruta}: agentzzz:{citado} no existe")

for skill in ("start", "team"):
    ruta = f"skills/{skill}/SKILL.md"
    campos, cuerpo = cabecera(ruta, archivos.get(ruta, ""))
    comprobar(campos.get("name") == skill and campos.get("description"), f"{ruta}: falta name o description")
    comprobar("${CLAUDE_PLUGIN_ROOT}/reparto.md" in cuerpo, f"{ruta}: no usa reparto.md")
    if campos.get("disable-model-invocation") != "true":
        descripciones.append(f"agentzzz:{skill}: {campos.get('description', '')}")

for nombre in ("plugin", "marketplace"):
    datos = json.loads(archivos[f".claude-plugin/{nombre}.json"])
    comprobar(datos["name"] == "agentzzz", f"{nombre}.json: nombre")

plugins = json.loads(archivos[".claude-plugin/marketplace.json"])["plugins"]
for p in plugins:
    manifiesto = armar.RAIZ / p["source"] / ".claude-plugin" / "plugin.json"
    comprobar(manifiesto.is_file() and json.loads(manifiesto.read_text(encoding="utf-8"))["name"] == p["name"],
              f"marketplace.json: {p['name']} no apunta a su plugin")

comprobar(armar.revisar({"x.md": "a" + "@" + "b.com"}), "el filtro de datos personales no detecta un correo")
errores += armar.revisar(archivos)

if errores:
    sys.exit("\n".join(errores))
letras = sum(map(len, descripciones))
print(f"OK: {len(nombres)} agentes, 2 skills, {len(guias)} guías. Descripciones: {letras} caracteres, unos {letras // 4} tokens.")
