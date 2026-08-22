"""AA Color Match bridge for DaVinci Resolve 20/21 scripting API.

Run this script from Resolve's scripting environment after generating a LUT.
It applies the selected LUT to the current clip's first node.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path


def get_resolve():
    try:
        import DaVinciResolveScript as dvr_script
    except ImportError as exc:
        raise RuntimeError(
            "DaVinciResolveScript não foi encontrado. Execute este script pelo ambiente de scripting do DaVinci Resolve."
        ) from exc
    resolve = dvr_script.scriptapp("Resolve")
    if resolve is None:
        raise RuntimeError("Não foi possível conectar ao DaVinci Resolve.")
    return resolve


def apply_lut(lut_path: str, node_index: int = 1) -> bool:
    lut = str(Path(lut_path).resolve())
    if not os.path.isfile(lut):
        raise FileNotFoundError(lut)

    resolve = get_resolve()
    pm = resolve.GetProjectManager()
    project = pm.GetCurrentProject() if pm else None
    if project is None:
        raise RuntimeError("Abra um projeto no DaVinci Resolve primeiro.")

    timeline = project.GetCurrentTimeline()
    if timeline is None:
        raise RuntimeError("Abra uma timeline primeiro.")

    item = timeline.GetCurrentVideoItem()
    if item is None:
        # Some Resolve versions expose the current item through the MediaPool selection.
        mp = project.GetMediaPool()
        selected = mp.GetSelectedClips() if mp else []
        if selected:
            item = selected[0]

    if item is None:
        raise RuntimeError("Selecione um clipe na página Color antes de aplicar o LUT.")

    graph = item.GetNodeGraph()
    if graph is None:
        raise RuntimeError("Não foi possível acessar o node graph do clipe.")

    project.RefreshLUTList()
    if graph.SetLUT(int(node_index), lut):
        return True

    # Resolve can require a LUT to live below its master LUT directory.
    # The script reports the normal failure instead of silently copying files.
    raise RuntimeError(
        "O Resolve não reconheceu o LUT. Importe o .cube para uma pasta de LUTs configurada no Resolve, "
        "atualize a lista de LUTs e tente novamente."
    )


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: resolve_apply.py <arquivo.cube> [node_index]")
        raise SystemExit(2)
    idx = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    print("AA Color Match:", "LUT aplicado." if apply_lut(sys.argv[1], idx) else "falhou")
