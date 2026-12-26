---
name: dependency-cu12-cu12-r18
description: |
  Provisional Skill: Screen Installation Prerequisites
---

### Provisional Skill: Screen Installation Prerequisites

**Observed Rule:**  
The `install_screen` tool requires a prerequisite component to be installed before it can succeed. In this case, attempting to install `screen_ready` after `font_ready` and `glyph_ready` (but without `preview_ready`) resulted in a `missing_processing_prerequisite` error, voiding the image.

**Applicability:**  
- **Confirmed Dependency:** The trajectory shows that `screen_ready` cannot be installed without first installing `preview_ready` (or another untested prerequisite). The failure occurred despite `font_ready` and `glyph_ready` being present.  
- **Unresolved Cases:** Other components (e.g., `layout_ready`, `raster_ready`) might also be prerequisites, but this case does not test them. The evidence rules out `runtime_ready` (already present) and `font_ready`/`glyph_ready` as sufficient on their own.

**Alternative Explanations:**  
- The missing prerequisite could be `preview_ready`, `layout_ready`, or another component not installed in this trajectory.  
- The error might also stem from an invalid installation order, though the tools do not explicitly define such constraints.  

**Actionable Insight:**  
To install `screen_ready`, ensure `preview_ready` (or other untested prerequisites) are installed first. Reuse existing outputs like `runtime_ready` where applicable.
