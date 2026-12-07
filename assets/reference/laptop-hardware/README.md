# Original laptop source material

The actual Apple product-animation source and measured screen geometry are shared with the maintained renderer:

- [Source movie](../../device/apple-pv-open-large-2x.mp4)
- [Screen tracking](../../device/screen-tracking.json)
- [Source URL and provenance](../../device/provenance.json)

These are byte-identical to the old copies in this archive. Use the canonical paths above, which are included in a Git clone or repository ZIP. The footage's recorded rights status is unchanged.

The original compositing method decoded the movie at requested source times, removed/replaced the screen area, and mapped a generated desktop image onto a tracked four-corner screen plane. It used CoreImage perspective transforms and a fixed hinge, with smoothly interpolated corner positions to prevent jitter. Later revisions reused the same screen registration during closing/reopening. The source was 30 fps; simply repeating those frames at 60 fps would not make the device motion smoother, so the original renderer interpolated the registered lid pose around the handoff.

[original-timing-reference.json](original-timing-reference.json) is historical documentation; the original renderer did not consume that timing file. The maintained [scene.json](../../../scenes/device-story/scene.json) is authoritative for current rendering.

The current [device-story](../../../scenes/device-story/USAGE.md) demo uses the packaged photographic hardware and tracking data. Run it through `studio.py render --scene device-story` from the repository root. Its maintained implementation is [runtime/renderers/device-story.swift](../../../runtime/renderers/device-story.swift). Consult the [historical recipe](../recipes/device-story.swift.txt) for the original compositing technique, but do not execute it as a replacement: its surrounding desktop and icon exports were not bundled.
