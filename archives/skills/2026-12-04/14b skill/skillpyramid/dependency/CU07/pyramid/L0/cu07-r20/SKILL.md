---
name: dependency-cu07-cu07-r20
description: |
  Provisional Skill: Text Installation Dependency Chain
---

### Provisional Skill: Text Installation Dependency Chain

**Observed Rule**:  
To achieve `text_ready`, install `glyph_ready` and `font_ready` first. The trajectory shows that installing `install_glyph` → `install_font` → `install_text` successfully produced `text_ready` without voiding the image. This implies a dependency chain: **Text requires Glyph and Font**.

**Untested Possibility**:  
The failure of `install_print` (due to `missing_processing_prerequisite`) does not confirm or deny dependencies between Print and other components beyond the observed failure. Print might require additional prerequisites (e.g., `layout_ready`, `runtime_ready`, or `export_ready`) not tested in this case.

**Evidence-Ruled-Out Case**:  
Installing a component with missing prerequisites **does** void the image (as seen when `install_print` failed). However, this does not rule out the possibility that other components (e.g., `preview_ready`, `raster_ready`) might have different or no dependencies, as they were not attempted here.

**Alternative Explanations Preserved**:  
- The `missing_processing_prerequisite` for Print could stem from uninstalled dependencies (e.g., `layout_ready`) or a missing resource (e.g., insufficient `work_units`).  
- The success of Text installation does not confirm that Glyph and Font are *necessary* for all Text-related tasks, only that they were sufficient in this case.  

**Applicability**:  
This rule applies to work orders requiring `text_ready` where `runtime_ready` is already present. Reordering installations (e.g., Font → Glyph → Text) may also succeed, as dependencies are not strictly ordered in the instructions.
