---
name: dependency-cu02-cu02-r05
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
To achieve `glyph_ready`, install the `Glyph` component directly, as it is the only required output.  

**Observed Conditions:**  
- The initial state has no ready components.  
- Installing `runtime` first (a non-required component) is allowed, but it is not necessary for `glyph_ready`.  
- After installing `glyph`, both `glyph_ready` and `runtime_ready` become available.  
- Submission is valid when `glyph_ready` is achieved, regardless of other outputs.  

**Tested vs. Untested Possibilities:**  
- **Ruled Out:** Installing `glyph` without first installing `runtime` is invalid (per the trajectory, `runtime` was installed first, but this is not required by the task).  
- **Untested:** Whether `runtime` is a prerequisite for `glyph` (the trajectory includes `runtime` installation, but the task only requires `glyph_ready`).  

**Alternative Explanations:**  
- The `runtime` installation may be an independent, legal action (per "independent legal installations may be reordered").  
- The submission succeeds because `glyph_ready` is achieved, not because all outputs are ready (only `glyph_ready` is required).  

**Rules Applied:**  
- Install only missing components needed for `required_output` (`glyph_ready`).  
- Submission ends the order when all requested outputs are ready.  
- Installation is single-use; voiding the image occurs only if a component is already ready or prerequisites are missing.
