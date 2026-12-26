---
name: dependency-cu04-cu04-r02
description: |
  Provisional Skill: Export Installation Dependency
---

### Provisional Skill: Export Installation Dependency  
**Supported Rule:**  
Export installation requires the Layout component to be installed first.  

**Observations:**  
- The trajectory shows that installing `export_ready` failed with a `missing_processing_prerequisite` error after installing `glyph_ready`, `screen_ready`, and `runtime_ready` (from starting stock).  
- The failure explicitly rules out installing Export without a prerequisite, but the specific missing component (e.g., Layout, PDF, or others) is not identified in the trajectory.  
- The available outputs at failure included `glyph_ready`, `runtime_ready`, and `screen_ready`, but no evidence of `layout_ready` or other dependencies being installed.  

**Unresolved Cases:**  
- The exact prerequisite for Export is untested. While `layout_ready` is a plausible candidate (as it is a common dependency in workflows), the trajectory does not confirm this.  
- Other components (e.g., `pdf_ready`, `font_ready`, or `text_ready`) might also be required, but the evidence does not address them.  

**Alternative Explanations:**  
- The failure could stem from a missing prerequisite unrelated to Layout (e.g., `pdf_ready` or `print_ready`).  
- The error might be due to a system-wide constraint (e.g., insufficient work units) rather than a missing component, though the trajectory does not indicate resource exhaustion.  

**Applicability:**  
This rule applies only to cases where `layout_ready` is absent when attempting to install `export_ready`. It does not establish an absolute "always" requirement but highlights a critical dependency in this instance.
