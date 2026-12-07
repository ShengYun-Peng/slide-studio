# Original materials and animation recipes

This versioned pack preserves **21 unique files** from the defense workflow: nine animation source snapshots, six framework image layers, a dark table image and its geometry, timing notes, and three documentation/provenance files. A fresh Git clone or repository ZIP includes them. The original defense folder and previous chats are not required to use the supported studio.

## Choose the right starting point

**To make an animation, use the current scene through `studio.py render`.** These maintained renderers and their input assets are bundled. Use the original recipes to study a particular production technique, then adapt the current scene's JSON or renderer for your topic. A historical `.swift.txt` or `.py.txt` snapshot is not a standalone runnable template.

| Original recipe | Supported scene | Technique to study |
|---|---|---|
| [Device story](recipes/device-story.swift.txt) | [device-story](../../scenes/device-story/USAGE.md) | Track a photographic screen plane and composite the UI during opening/closing. |
| [Framework to portfolio](recipes/framework-to-portfolio.swift.txt) | [framework-to-portfolio](../../scenes/framework-to-portfolio/USAGE.md) | Rotate connected layers together, then reorganize them into a publication overview. |
| [Branch and merge](recipes/branch-and-merge.swift.txt) | [branch-and-merge](../../scenes/branch-and-merge/USAGE.md) | Branch into tasks, recognize cell crops, and assemble a complete output. |
| [Two-step training](recipes/masked-token-training.swift.txt) | [learn-visual-vocabulary](../../scenes/learn-visual-vocabulary/USAGE.md), [masked-token-training](../../scenes/masked-token-training/USAGE.md) | Build the visual vocabulary, then predict masked targets. |
| [Surface build](recipes/surface-build.swift.txt) | [surface-build](../../scenes/surface-build/USAGE.md) | Build a true 3D mesh using a rising horizontal plane. |
| [Surface trajectories](recipes/surface-trajectories.swift.txt) | [surface-trajectories](../../scenes/surface-trajectories/USAGE.md) | Move checkpoints along a landscape and time their annotations. |
| [Text and score](recipes/text-and-score.swift.txt) | [text-and-score](../../scenes/text-and-score/USAGE.md) | Drive the text reveal and score curve from the same timeline. |
| [Video budget](recipes/video-budget.swift.txt) | [video-budget](../../scenes/video-budget/USAGE.md) | Show sampled frames, token packets, model activity, and cost. |
| [Light reveal](recipes/light-reveal.py.txt) | [cinematic-title-reveal](../../scenes/cinematic-title-reveal/USAGE.md) | Trace crisp letter edges with a moving rim light. The current renderer also supports the Tesla variant. |

From the repository root:

```sh
python3 studio.py doctor
python3 studio.py catalog
python3 studio.py render --scene framework-to-portfolio --output my-project/build/framework --preview-only
python3 studio.py render --scene framework-to-portfolio --output my-project/build/framework
```

Use the selected scene's `USAGE.md` and canonical `scene.json` to adapt content and timing. The catalog selects the appropriate renderer; do not assume every scene runs through `runtime/swift/main.swift`. See [Start here](../../START_HERE.md) for setup and native Keynote assembly.

## Raw material locations

- `framework/`: original transparent center, connected legs, labels, and three outer-ring icons. These are high-resolution raster layers, not editable vector originals.
- `table/`: the original dark table image and cell geometry. The shared light table is [assets/research/toy-table.png](../research/toy-table.png).
- `laptop-hardware/`: [compositing notes](laptop-hardware/README.md) and original timing notes. The shared [Apple source clip](../device/apple-pv-open-large-2x.mp4) and [screen tracking](../device/screen-tracking.json) live under `assets/device/`.
- `recipes/`: original Swift/Python source snapshots for study. Personal filesystem prefixes were replaced by symbolic archive labels where needed.
- [provenance.json](provenance.json): origins, byte counts, SHA-256 hashes, recipe-to-scene routes, and canonical locations. Paths are relative to the repository root. `source_archive_label` and `legacy_path` identify history; they are not files an agent needs to find on the new computer.

The three shared assets are byte-identical to the old archive copies. Keeping one canonical copy preserves their content without duplicating the files in Git.

## What the snapshots do not promise

The original scripts encode paper-specific geometry and surrounding exports that are not all in this selected pack. Examples include the original desktop/icon rasters, mission/header exports, trajectory overlays, text-score timing and raster layers, and the old title mask and logo PDF. The old light-reveal script also used additional Python libraries. Do not install those old dependencies or recover old paths just to run the studio: use the mapped current renderer, which supplies the supported self-contained workflow. Preserve the original snapshots when adapting a new animation; put your changes and assets under `my-project`.

A reconstructed basin or synthetic table is an illustration, not recovered measured data. Keep that distinction when adapting these materials. Asset origin and rights information remain in the provenance records and [LICENSE_STATUS.md](../../LICENSE_STATUS.md); adding a file to Git does not change those records.

## Check the downloaded pack

This check uses only Python's standard library and also works on a downloaded ZIP without Git metadata:

```sh
python3 -m unittest discover -s tests -p test_reference_pack.py -v
```

It verifies the recorded packaged-file hashes and sizes, resolves the shared asset paths, and checks that each archived recipe points to an available current scene and renderer. Generated output, caches, and private project inputs are not part of this shared library backup; see [Start here](../../START_HERE.md).
