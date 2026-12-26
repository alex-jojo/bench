---
name: dependency-cu11-cu11-r15
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that installing components in the sequence `install_runtime`, `install_glyph`, `install_font`, `install_text`, and finally `install_raster` is necessary to achieve `raster_ready`. Observations confirm that each installation step was successful and that submission occurred only after all required outputs were met.  

**Observed Rules:**  
1. **Prerequisite Order:** Components must be installed in a specific sequence (runtime → glyph → font → text → raster) to ensure `raster_ready` is achievable.  
2. **Single-Use Installation:** Installing a component that is already ready (e.g., `runtime_ready`) does not void the image, but installing with missing prerequisites (e.g., `raster` before `text`) would.  
3. **Submission Condition:** Submission is valid only when all required outputs (`raster_ready`) are explicitly present in `available_outputs`.  

**Untested Possibility:**  
Could installing `raster` before `text` (e.g., skipping `text_ready`) still yield `raster_ready`? The trajectory does not test this, as the required output depends on prior components.  

**Ruled-Out Scenario:**  
Installing `raster` without first installing `text` would void the image, as `text_ready` is a prerequisite (implied by the successful sequence).  

**Alternative Explanations:**  
- The order may not be strictly enforced, but the trajectory’s success suggests it is.  
- `raster_ready` might depend on `text_ready` implicitly, even if not explicitly stated in the rules.  

**Supported Action:**  
Install components in the sequence `runtime`, `glyph`, `font`, `text`, then `raster`, followed by `submit_installation` when `raster_ready` is confirmed.
