---
name: dependency-cu02-cu02-r15
description: |
  Provisional Skill: Raster Installation Dependency with Runtime Prerequisite
---

### Provisional Skill: Raster Installation Dependency with Runtime Prerequisite

**Observed Rule:**  
Installing `raster_ready` requires prior installation of `glyph_ready` and the foundational `runtime_ready`. The trajectory shows these components were installed sequentially before `raster_ready`, and submission succeeded only after all three were present. This suggests a dependency chain: **[reuse skill: runtime-installation-prerequisite | when: before installing raster_ready | provides: runtime_ready] → `glyph_ready` → `raster_ready`**.

**Applicability:**  
This sequence may be necessary if `raster_ready` depends on runtime and glyph processing pipelines. While `runtime_ready` is now abstracted as a shared prerequisite, `glyph_ready` remains a specific dependency for this skill.

**Unresolved Cases:**  
- **Untested Possibility:** Could `raster_ready` be installed directly without prior `glyph_ready`? The evidence does not rule this out.  
- **Evidence-Ruled-Out Case:** Installing `raster_ready` before `runtime_ready` would fail, as the initial state had no ready components, and the trajectory succeeded only after `runtime_ready` was installed first via the shared prerequisite.  

**Preserved Alternatives:**  
- `glyph_ready` could be unrelated to `raster_ready` but coincidentally installed in this case.  
- The order of `runtime_ready` and `glyph_ready` might be interchangeable if both are required.  

**Action Guidance:**  
When targeting `raster_ready`, first reuse the `runtime-installation-prerequisite` skill to ensure `runtime_ready` is available. If `glyph_ready` is missing, install it next. However, verify dependencies explicitly if multiple trajectories are available.

## Workflow
1. [reuse skill: runtime-installation-prerequisite | when: before installing raster_ready | provides: runtime_ready]
2. If `glyph_ready` is not available, install it via its specific installation process.
3. Execute installation for `raster_ready` once both `runtime_ready` and `glyph_ready` are present.

## Verification
- Confirm `runtime_ready` is available via reuse reference.
- Ensure `glyph_ready` is present before attempting `raster_ready` installation.
- Verify `raster_ready` is available in the current image after completion.
