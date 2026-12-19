"""
AgroSense AI - Pre-Inference Image Quality & Physical Feasibility Engine
Validates image resolution, blur, luminance, corruption, and botanical characteristics.
"""

import io
import os
from typing import Tuple, Optional, Dict, Any
from PIL import Image, ImageOps
import numpy as np

class ImageQualityChecker:
    MIN_DIMENSION = 100
    MIN_AREA = 15000
    DARKNESS_THRESHOLD = 25.0
    BRIGHTNESS_THRESHOLD = 235.0
    BLUR_VARIANCE_THRESHOLD = 14.0
    VARIANCE_BLANK_THRESHOLD = 9.0

    @classmethod
    def inspect_quality(cls, file_bytes: bytes, filename: str = "") -> Tuple[bool, Optional[str], Dict[str, Any]]:
        """
        Runs comprehensive image sanity checks.
        Returns: (is_valid, error_reason_if_any, metrics_dict)
        """
        if not file_bytes or len(file_bytes) == 0:
            return False, "Empty or corrupted file uploaded. Please provide a valid plant photograph.", {}

        # 1. Format & PIL Open Check
        try:
            with Image.open(io.BytesIO(file_bytes)) as raw_img:
                img = ImageOps.exif_transpose(raw_img).convert("RGB")
                w, h = img.size
        except Exception as e:
            return False, f"Unsupported or corrupt image format ({e}). Please upload a clear JPEG, PNG, or WEBP photo.", {}

        # 2. Resolution Dimension Check
        if w < cls.MIN_DIMENSION or h < cls.MIN_DIMENSION or (w * h) < cls.MIN_AREA:
            return (
                False,
                f"Image resolution ({w}x{h} px) is too low for reliable foliar diagnosis. Minimum dimension is {cls.MIN_DIMENSION}x{cls.MIN_DIMENSION} pixels.",
                {"width": w, "height": h}
            )

        # 3. Spectral & Luminance Calculations
        thumb = img.resize((64, 64), Image.Resampling.BILINEAR)
        arr = np.array(thumb, dtype=np.float32)
        gray = 0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]
        
        mean_luminance = float(np.mean(gray))
        color_std = float(np.std(arr))

        # Check extreme darkness (underexposure / pitch black)
        if mean_luminance < cls.DARKNESS_THRESHOLD:
            return (
                False,
                f"Image is severely underexposed (luminance: {mean_luminance:.1f}/255). Please capture the specimen under adequate daylight.",
                {"mean_luminance": round(mean_luminance, 1), "width": w, "height": h}
            )

        # Check extreme brightness (overexposure / washed out)
        if mean_luminance > cls.BRIGHTNESS_THRESHOLD:
            return (
                False,
                f"Image is severely overexposed or washed out (luminance: {mean_luminance:.1f}/255). Avoid direct camera flash glare on leaves.",
                {"mean_luminance": round(mean_luminance, 1), "width": w, "height": h}
            )

        # Check blank / featureless background (e.g. solid white wall or plain sheet)
        if color_std < cls.VARIANCE_BLANK_THRESHOLD:
            return (
                False,
                "Image appears completely blank or devoid of plant features. Please photograph an active leaf, fruit, or plant canopy.",
                {"color_variance": round(color_std, 1)}
            )

        # 4. Discrete Blur / High-Frequency Gradient Check (Sobel Approximation)
        gx = np.diff(gray, axis=1)
        gy = np.diff(gray, axis=0)
        blur_score = float(np.var(gx) + np.var(gy))

        if blur_score < cls.BLUR_VARIANCE_THRESHOLD:
            return (
                False,
                f"Image is excessively blurry (sharpness index: {blur_score:.1f}). Hold camera steady and refocus on the leaf or lesion.",
                {"sharpness_index": round(blur_score, 1), "width": w, "height": h}
            )

        # 5. Plant Physical Color Signatures
        avg_r = float(np.mean(arr[:, :, 0]))
        avg_g = float(np.mean(arr[:, :, 1]))
        avg_b = float(np.mean(arr[:, :, 2]))
        chlorophyll_index = avg_g / max(1.0, (avg_r + avg_b) / 2.0)
        
        metrics = {
            "width": w,
            "height": h,
            "mean_luminance": round(mean_luminance, 1),
            "sharpness_index": round(blur_score, 1),
            "chlorophyll_index": round(chlorophyll_index, 2),
            "color_std": round(color_std, 1),
            "is_valid": True
        }

        return True, None, metrics

quality_checker = ImageQualityChecker()
