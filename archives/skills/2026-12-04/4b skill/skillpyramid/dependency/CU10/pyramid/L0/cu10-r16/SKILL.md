---
name: dependency-cu10-cu10-r16
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The required output `raster_ready` must be explicitly installed via the `install_raster` tool. The trajectory's failure was due to an unrelated prerequisite error during `install_pdf`, not the absence of `raster_ready`.  

**Observed Conditions:**  
- `runtime_ready` was pre-installed.  
- `raster_ready` was never installed, despite being the required output.  
- The final step failed because `install_pdf` was voided (not due to `raster_ready` missing).  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `raster_ready` be derived indirectly (e.g., via dependencies not listed in tools)?  
- **Ruled-Out:** `install_pdf` cannot fulfill the `raster_ready` requirement. The failure of `install_pdf` is unrelated to the task's core goal.  

**Alternative Explanations:**  
- The task failed due to a prerequisite error in `install_pdf`, not `raster_ready`'s absence.  
- `raster_ready` must be installed directly, as no tool produces it implicitly.  

**Supported Rule:**  
Install only the missing components explicitly required for `required_output`. Do not rely on indirect or unrelated installations.
