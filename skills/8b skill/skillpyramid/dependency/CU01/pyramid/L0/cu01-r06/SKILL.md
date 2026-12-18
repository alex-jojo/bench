---
name: dependency-cu01-cu01-r06
description: |
  Provisional Skill: Dependency Validation for Preview Installation
---

### Provisional Skill: Dependency Validation for Preview Installation  
**Supported Rules:**  
1. **Prerequisite Check:** Installing `preview_ready` requires prior installation of components not explicitly listed in the starting stock or earlier steps (e.g., `layout_ready`, `print_ready`, or `export_ready`).  
2. **Order Sensitivity:** Independent installations (e.g., `font_ready`, `text_ready`) do not fulfill dependencies for `preview_ready`, which failed due to a missing prerequisite.  
3. **Void Risk:** Installing `preview_ready` without its dependencies permanently voids the image, as observed in step 5.  

**Applicability:**  
- Valid for work orders requiring `preview_ready` where starting_stock does not include its dependencies.  
- Applicable when `preview_ready` is installed after components like `layout_ready` or `print_ready` (untested, but inferred from failure).  

**Unresolved Cases:**  
- The exact prerequisite for `preview_ready` is unspecified in the tools, leaving alternative explanations (e.g., `layout_ready` vs. `export_ready`).  
- The failure does not confirm or deny whether `preview_ready` depends on components outside the listed tools (e.g., external libraries).  

**Observations:**  
- Steps 1–4 installed `glyph_ready`, `raster_ready`, `font_ready`, and `text_ready` without voiding the image.  
- Step 5’s failure confirms that `preview_ready` cannot be installed without its prerequisites, but does not identify them.  
- The remaining calls and work units decreased as expected for valid installations, reinforcing that the failure was due to a prerequisite gap, not resource exhaustion.  

**Caveat:** A single failure does not establish a universal rule. `preview_ready` may require specific components (e.g., `layout_ready`) not installed in this case, but this remains untested.
