# Assets

`primitives/` contains original, editable SVG components for reuse in Figma, Keynote or code. The Swift runtime draws equivalent shapes procedurally and does not need to load these files. These are useful starting points, not screenshots of flattened diagrams.

`device/` contains the photographic laptop clip and screen tracking used by the device demo. `cinematic/` contains the Tesla reference assets. `research/` contains the synthetic teaching table and renderer lineage; `patterns/` contains shared pattern assets. Their provenance files describe the source and status of each group.

[`reference/`](reference/README.md) is the versioned archive of selected original defense figure layers, animation recipes, table geometry, and timing notes. A clone or repository ZIP includes all 21 unique archive files. Three byte-identical assets are shared with `device/` and `research/` instead of duplicated. The archive README maps each historical recipe to its supported scene and explains what can be reused directly. Current renderers do not load the archived scripts.

For a new project, place user-specific photos, logos, screenshots, clips and measured datasets in `my-project/assets/` and record their origins and allowed use in the project asset manifest. Keep clean originals; transformations should produce new derivative files. Prefer a screen slot, vector component or measured dataset over a full-slide screenshot.
