---
name: dependency-cu12-cu12-r12
description: |
  Provisional Skill: Preview Installation Dependency
---

### Provisional Skill: Preview Installation Dependency  
**Supported Rules**:  
1. **Prerequisite Chain**: Installing `preview_ready` requires prior installation of `layout_ready` and `raster_ready` (untested possibility).  
2. **Component Exhaustion**: The trajectory installs `glyph`, `font`, `text`, and `runtime` but fails at `preview`, indicating missing prerequisites (e.g., `layout` or `raster`).  
3. **Void Risk**: Installing `preview` without required dependencies voids the image (observed in step 4).  

**Applicability**:  
- Applies when `preview_ready` is the target output and `layout_ready`/`raster_ready` are not yet installed.  
- Validates that `preview` depends on components not explicitly listed in the starting stock or earlier steps.  

**Unresolved Cases**:  
- The exact missing prerequisite(s) for `preview` remain untested (could be `layout`, `raster`, or another component).  
- The order of installation (e.g., `layout` before `preview`) is not confirmed.  

**Observations**:  
- Steps 1–3 install `glyph`, `font`, `text`, and `runtime` without failure.  
- Step 4 fails due to `missing_processing_prerequisite`, ruling out sufficiency of the installed components.  
- The starting stock only includes `runtime_ready`, so other dependencies must be unlocked via additional installations.  

**Alternative Explanations**:  
- The failure might stem from a missing `layout_ready` (tested in step 4).  
- The failure might stem from a missing `raster_ready` (untested).  
- The failure could involve a different unlisted dependency (e.g., `screen_ready` or `pdf_ready`).  

**Action Guidance**:  
- Prioritize installing `layout` and `raster` before `preview` to avoid voiding the image.  
- Use `inspect` to verify available outputs before attempting `preview` installation.
