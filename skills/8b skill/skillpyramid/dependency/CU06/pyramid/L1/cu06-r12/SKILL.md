---
name: dependency-cu06-cu06-r12
description: |
  Installs Preview after validated Layout prerequisite through shared validation process
---

### Skill: Install Layout Before Preview  
**Supported Rules**:  
- `install_preview` requires `layout_ready` as a prerequisite (untested possibility).  
- `install_layout` must be executed before `install_preview` to avoid "missing_processing_prerequisite" failures.  

**Observations**:  
- The trajectory failed at `install_preview` due to a prerequisite error, despite having `runtime_ready`, `font_ready`, `glyph_ready`, and `text_ready`.  
- The absence of `layout_ready` in `available_outputs` at step 4 confirms the failure was caused by an unmet dependency.  

**Unresolved Cases**:  
- No direct evidence confirms `layout_ready` is a prerequisite for `install_preview`, but its absence aligns with the failure.  
- Alternative dependencies (e.g., `install_raster` or `install_screen`) could also be required, but the evidence does not test these.  

**Applicability**:  
- Apply this rule when `install_preview` is attempted to ensure `layout_ready` is installed first.  
- Verify `available_outputs` before installing `preview_ready` to avoid irreversible failures.  

**Workflow**:  
1. [reuse skill: prerequisite-validation-installation | when: installing preview | provides: prerequisite validation]  
2. Execute `install_preview` only after validated dependency chain  

**Constraints / Guardrails**:  
- Reuse of shared validation ensures no irreversible failures from missing prerequisites  
- Maintains original dependency-specific logic while delegating validation to canonical skill  
- Work unit management follows shared workflow constraints
