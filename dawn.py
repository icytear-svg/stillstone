"""The registered model-to-city transition from the short film."""

import numpy as np


def dissolve(warm: np.ndarray, dawn: np.ndarray, t: float,
             origin=(.518, .173), delay=.295) -> np.ndarray:
    """Blend co-registered float [0,1] arrays. t is elapsed/(number_of_frames-1).

    origin is an (x, y) pair in normalized picture coordinates, top left = (0,0).
    delay is the fraction of the transition reserved for spatial offset.
    """
    if not 0 <= t <= 1 or not 0 <= delay < 1:
        raise ValueError("Expected t in [0,1] and delay in [0,1)")
    if warm.shape != dawn.shape or warm.ndim != 3 or warm.shape[2] != 3:
        raise ValueError("Expected two matching H x W x 3 images")
    for img in (warm, dawn):
        if img.dtype.kind != "f" or not np.isfinite(img).all() or img.min() < 0 or img.max() > 1:
            raise ValueError("Use normalized, finite floating point colours")
    if t == 0 or t == 1:
        return (warm if t == 0 else dawn).copy()

    def smooth(x):
        x = np.clip(x, 0, 1)
        return x*x*(3-2*x)

    h, w = warm.shape[:2]
    x = np.linspace(0, 1, w, dtype="f")[None, :] - origin[0]
    y = np.linspace(0, 1, h, dtype="f")[:, None] - origin[1]
    distance = np.hypot(1.30*x, .839*y)
    offset = delay * smooth((distance - .082) / .782)
    alpha = smooth((t - offset) / (1-delay))[:, :, None]
    linear = warm + (dawn - warm) * alpha
    rms = np.sqrt(warm*warm*(1-alpha) + dawn*dawn*alpha)
    return np.clip(.611*linear + .389*rms, 0, 1)
