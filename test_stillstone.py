"""Reproducible synthetic checks. No film assets, GPU or network needed."""
import json
import tempfile
import unittest
from pathlib import Path

import cv2 as cv
import numpy as np
from dawn import dissolve
from stillstone import Camera, Plate, sequence, stabilize, warp


def camera(x=0, w=128, h=80):
    pose = np.eye(4)
    pose[0, 3] = x
    return Camera(w, h, 100.0, pose)


def synthetic():
    """A plane at Z=10 under a moving camera. One pixel of parallax per frame."""
    rng = np.random.default_rng(1925)
    yy, xx = np.mgrid[:80, :128]
    plates = []
    for k in range(-3, 4):
        world_x = xx + k
        light = 0.25 + 0.18 * np.cos(world_x / 4.0) + 0.25 * (yy > 35)
        clean = np.stack((light, light * .7, light * .85), axis=-1).astype("f")
        noisy = np.clip(clean + rng.normal(0, .023, clean.shape), 0, 1).astype("f")
        plates.append(Plate(k, camera(k / 10), noisy, np.full((80, 128), 10.0, "f")))
        if k == 0:
            reference = clean
    return plates, reference


def benchmark():
    frames, clean = synthetic()
    result = stabilize(frames[3], frames)
    raw = frames[3].color
    mse = lambda x: float(np.mean((clean[:, 6:-6] - x[:, 6:-6]) ** 2))
    a, b = mse(raw), mse(result)
    return {"raw_mse": a, "filtered_mse": b, "reduction_percent": round(100*(1-b/a), 2)}


class Checks(unittest.TestCase):
    def test_dissolve(self):
        a = np.zeros((32, 64, 3), dtype="f")
        b = np.ones_like(a)
        np.testing.assert_array_equal(dissolve(a, b, 0), a)
        np.testing.assert_array_equal(dissolve(a, b, 1), b)
        prev = a
        for i in range(44):
            cur = dissolve(a, b, i/43)
            self.assertTrue((cur >= prev).all())
            prev = cur
        mid = dissolve(a, b, .5)
        self.assertGreater(mid[5, 33, 0], mid[31, 0, 0])

    def test_motion(self):
        self.assertGreater(benchmark()["reduction_percent"], 40)

    def test_camera(self):
        np.testing.assert_allclose(camera().project([0, 0, -10]), [63.5, 39.5])
        np.testing.assert_allclose(camera(0.1).project([0, 1, -10]), [62.5, 29.5])
        with self.assertRaises(ValueError):
            camera().project([0, 0, 2])
        with self.assertRaises(ValueError):
            Camera(128, 80, 100, np.zeros((4, 4)))

    def test_reprojection(self):
        z = np.full((80, 128), 10, "f")
        u, v, dz, ok = warp(camera(), camera(.1), z)
        self.assertFalse(ok[42, 0])
        self.assertTrue(ok[42, 10])
        np.testing.assert_allclose([u[42, 10], v[42, 10], dz[42, 10]], [9, 42, 10], atol=1e-5)

    def test_depth_rejection_and_invalid_sky(self):
        plates, _ = synthetic()
        ref = plates[3]
        for depth in [1.0, 0.0, -2.0, 1e10, np.nan, np.inf]:
            bad = Plate(1, camera(), plates[4].color, np.full_like(ref.depth, depth))
            np.testing.assert_array_equal(stabilize(ref, [bad]), ref.color)
            np.testing.assert_array_equal(stabilize(bad, [ref]), bad.color)

    def test_protect_and_bounds(self):
        plates, _ = synthetic()
        ref = plates[3]
        m = np.zeros_like(ref.depth, bool)
        m[:, 60:64] = True
        out = stabilize(ref, plates, protect=m)
        np.testing.assert_array_equal(out[m], ref.color[m])
        self.assertGreater(float(np.abs(out[~m]-ref.color[~m]).mean()), .001)
        np.testing.assert_array_equal(stabilize(ref, plates, radius=0), ref.color)
        np.testing.assert_array_equal(stabilize(ref, plates + plates), stabilize(ref, plates))

    def test_roundtrip_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            src, dst = root / "raw", root / "filtered"
            src.mkdir()
            rgb = np.arange(24*32*3, dtype="uint16").reshape(24, 32, 3) * 15
            cv.imencode(".tif", rgb)[1].tofile(src / "F0003.tif")
            np.save(src / "Z0003.npy", np.full((24, 32), 4.0, "f"))
            (src / "Z0003.json").write_text(json.dumps({
                "width": 32, "height": 24, "matrix": np.eye(4).tolist(), "fpx": 35
            }), encoding="utf-8")
            sequence(src, dst, 3, 3, 3, .3)
            got = cv.imdecode(np.fromfile(dst / "F0003.tif", "u1"), cv.IMREAD_UNCHANGED)
            np.testing.assert_array_equal(got, rgb)
            with self.assertRaises(FileExistsError):
                sequence(src, dst, 3, 3, 3, .3)
            with self.assertRaises(ValueError):
                sequence(src, src, 3, 3, 3, .3)


if __name__ == "__main__":
    print(json.dumps(benchmark(), indent=2))
    unittest.main()
