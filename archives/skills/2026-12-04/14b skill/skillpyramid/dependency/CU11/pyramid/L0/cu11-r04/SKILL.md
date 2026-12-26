---
name: dependency-cu11-cu11-r04
description: |
  Provisional Skill: Font Installation Prerequisites
---

### Provisional Skill: Font Installation Prerequisites

**Observed Rule:**  
Installing the `Font` component (`install_font`) requires prior installation of `Glyph` (`glyph_ready`) and `Runtime` (`runtime_ready`). This is supported by the trajectory where `install_glyph` was executed before `install_font`, and both were present in `available_outputs` when `font_ready` was achieved. The initial `starting_stock` included `runtime_ready`, which was reused.

**Applicability:**  
- **Confirmed Dependencies:**  
  - `Glyph` and `Runtime` are prerequisites for `Font`.  
  - Installing `Font` without these voids the image (not observed here, as dependencies were met).  

- **Unresolved Cases:**  
  - The failure at `install_pdf` suggests a missing prerequisite (e.g., `Layout` or `Export`), but this is untested in this instance.  
  - No evidence confirms whether `Text` (`text_ready`) or other components depend on `Font`.  

**Alternative Explanations Preserved:**  
- The `PDF` installation failure could stem from missing dependencies (e.g., `Layout`, `Raster`) not addressed in this task.  
- The `required_output` was `font_ready`, so installing unrelated components like `PDF` may have been unnecessary and risky.  

**Conclusion:**  
Prioritize installing `Glyph` and `Runtime` before `Font`. Avoid installing components with unverified prerequisites (e.g., `PDF`) unless dependencies are explicitly confirmed.
