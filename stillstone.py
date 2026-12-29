"""Depth-aware temporal reconstruction for static CG sets.

The camera may move. A plate consists of float32 BGR in [0, 1], optical
depth (positive along the local -Z axis), and a Blender camera-to-world
matrix. Invalid depth is never used as an observation. See README.md.
"""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import cv2 as cv
import numpy as np


@dataclass(frozen=True)
class Camera:
    width: int
    height: int
    fpx: float
    matrix: np.ndarray

    def __post_init__(self):
        if not 1 <= self.width < 32767 or not 1 <= self.height < 32767:
            raise ValueError("Invalid frame dimensions for cv.remap")
        if not np.isfinite(self.fpx) or self.fpx <= 0:
            raise ValueError("Focal length in pixels must be positive")
        pose = np.asarray(self.matrix, dtype=np.float64)
        if pose.shape != (4, 4) or not np.isfinite(pose).all():
            raise ValueError("Expected a finite 4x4 camera-to-world transform")
        if not np.allclose(pose[3], [0, 0, 0, 1]):
            raise ValueError("Expected an affine camera transform")
        if not np.allclose(pose[:3, :3].T @ pose[:3, :3], np.eye(3), atol=1e-5):
            raise ValueError("Remove scale or shear from the camera pose")
        if np.linalg.det(pose[:3, :3]) < 0:
            raise ValueError("The camera pose must preserve handedness")
        object.__setattr__(self, "matrix", pose)

    @classmethod
    def from_json(cls, path: Path) -> Camera:
        meta = json.loads(path.read_text(encoding="utf-8-sig"))
        return cls(int(meta["width"]), int(meta["height"]), float(meta["fpx"]),
                   np.asarray(meta["matrix"], dtype=float))

    def to_world(self) -> np.ndarray:
        """Map [u*z, v*z, z, 1] to world space. Pixel centres start at (0, 0)."""
        cx, cy = (self.width - 1) * 0.5, (self.height - 1) * 0.5
        intrinsic = np.array([[self.fpx, 0, -cx], [0, -self.fpx, -cy], [0, 0, -1.]])
        pose = self.matrix.copy()
        pose[:3, :3] = self.matrix[:3, :3] @ np.linalg.inv(intrinsic)
        return pose

    def project(self, xyz) -> np.ndarray:
        """Pixel centre coordinates for a single world-space landmark."""
        q = np.asarray(xyz, dtype=float)
        if q.shape != (3,) or not np.all(np.isfinite(q)):
            raise ValueError("Pass a finite XYZ point")
        v = np.linalg.solve(self.to_world(), np.r_[q, 1.0])
        if v[2] <= 0:
            raise ValueError("Landmark is behind the camera")
        return v[:2] / v[2]


@dataclass(frozen=True)
class Plate:
    index: int
    camera: Camera
    color: np.ndarray
    depth: np.ndarray

    def __post_init__(self):
        shape = (self.camera.height, self.camera.width)
        if self.color.shape != (*shape, 3) or self.depth.shape != shape:
            raise ValueError("Colour, depth, and camera dimensions disagree")
        if self.color.dtype != np.float32 or self.depth.dtype != np.float32:
            raise ValueError("Use float32 for both colour and depth")
        if not np.isfinite(self.color).all() or self.color.min() < 0 or self.color.max() > 1:
            raise ValueError("Expected finite colour in [0,1]")


def warp(target: Camera, other: Camera, depth: np.ndarray):
    """Project a target depth pass onto another view of the same set."""
    if depth.shape != (target.height, target.width):
        raise ValueError("Incorrect depth dimensions")
    m = np.linalg.solve(other.to_world(), target.to_world()).astype("f")
    x = np.arange(target.width, dtype="f")[None, :]
    y = np.arange(target.height, dtype="f")[:, None]
    ok = np.isfinite(depth) & (depth > 1e-6) & (depth < 1e9)
    z = np.where(ok, depth, np.float32(1.0)).astype("f")

    def row(i):
        return (m[i, 0] * x + m[i, 1] * y + m[i, 2]) * z + m[i, 3]

    dz = row(2)
    denom = np.maximum(1e-6, dz)
    u, v = row(0) / denom, row(1) / denom
    ok &= (dz > 1e-6) & (u >= 0) & (u <= other.width - 1)
    ok &= (v >= 0) & (v <= other.height - 1)
    return np.where(ok, u, -1).astype("f"), np.where(ok, v, -1).astype("f"), dz, ok


def stabilize(target: Plate, neighbors: Iterable[Plate], *, radius: int = 3,
              depth_tol: float = 0.32, protect: np.ndarray | None = None) -> np.ndarray:
    """Return a new BGR array. True pixels of protect retain their exact input."""
    if radius < 0 or depth_tol <= 0 or not np.isfinite(depth_tol):
        raise ValueError("Use a nonnegative radius and positive depth tolerance")
    if protect is not None and protect.shape != target.depth.shape:
        raise ValueError("Incorrect mask dimensions")
    ref = target.color
    lo = cv.erode(ref, np.ones((3, 3), "u1")) - 0.012
    hi = cv.dilate(ref, np.ones((3, 3), "u1")) + 0.012
    total = ref.copy()
    divisor = np.ones_like(target.depth)
    seen = {target.index}
    for frame in neighbors:
        dt = abs(frame.index - target.index)
        if dt > radius or frame.index in seen:
            continue
        seen.add(frame.index)
        u, v, dz, ok = warp(target.camera, frame.camera, target.depth)
        sample = cv.remap(frame.depth, u, v, cv.INTER_NEAREST, borderValue=0)
        ok &= np.isfinite(sample) & (sample > 1e-6) & (sample < 1e9)
        # Occluded samples must have zero weight, even if their colour looks plausible.
        dist = np.where(ok, np.abs(dz - sample), 0.0)
        scale = depth_tol + 0.0047 * np.maximum(dz, 0.0)
        ok &= dist <= 3 * scale
        w = np.where(ok, 1 / (1 + (dist / scale) ** 2), 0.0)
        col = cv.remap(frame.color, u, v, cv.INTER_CUBIC, borderMode=cv.BORDER_REPLICATE)
        diff = col - ref
        lum = cv.cvtColor(diff, cv.COLOR_BGR2GRAY)
        chroma = np.maximum(np.abs(diff[:, :, 0] - lum), np.abs(diff[:, :, 2] - lum))
        change = (lum / 0.105) ** 2 + (chroma / 0.07) ** 2
        w /= 1 + change * change
        w /= 1 + cv.GaussianBlur(np.abs(lum), (0, 0), 1.57) ** 2 / 0.0035
        # Wider night windows use the tapered kernel from the flight sequence.
        if radius >= 7:
            w *= 0.5 + 0.5 * np.cos(np.pi * dt / (radius + 1))
        else:
            w *= 0.896 * np.exp(-0.5 * (dt / max(1.0, 0.69 * radius)) ** 2)
        total += w[:, :, None] * np.clip(col, lo, hi)
        divisor += w
    out = np.clip(total / divisor[:, :, None], 0.0, 1.0)
    if protect is not None:
        out[protect.astype(bool)] = ref[protect.astype(bool)]
    return out


def read_depth(base: Path) -> np.ndarray:
    if base.with_suffix(".npy").exists():
        return np.load(base.with_suffix(".npy"), allow_pickle=False).astype("f")
    import OpenEXR
    with OpenEXR.File(str(base.with_suffix(".exr")), separate_channels=True) as exr:
        layers = exr.channels()
        z = next((k for k in layers if k in ("Z", "Depth") or k.endswith(".Depth.Z")), None)
        if z is None and len(layers) == 1:
            z = next(iter(layers))
        if z is None:
            raise ValueError("Give the camera depth pass a Z channel or use a single-channel EXR")
        return layers[z].pixels.astype("f", copy=True)


def read_image(path: Path) -> np.ndarray:
    im = cv.imdecode(np.fromfile(path, np.uint8), cv.IMREAD_UNCHANGED)
    if im is None or im.dtype not in (np.uint8, np.uint16):
        raise ValueError(f"Unreadable integer image: {path}")
    return im


def load_plate(folder: Path, i: int) -> Plate:
    base = folder / f"Z{i:04}"
    camera = Camera.from_json(base.with_suffix(".json"))
    image = read_image(folder / f"F{i:04}.tif")
    return Plate(i, camera, image.astype("f") / float(np.iinfo(image.dtype).max), read_depth(base))


def sequence(src: Path, dst: Path, start: int, stop: int, radius: int, tolerance: float):
    if start < 0 or stop < start or radius < 0 or not np.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("Check the shot bounds, radius and depth tolerance")
    if src.resolve() == dst.resolve():
        raise ValueError("Keep source and destination separate")
    dst.mkdir(exist_ok=True, parents=True)
    cache: dict[int, Plate] = {}
    for i in range(start, stop + 1):
        a, b = max(start, i - radius), min(stop, i + radius)
        for j in list(cache):
            if j < a or j > b:
                del cache[j]
        for j in range(a, b + 1):
            if j not in cache:
                cache[j] = load_plate(src, j)
        mask = src / f"M{i:04}.png"
        out = stabilize(cache[i], cache.values(), radius=radius, depth_tol=tolerance,
                        protect=read_image(mask) if mask.exists() else None)
        data = np.rint(65535 * out).astype(np.uint16)
        success, buf = cv.imencode(".tif", data)
        if not success:
            raise OSError("Failed to encode output TIFF")
        with (dst / f"F{i:04}.tif").open("xb") as f:
            f.write(buf.tobytes())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    run = sub.add_parser("filter", help="process one shot, both frame indices inclusive")
    run.add_argument("source", type=Path)
    run.add_argument("output", type=Path)
    run.add_argument("start", type=int)
    run.add_argument("stop", type=int)
    run.add_argument("--radius", type=int, default=3)
    run.add_argument("--depth-tol", type=float, default=.32)
    match = sub.add_parser("match", help="measure screen error between two world-space anchors")
    for side in ("a", "b"):
        match.add_argument("camera_" + side, type=Path)
        match.add_argument("point_" + side, nargs=3, type=float)
    args = parser.parse_args()
    if args.cmd == "filter":
        sequence(args.source, args.output, args.start, args.stop, args.radius, args.depth_tol)
    else:
        a, b = Camera.from_json(args.camera_a), Camera.from_json(args.camera_b)
        if (a.width, a.height) != (b.width, b.height):
            raise ValueError("For this check both shots must use the same resolution")
        pa, pb = a.project(args.point_a), b.project(args.point_b)
        print(json.dumps({"a_px": pa.tolist(), "b_px": pb.tolist(),
                          "delta_px": float(np.linalg.norm(pa - pb))}, indent=2))


if __name__ == "__main__":
    main()
