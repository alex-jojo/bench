---
name: dependency-cu11-cu11-r05
description: |
  Provisional Skill: Glyph Installation Prerequisite
---

### Provisional Skill: Glyph Installation Prerequisite

**Supported Rule**:  
Installing the `Glyph` component requires the `Runtime` component to be installed first. This is established by the observed sequence:  
1. `install_runtime` was executed before `install_glyph`.  
2. `runtime_ready` was available in `available_outputs` when `install_glyph` succeeded.  
3. Submission after both `runtime_ready` and `glyph_ready` was accepted as valid.  

**Applicability**:  
- If `runtime_ready` is missing, installing `glyph_ready` will fail (as seen in this case).  
- Reuse of `runtime_ready` is required for subsequent steps.  

**Unresolved Cases**:  
- No evidence rules out other dependencies (e.g., `font_ready` or `layout_ready`).  
- Untested possibilities: Could `glyph_ready` be installed independently if `runtime_ready` is already present via a different path?  

**Preserved Alternatives**:  
- The order of independent installations (e.g., `install_runtime` before `install_glyph`) may be reordered if prerequisites are met.  
- No claims about global dependencies beyond this instance.
