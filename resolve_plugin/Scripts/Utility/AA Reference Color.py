"""AA Reference Color - DaVinci Resolve Studio internal UI script.

Install this folder under Resolve/Fusion/Scripts/Utility and launch it from
Workspace > Scripts > Utility > AA Reference Color.

UIManager scripts require DaVinci Resolve Studio on current Resolve versions.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
PACKAGE_DIR = SCRIPT_DIR / "AA Reference Color"
if str(PACKAGE_DIR) not in sys.path:
    sys.path.insert(0, str(PACKAGE_DIR))

import DaVinciResolveScript as dvr_script

resolve = dvr_script.scriptapp("Resolve")
if resolve is None:
    raise RuntimeError("Não foi possível conectar ao DaVinci Resolve.")

fu = dvr_script.scriptapp("Fusion")
if fu is None:
    raise RuntimeError("Não foi possível acessar o Fusion UI Manager.")

ui = fu.UIManager
disp = dvr_script.UIDispatcher(ui)

from color_match import generate_lut
from cube import write_cube


class AAReferenceColor:
    def __init__(self):
        self.reference = None
        self.preview = "Nenhuma foto selecionada"
        self.window = disp.AddWindow(
            {
                "ID": "AAReferenceColor",
                "WindowTitle": "AA Reference Color",
                "Geometry": [250, 160, 760, 560],
            },
            ui.VGroup(
                {"Spacing": 10, "Margin": 18},
                [
                    ui.Label({"Text": "REFERENCE COLOR", "StyleSheet": "font-size: 22px; font-weight: bold;"}),
                    ui.Label({"Text": "Transforme o look de uma foto de referência em um node do DaVinci Resolve."}),
                    ui.HGroup(
                        {"Weight": 1},
                        [
                            ui.VGroup(
                                {"Weight": 1},
                                [
                                    ui.Label({"ID": "Preview", "Text": self.preview, "Alignment": {"AlignHCenter": True, "AlignVCenter": True}, "MinimumSize": [400, 280]}),
                                    ui.Button({"ID": "Choose", "Text": "ESCOLHER FOTO"}),
                                ],
                            ),
                            ui.VGroup(
                                {"Weight": 0.55, "Spacing": 12},
                                [
                                    ui.Label({"Text": "Intensidade"}),
                                    ui.Slider({"ID": "Strength", "Minimum": 0, "Maximum": 100, "Value": 80}),
                                    ui.Label({"ID": "StrengthValue", "Text": "80%"}),
                                    ui.Button({"ID": "Analyze", "Text": "ANALISAR"}),
                                    ui.Button({"ID": "Match", "Text": "MATCH + CRIAR NODE", "Enabled": False}),
                                    ui.Label({"ID": "Status", "Text": "Escolha uma foto para começar."}),
                                ],
                            ),
                        ],
                    ),
                ],
            ),
        )
        self._bind()

    def _bind(self):
        self.window.On.AAReferenceColor.Close = self.close
        self.window.On.Choose.Clicked = self.choose
        self.window.On.Strength.ValueChanged = self.strength_changed
        self.window.On.Analyze.Clicked = self.analyze
        self.window.On.Match.Clicked = self.match

    def set_status(self, text):
        self.window.Find("Status").Text = text

    def close(self, _ev=None):
        disp.ExitLoop()

    def choose(self, _ev=None):
        path = self.window.GetFileName("Escolha a foto de referência", "", "Images (*.jpg *.jpeg *.png *.tif *.tiff *.webp)")
        if not path:
            return
        self.reference = path
        self.window.Find("Preview").Text = Path(path).name
        self.window.Find("Match").Enabled = False
        self.set_status("Foto carregada. Clique em ANALISAR.")

    def strength_changed(self, ev):
        self.window.Find("StrengthValue").Text = f"{int(ev.Value)}%"

    def analyze(self, _ev=None):
        if not self.reference:
            self.set_status("Escolha uma foto de referência primeiro.")
            return
        try:
            self.set_status("Analisando referência...")
            self.window.Find("Analyze").Enabled = False
            self.window.Find("Match").Enabled = False
            self._stats = generate_lut(self.reference, size=33, strength=float(self.window.Find("Strength").Value) / 100.0)[1]
            self.set_status(
                "Análise concluída — "
                f"RGB médio {self._stats['mean_rgb'][0]:.0f}, "
                f"{self._stats['mean_rgb'][1]:.0f}, "
                f"{self._stats['mean_rgb'][2]:.0f}."
            )
            self.window.Find("Match").Enabled = True
        except Exception as exc:
            self.set_status(f"Erro: {exc}")
        finally:
            self.window.Find("Analyze").Enabled = True

    def match(self, _ev=None):
        if not self.reference:
            return
        try:
            self.set_status("Gerando LUT e criando node...")
            strength = float(self.window.Find("Strength").Value) / 100.0
            lut, stats = generate_lut(self.reference, size=33, strength=strength)
            out_dir = Path(os.environ.get("TEMP", str(Path.home()))) / "AA_ReferenceColor"
            out_dir.mkdir(parents=True, exist_ok=True)
            lut_path = out_dir / "AA_ReferenceColor.cube"
            write_cube(str(lut_path), lut, title="AA Reference Color")
            project = resolve.GetProjectManager().GetCurrentProject()
            timeline = project.GetCurrentTimeline() if project else None
            item = timeline.GetCurrentVideoItem() if timeline else None
            if item is None:
                raise RuntimeError("Selecione um clipe na página Color.")
            graph = item.GetNodeGraph()
            if graph is None:
                raise RuntimeError("Não foi possível acessar o node graph.")
            graph.AddNode("Corrector")
            nodes = graph.GetToolsInList() or []
            node_index = max(nodes.keys()) if nodes else 1
            graph.SetLUT(node_index, str(lut_path))
            project.RefreshLUTList()
            self.set_status(f"MATCH concluído — node {node_index} criado.")
        except Exception as exc:
            self.set_status(f"Erro ao criar node: {exc}")

    def run(self):
        self.window.Show()
        disp.RunLoop()
        self.window.Hide()


AAReferenceColor().run()
