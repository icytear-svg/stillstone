"""Run with Blender 4.5 in background mode. Only export camera JSON files."""
import argparse
import json
import sys
from pathlib import Path

import bpy


def export(scene, out, first, last):
    render = scene.render
    w, h = render.resolution_x, render.resolution_y
    if render.resolution_percentage != 100 or render.use_border:
        raise ValueError("Use full-frame output at 100% resolution")
    if render.pixel_aspect_x != render.pixel_aspect_y:
        raise ValueError("Expected square pixels")
    if first < 0 or first > last:
        raise ValueError("Check frame range")
    out.mkdir(parents=True, exist_ok=True)
    paths = [out / f"Z{i:04}.json" for i in range(first, last + 1)]
    if any(path.exists() for path in paths):
        raise FileExistsError("Use a new folder or a different range")
    old = scene.frame_current
    subframe = scene.frame_subframe
    try:
        for frame, path in enumerate(paths, start=first):
            scene.frame_set(frame)
            if not scene.camera:
                raise ValueError(f"No active camera at {frame}")
            cam = scene.camera.evaluated_get(bpy.context.evaluated_depsgraph_get())
            lens = cam.data
            if lens.type != "PERSP" or abs(lens.shift_x) + abs(lens.shift_y) > 1e-7:
                raise ValueError("Use a perspective camera without lens shift")
            if lens.sensor_fit != "HORIZONTAL" and not (lens.sensor_fit == "AUTO" and w >= h):
                raise ValueError("Use a horizontally fitted camera")
            pose = cam.matrix_world.normalized()
            if pose.to_3x3().determinant() < .99999:
                raise ValueError("Remove scale, shear or reflection in the camera rig")
            meta = dict(frame=frame, width=w, height=h, fpx=w * lens.lens / lens.sensor_width,
                        matrix=[list(row) for row in pose])
            with path.open("x", encoding="utf-8") as stream:
                json.dump(meta, stream, allow_nan=False)
    finally:
        scene.frame_set(old, subframe=subframe)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("first", type=int)
    parser.add_argument("last", type=int)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    export(bpy.context.scene, args.folder, args.first, args.last)
    print(f"Exported {args.last - args.first + 1} camera poses")
