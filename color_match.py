"""Core color-look estimation for Reference Color MVP."""
from __future__ import annotations

import numpy as np
from PIL import Image


def load_rgb(path: str, max_size: int = 512) -> np.ndarray:
    """Load an image as float RGB in the 0..1 range."""
    image = Image.open(path).convert("RGB")
    image.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)
    return np.asarray(image, dtype=np.float32) / 255.0


def srgb_to_linear(x: np.ndarray) -> np.ndarray:
    return np.where(x <= 0.04045, x / 12.92, ((x + 0.055) / 1.055) ** 2.4)


def linear_to_srgb(x: np.ndarray) -> np.ndarray:
    x = np.clip(x, 0.0, 1.0)
    return np.where(x <= 0.0031308, x * 12.92, 1.055 * (x ** (1 / 2.4)) - 0.055)


def luminance(rgb: np.ndarray) -> np.ndarray:
    return rgb[..., 0] * 0.2126 + rgb[..., 1] * 0.7152 + rgb[..., 2] * 0.0722


def robust_stats(rgb: np.ndarray) -> dict:
    """Return robust statistics used to describe a reference look."""
    y = luminance(rgb)
    return {
        "mean_rgb": np.mean(rgb.reshape(-1, 3), axis=0),
        "median_rgb": np.median(rgb.reshape(-1, 3), axis=0),
        "p10": float(np.percentile(y, 10)),
        "p50": float(np.percentile(y, 50)),
        "p90": float(np.percentile(y, 90)),
    }


def make_reference_transform(reference: np.ndarray, strength: float = 1.0):
    """Create a compact global transform approximating the reference's look.

    This is intentionally conservative for the MVP: it matches white balance,
    luminance range, contrast and saturation rather than attempting semantic
    object recognition.
    """
    stats = robust_stats(reference)
    mean = stats["mean_rgb"]
    p10, p50, p90 = stats["p10"], stats["p50"], stats["p90"]

    # Neutral gray anchor and chromatic bias of the reference.
    gray = float(np.mean(mean))
    wb = np.clip(mean / max(gray, 1e-5), 0.65, 1.5)

    # Reference contrast estimate around the median.
    ref_range = max(p90 - p10, 0.05)
    contrast = float(np.clip(ref_range / 0.72, 0.75, 1.35))
    pivot = float(np.clip(p50, 0.25, 0.75))

    def transform(rgb: np.ndarray) -> np.ndarray:
        x = np.asarray(rgb, dtype=np.float32)
        original = x.copy()
        x = np.clip(x * wb, 0.0, 1.0)

        # Contrast around the reference median.
        x = (x - pivot) * contrast + pivot

        # Mild saturation preservation/boost based on reference chroma.
        lum = luminance(x)[..., None]
        chroma = x - lum
        ref_sat = float(np.mean(np.abs(mean - gray)))
        sat = float(np.clip(1.0 + ref_sat * 2.5, 0.85, 1.35))
        x = lum + chroma * sat

        x = np.clip(x, 0.0, 1.0)
        return original * (1.0 - strength) + x * strength

    return transform, stats


def generate_lut(reference_path: str, size: int = 33, strength: float = 1.0):
    reference = load_rgb(reference_path)
    transform, stats = make_reference_transform(reference, strength)
    axis = np.linspace(0.0, 1.0, size, dtype=np.float32)
    lut = np.empty((size, size, size, 3), dtype=np.float32)

    # .cube convention is red outer, green middle, blue inner.
    for r, rv in enumerate(axis):
        for g, gv in enumerate(axis):
            rgb = np.stack(
                [np.full(size, rv), np.full(size, gv), axis], axis=1
            )
            lut[r, g] = transform(rgb)

    return lut, stats
