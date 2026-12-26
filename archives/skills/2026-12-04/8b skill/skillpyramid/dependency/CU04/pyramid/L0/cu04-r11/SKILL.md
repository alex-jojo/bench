---
name: dependency-cu04-cu04-r11
description: |
  Skill: Sequential Component Installation for Preview Readiness
---

### Skill: Sequential Component Installation for Preview Readiness  
**Supported Rules**:  
1. **Dependency Order**: Install components in a sequence that ensures prerequisites are met before installing the target component (e.g., `runtime`, `glyph`, `screen`, then `preview`).  
2. **Resource Management**: Use remaining work units efficiently, as each installation attempt costs one unit.  
3. **Submission Condition**: Submit only when all required outputs (e.g., `preview_ready`) are explicitly listed in `available_outputs`.  

**Applicability**:  
- Valid for work orders requiring a specific output (e.g., `preview_ready`) with no pre-existing components in `starting_stock`.  
- Assumes independent installations can be reordered if dependencies are satisfied.  

**Unresolved Cases**:  
- **Untested Possibility**: Installing `preview` before `runtime` or `screen` might still succeed if dependencies are implicitly satisfied.  
- **Ruled Out**: Installing `preview` without prior `runtime` or `screen` would void the image (per the "single-use" rule).  

**Preserved Alternatives**:  
- Other component orders (e.g., `font`, `text`, `layout`) might also satisfy the target output if their dependencies align.  
- The example does not confirm whether `preview` requires explicit dependencies beyond the installed components.  

**Observations**:  
- The trajectory successfully built `available_outputs` incrementally, confirming each step’s validity.  
- Submission was accepted only after `preview_ready` was explicitly listed, aligning with the "submit when every requested output is ready" rule.  

This skill is context-specific to the given trajectory and does not generalize to all possible component interactions.
