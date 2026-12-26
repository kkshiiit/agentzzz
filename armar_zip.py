#!/usr/bin/env python3
"""Crea los ZIP de Agentzzz Lite en dist/. Uso: python armar_zip.py"""
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
SKILL = "skills/agentzzz-lite/SKILL.md"
ZIPS = {
    "agentzzz-lite-skill.zip": {"agentzzz-lite/SKILL.md": SKILL},
    "agentzzz-lite-plugin.zip": {".claude-plugin/plugin.json": ".claude-plugin/plugin.json", SKILL: SKILL},
}

(RAIZ / "dist").mkdir(exist_ok=True)
for nombre, contenido in ZIPS.items():
    with zipfile.ZipFile(RAIZ / "dist" / nombre, "w") as z:
        for dentro, origen in contenido.items():
            info = zipfile.ZipInfo(dentro)  # fecha fija (1980): mismo ZIP en cada ejecución
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o644 << 16
            # read_text unifica los saltos de línea de Windows.
            z.writestr(info, (RAIZ / "lite" / origen).read_text(encoding="utf-8").encode("utf-8"))
    print(f"dist/{nombre}")
