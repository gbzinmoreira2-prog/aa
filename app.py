"""Reference Color MVP desktop app."""
from __future__ import annotations

import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from color_match import generate_lut
from cube import write_cube


class ReferenceColorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Reference Color — DaVinci Resolve")
        self.geometry("620x390")
        self.resizable(False, False)
        self.reference = None
        self._build()

    def _build(self):
        root = ttk.Frame(self, padding=24)
        root.pack(fill="both", expand=True)

        ttk.Label(root, text="REFERENCE COLOR", font=("Segoe UI", 20, "bold")).pack(anchor="w")
        ttk.Label(root, text="Crie um look a partir de uma foto de referência", font=("Segoe UI", 10)).pack(anchor="w", pady=(0, 20))

        box = ttk.LabelFrame(root, text="Imagem de referência", padding=16)
        box.pack(fill="x")
        self.file_label = ttk.Label(box, text="Nenhuma imagem selecionada")
        self.file_label.pack(side="left", fill="x", expand=True)
        ttk.Button(box, text="Escolher foto", command=self.choose).pack(side="right")

        controls = ttk.LabelFrame(root, text="Intensidade", padding=16)
        controls.pack(fill="x", pady=16)
        self.strength = tk.DoubleVar(value=0.80)
        ttk.Scale(controls, from_=0.0, to=1.0, variable=self.strength, orient="horizontal").pack(side="left", fill="x", expand=True)
        self.strength_label = ttk.Label(controls, text="80%", width=6)
        self.strength_label.pack(side="right")
        self.strength.trace_add("write", lambda *_: self.strength_label.configure(text=f"{self.strength.get()*100:.0f}%"))

        self.status = ttk.Label(root, text="Pronto")
        self.status.pack(anchor="w", pady=(0, 10))
        ttk.Button(root, text="GERAR LUT .CUBE", command=self.generate).pack(fill="x", ipady=8)

    def choose(self):
        path = filedialog.askopenfilename(
            title="Escolha a foto de referência",
            filetypes=[("Imagens", "*.jpg *.jpeg *.png *.webp"), ("Todos os arquivos", "*.*")],
        )
        if path:
            self.reference = path
            self.file_label.configure(text=os.path.basename(path))
            self.status.configure(text="Foto carregada. Pronto para analisar.")

    def generate(self):
        if not self.reference:
            messagebox.showwarning("Reference Color", "Escolha uma foto de referência primeiro.")
            return
        output = filedialog.asksaveasfilename(
            title="Salvar LUT",
            defaultextension=".cube",
            filetypes=[("DaVinci Resolve LUT", "*.cube")],
            initialfile="ReferenceColor.cube",
        )
        if not output:
            return
        try:
            self.status.configure(text="Analisando referência e gerando LUT...")
            self.update_idletasks()
            lut, stats = generate_lut(self.reference, size=33, strength=float(self.strength.get()))
            write_cube(output, lut, title="Reference Color")
            self.status.configure(text=f"LUT criado: {os.path.basename(output)}")
            messagebox.showinfo("Reference Color", "LUT criado com sucesso.\n\nImporte o arquivo .cube no DaVinci Resolve e aplique-o ao seu node.")
        except Exception as exc:
            self.status.configure(text="Erro ao gerar LUT")
            messagebox.showerror("Reference Color", f"Não foi possível gerar o LUT:\n\n{exc}")


if __name__ == "__main__":
    ReferenceColorApp().mainloop()
