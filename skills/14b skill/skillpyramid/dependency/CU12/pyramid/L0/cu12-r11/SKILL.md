---
name: dependency-cu12-cu12-r11
description: |
  Provisional Skill: Preview Installation Dependency Chain
---

### Provisional Skill: Preview Installation Dependency Chain

**Supported Rules:**
- To achieve `preview_ready`, installing `runtime_ready` must precede `preview_ready` installation (observed in step 1 → step 7).
- `glyph_ready`, `font_ready`, `text_ready`, `raster_ready`, and `screen_ready` are non-conflicting prerequisites that can be installed in parallel or sequentially before `preview_ready` (observed in steps 2–6 → step 7).

**Applicability:**
- This sequence assumes no hidden dependencies beyond those explicitly tested here. The order of installing `glyph`, `font`, `text`, `raster`, and `screen` appears flexible, as their installation did not trigger failures.

**Unresolved Cases:**
- **Untested Possibility:** Could `preview_ready` be installed without all of `glyph`, `font`, `text`, `raster`, or `screen`? The evidence does not rule this out.
- **Evidence-Ruled-Out Case:** Installing `preview_ready` without first installing `runtime_ready` would fail (per step 1’s necessity for `runtime_ready`).

**Preserved Alternatives:**
- Other dependency orders (e.g., `install_screen` before `install_raster`) may work, as the trajectory shows independent legal installations can be reordered.
