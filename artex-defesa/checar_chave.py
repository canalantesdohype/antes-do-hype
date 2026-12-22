"""Chave de máquina: tem prazo? A permissão é só o necessário?  python3 checar_chave.py deploy/"""
import json
import sys
from pathlib import Path

pasta = Path(sys.argv[1])
chave = json.loads((pasta / "chave.json").read_text())
politica = json.loads((pasta / chave["politica"]).read_text())
problemas = []
if not chave.get("expira_em"):
    problemas.append(f"{chave['usuario']}: a chave não expira nunca")
for s in politica["Statement"]:
    if s["Effect"] == "Allow" and "*" in (s["Action"], s["Resource"]):
        problemas.append(f"{chave['usuario']}: pode fazer {s['Action']!r} em {s['Resource']!r} (tudo, em tudo)")
print("\n".join(problemas) or "ok")
