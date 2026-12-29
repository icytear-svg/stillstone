# Stillstone

**给会移动的镜头，和不会移动的石头。**

Camera-aware temporal filtering, match-cut checks and a registered dissolve for architectural animation. Extracted and generalized from the 160-second Blender short *Light & Stone*.

**观看《光与石》**　[哔哩哔哩](https://www.bilibili.com/video/BV1yY2uzeEq1/)　·　[抖音](https://www.douyin.com/video/7724783769453989161)

[《光与石》制作手记](docs/FILM.zh-CN.md)　·　[参考影像、模型与署名](docs/SOURCES.md)　·　[MIT](LICENSE)

入夜的石塔，单看每一帧都很好。播放起来，釉瓷、叶尖和广场却会跳。我们用相机姿态和每一帧的深度，把同一块石头在相邻画面里的样本找回来。这个小仓库提供三个可以单独复用的部分。

| 工具 | 用途 |
| --- | --- |
| `export_camera.py` + `stillstone.py filter` | 导出 Blender 相机参数，按深度重投影。遮挡、颜色突变和保护区会降低或排除邻帧贡献。 |
| `stillstone.py match` | 在两个镜头中各选一个三维锚点，测量在屏幕上相隔多少像素。 |
| `dawn.dissolve` | 模型和实景风格的三维城市共享摄影机时，让晨光从塔顶向街区扩散。 |

这里发布的是从制作代码提炼的通用版本。移除了圣家堂专用的空间范围、车流轨迹、色彩分级和任务队列。片中定制的树冠、广场处理不能靠一个通用滤镜完全复现。仓库不包含视频、音乐、字体、第三方模型、贴图或平台账号资料。

## Run a reproducible check

Use Python 3.10 or later. The reference run used Python 3.12, NumPy 2.5.1, OpenCV 5.1 and OpenEXR 3.5.5. OpenEXR is only needed for EXR input. The synthetic tests run without Blender or a GPU.

```sh
python -m pip install -r requirements.txt
python test_stillstone.py -v
```

The synthetic test moves a pinhole camera one pixel per frame across a textured plane, adds independent noise with a fixed seed, and compares the centre frame with known clean data. On the reference run the cropped colour MSE went from 0.000530 to 0.000113 (78.69% lower). This measures the error of one synthetic example only.

## Filter one continuous shot

1. Render full-frame, square-pixel, **centred perspective** views. Use horizontal sensor fit, or Auto with landscape frames. Export the unmodified colour and depth at identical resolution, with no crop or post-render geometric warp.
2. Export camera data from the same scene in Blender 4.5. This example writes five JSON files, leaving the project unchanged.
3. Keep one continuous shot per invocation. Use a separate, empty output folder.

```sh
blender -b scene.blend --python-exit-code 1 --python export_camera.py -- plates 101 105
python stillstone.py filter plates filtered 101 105 --radius 2 --depth-tol 0.32
```

| Input per frame | Convention |
| --- | --- |
| `F0101.tif` | 8-bit or 16-bit RGB TIFF, three channels. Internally OpenCV uses BGR. Use the same colour transform for the entire shot. |
| `Z0101.json` | Image width, height, focal length in pixels (`fpx`) and a 4×4 Blender camera-to-world matrix (`matrix`, rows first). |
| `Z0101.exr` or `Z0101.npy` | Positive **optical-axis depth** in scene units. Single-channel float EXR or H×W NumPy array. NPY takes priority. Use zero for unknown regions. |
| `M0101.png` (optional) | Greyscale holdout. Nonzero pixels retain the current frame, useful for moving people, vehicles, water and reflections. |

If a renderer exports ray distance, convert to optical depth by dividing by `sqrt(1+((x-cx)/fpx)^2+((y-cy)/fpx)^2)`. The first pixel centre is (0,0) and `cx=(width-1)/2`. A plane parallel to the sensor should have constant optical depth. Never normalize the Z pass into a display image.

Start with radius 2–3. A larger value can help static surfaces under steady light. The filter keeps up to `2*radius+1` plates in RAM. Depth tolerance uses your scene units. Check silhouettes under motion and reduce tolerance if foreground colours bleed. Avoid passing a cut, a rapidly changing light, defocus or independently moving geometry through a wide window. No finished MP4 is required or accepted.

## Match a cut

```sh
python stillstone.py match plates/Z0101.json 0 0 5 plates/Z0102.json 0 0 5
```

Use one world-space XYZ per side. They can belong to different models. The output reports both projected centres and their Euclidean distance in pixels. In the film we adjusted the camera, re-rendered and checked the bright centres again **after** H.264 encoding. A matched centre alone does not guarantee matched scale or velocity.

## Dissolve two aligned views

```python
from dawn import dissolve
# Each entry of warm and daylight is an aligned float array of shape (H, W, 3) in [0, 1].
for frame in range(44):
    blended = dissolve(warm[frame], daylight[frame], frame / 43)
    # Send each frame to your own colour and output pipeline.
```

The example expects two sequences of 44 arrays. Reuse the same camera projection for each pair. The blend combines an arithmetic and a quadratic mean. This aesthetic choice fits display-referred pictures. It does not align images or infer missing geometry.

## Licence

The software is available under the [MIT licence](LICENSE). Source artworks, datasets and the film have separate terms listed in the [credits](docs/SOURCES.md).
