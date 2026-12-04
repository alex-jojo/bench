---
name: dependency-cu06-cu06-r03
description: |
  Provisional Skill: Font Installation Dependency Chain
---

### Provisional Skill: Font Installation Dependency Chain

**Observed Rule:**  
To achieve `font_ready`, the components `runtime_ready` and `glyph_ready` must be installed first, in sequence. This was inferred from the successful trajectory where `install_runtime` → `install_glyph` → `install_font` completed the task without voiding the image.

**Applicability:**  
This sequence applies when the starting image has no pre-existing components and the target is `font_ready`. The steps reused outputs (`runtime_ready`, `glyph_ready`) as prerequisites for subsequent installations.

**Unresolved Cases:**  
- **Untested Possibility:** Could `font_ready` be achieved by installing only `runtime_ready` (skipping `glyph_ready`)? The evidence does not rule this out.  
- **Ruled-Out Possibility:** Installing `font_ready` directly without first installing `runtime_ready` and `glyph_ready` would void the image (as seen in this case, where prior steps were required).  

**Alternative Explanations Preserved:**  
Dependencies may vary across instances (e.g., `glyph_ready` might not always be required). This rule is provisional and scoped to the observed trajectory.
