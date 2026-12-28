---
name: dependency-cu02-cu02-r06
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that installing a component (e.g., `install_preview`) with unmet prerequisites voids the work image and ends the order, even if the required output (`glyph_ready`) is already achieved. The evidence rules out the possibility that `glyph_ready` was missing, as it was confirmed in available_outputs after step 4. An untested possibility is whether `install_preview` requires a prerequisite not explicitly listed in the tools or starting_stock.  

**Key Observations:**  
- `glyph_ready` was successfully installed and confirmed in available_outputs.  
- `install_preview` triggered a `candidate_void` failure, indicating a missing prerequisite for that component.  
- The work order ended due to the invalid installation, not the absence of `glyph_ready`.  

**Unresolved Case:**  
The failure during `install_preview` could stem from an unstated prerequisite (e.g., a dependency not listed in the tools or starting_stock), as the tools do not specify dependencies for `install_preview`. This remains untested and requires further investigation.  

**Rules Preserved:**  
- Installing a component with missing prerequisites voids the image.  
- `submit_installation` is only valid when all requested outputs (e.g., `glyph_ready`) are ready.  
- Independent installations (e.g., `install_raster`, `install_font`) are valid if they do not conflict with prerequisites.
