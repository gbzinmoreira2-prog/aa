"""Adobe/Resolve-compatible .cube LUT writer."""
from __future__ import annotations

import numpy as np


def write_cube(path: str, lut: np.ndarray, title: str = "Reference Color") -> None:
    size = lut.shape[0]
    if lut.shape != (size, size, size, 3):
        raise ValueError("LUT must have shape (size, size, size, 3)")

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(f'TITLE "{title}"\n')
        f.write(f"LUT_3D_SIZE {size}\n")
        f.write("DOMAIN_MIN 0.0 0.0 0.0\n")
        f.write("DOMAIN_MAX 1.0 1.0 1.0\n")
        for r in range(size):
            for g in range(size):
                for b in range(size):
                    rgb = np.clip(lut[r, g, b], 0.0, 1.0)
                    f.write("%.8f %.8f %.8f\n" % tuple(float(v) for v in rgb))
