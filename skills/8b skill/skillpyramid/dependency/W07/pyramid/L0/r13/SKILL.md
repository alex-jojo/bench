---
name: dependency-w07-r13
description: |
  Provisional Skill: Assembly Prerequisite Validation
---

### Provisional Skill: Assembly Prerequisite Validation  
**Supported Rules:**  
- **assemble_unit** requires **output:activate_joint** (already present in starting stock) and **output:shape_joint** (produced via `shape_joint`).  
- **treat_core** requires **output:form_core** (not performed in this trajectory).  
- **Missing prerequisites** (e.g., unformed core) cause `assemble_unit` to fail with `candidate_void`.  

**Observations:**  
- The trajectory failed at `assemble_unit` due to a missing prerequisite, inferred from the terminal cause `missing_processing_prerequisite`.  
- `treat_core` was executed without first completing `form_core`, violating a hidden dependency.  
- `shape_joint` was performed, but its necessity for `assemble_unit` is unconfirmed (could be redundant or supplementary).  

**Unresolved Cases:**  
- **Untested possibility:** Could `assemble_unit` succeed with only `activate_joint` and `shape_joint`, bypassing `form_core` and `treat_core`?  
- **Evidence rules out:** Treating the core without forming it (as done here) invalidates the prerequisite chain for assembly.  

**Alternative Explanations:**  
- The `form_core` step might be optional in some configurations, but this instance’s rules enforce its necessity for `treat_core`.  
- The `shape_joint` step might be redundant, but its execution suggests it is required for `assemble_unit` in this context.  

**Applicability:**  
This skill applies to workflows requiring `assemble_unit`, emphasizing prerequisite validation (e.g., `form_core` → `treat_core` → `shape_joint`). Reorder steps to ensure dependencies are met before attempting assembly.
