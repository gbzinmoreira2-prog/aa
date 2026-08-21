"""Reference Color V1 desktop app for DaVinci Resolve."""
from __future__ import annotations

import os
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from PIL import Image, ImageTk

from color_match import generate_lut
from cube import write_cube


class ReferenceColorApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("AA Color Match — DaVinci Resolve")
        self.geometry("900x650")
        self.minsize(760, 560)
        self.reference: str | None = None
        self.preview_photo: ImageTk.PhotoImage | None = None
        self._build()

    def _build(self) -> None:
        root = ttk.Frame(self, padding=22)
        root.pack(fill="both", expand=True)

        ttk.Label(root, text="REFERENCE COLOR", font=("Segoe UI", 22, "bold")).pack(anchor="w")
        ttk.Label(
            root,
            text="Transforme o look de uma foto de referência em um LUT .cube para o DaVinci Resolve.",
            font=("Segoe UI", 10),
        ).pack(anchor="w", pady=(2, 16))

        preview_box = ttk.LabelFrame(root, text="Reference Color", padding=12)
        preview_box.pack(fill="both", expand=True)

        self.preview = ttk.Label(
            preview_box,
            text="SELECIONE UMA FOTO\n\nJPG • JPEG • PNG • TIFF • WEBP",
            anchor="center",
            justify="center",
        )
        self.preview.pack(fill="both", expand=True)
        self.preview.bind("<Button-1>", lambda _event: self.choose())

        controls = ttk.Frame(root)
        controls.pack(fill="x", pady=(14, 0))
        ttk.Button(controls, text="Selecionar foto", command=self.choose).pack(side="left")

        ttk.Label(controls, text="Intensidade").pack(side="left", padx=(18, 7))
        self.strength = tk.DoubleVar(value=0.80)
        ttk.Scale(
            controls,
            from_=0.0,
            to=1.0,
            variable=self.strength,
            orient="horizontal",
            length=210,
        ).pack(side="left")
        self.strength_label = ttk.Label(controls, text="80%", width=5)
        self.strength_label.pack(side="left", padx=7)
        self.strength.trace_add("write", self._update_strength)

        ttk.Button(controls, text="GERAR LUT .CUBE", command=self.generate).pack(side="right")

        self.status = ttk.Label(root, text="Nenhuma foto selecionada.")
        self.status.pack(anchor="w", pady=(10, 0))

    def _update_strength(self, *_args: object) -> None:
        self.strength_label.configure(text=f"{self.strength.get() * 100:.0f}%")

    def choose(self) -> None:
        path = filedialog.askopenfilename(
            title="Escolha a foto de referência",
            filetypes=[
                ("Imagens", "*.jpg *.jpeg *.png *.tif *.tiff *.webp"),
                ("Todos os arquivos", "*.*"),
            ],
        )
        if not path:
            return

        try:
            image = Image.open(path).convert("RGB")
            self.reference = path
            self._show_preview(image)
            self.status.configure(text=f"Referência: {Path(path).name}")
        except Exception as exc:
            messagebox.showerror("Reference Color", f"Não foi possível abrir a imagem:\n\n{exc}")

    def _show_preview(self, image: Image.Image) -> None:
        preview = image.copy()
        preview.thumbnail((820, 390), Image.Resampling.LANCZOS)
        self.preview_photo = ImageTk.PhotoImage(preview)
        self.preview.configure(image=self.preview_photo, text="")

    def generate(self) -> None:
        if not self.reference:
            messagebox.showwarning("Reference Color", "Escolha uma foto de referência primeiro.")
            return

        output = filedialog.asksaveasfilename(
            title="Salvar LUT .cube",
            defaultextension=".cube",
            filetypes=[("DaVinci Resolve LUT", "*.cube")],
            initialfile="AA_ReferenceColor.cube",
        )
        if not output:
            return

        try:
            self.status.configure(text="Analisando a referência e gerando LUT 33x33x33...")
            self.update_idletasks()
            lut, stats = generate_lut(
                self.reference,
                size=33,
                strength=float(self.strength.get()),
            )
            write_cube(output, lut, title="AA Reference Color")
            self.status.configure(text=f"LUT criado: {os.path.basename(output)}")
            messagebox.showinfo(
                "Reference Color",
                "LUT .cube criado com sucesso!\n\n"
                "No DaVinci Resolve, importe o arquivo nas LUTs e aplique-o em um node.\n\n"
                f"Média RGB da referência: "
                f"{stats['mean_rgb'][0]:.2f}, {stats['mean_rgb'][1]:.2f}, {stats['mean_rgb'][2]:.2f}",
            )
        except Exception as exc:
            self.status.configure(text="Erro ao gerar LUT.")
            messagebox.showerror("Reference Color", f"Não foi possível gerar o LUT:\n\n{exc}")


if __name__ == "__main__":
    ReferenceColorApp().mainloop()
