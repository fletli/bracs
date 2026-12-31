#!/usr/bin/env python3
"""index.html előállítása: a src/template.html __LEG__ helyére beírja a src/legenyesek.json tartalmát."""
import json, pathlib
root = pathlib.Path(__file__).parent
tpl = (root / "src/template.html").read_text(encoding="utf-8")
leg = json.loads((root / "src/legenyesek.json").read_text(encoding="utf-8"))
out = tpl.replace("__LEG__", json.dumps(leg, ensure_ascii=False, separators=(",", ":")))
(root / "index.html").write_text(out, encoding="utf-8")
print("index.html kész")
