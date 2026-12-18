---
name: dependency-w07-r14
description: |
  Provisional Skill: Assembly Unit Requires Shaped Joint
---

### Provisional Skill: Assembly Unit Requires Shaped Joint

**Supported Rules:**  
- `assemble_unit` requires `shape_joint` as a prerequisite.  
- The `shape_joint` tool must be executed before `assemble_unit` to satisfy the processing dependency.  
- The `assemble_unit` step cannot succeed if `shape_joint` (shaped joint output) is not available.  

**Applicability:**  
This rule applies to work orders targeting `output:assemble_unit` where the starting stock includes `output:activate_joint` and `output:treat_core` but lacks `output:shape_joint`.  

**Unresolved Cases:**  
- The evidence does not confirm whether `shape_joint` is the sole prerequisite for `assemble_unit` or if additional inputs (e.g., `form_core`) are required.  
- Alternative dependencies (e.g., `tune_unit` or `calibrate_bench`) cannot be ruled out without further observations.  

**Observations:**  
- The failed `assemble_unit` step in the trajectory occurred despite the presence of `output:activate_joint`, `output:form_core`, and `output:treat_core`.  
- The absence of `output:shape_joint` (not present in starting stock or produced in the trajectory) directly correlates with the prerequisite failure.  

**Caveats:**  
- A single failure does not definitively prove `shape_joint` is always required. Other untested dependencies may exist.  
- The `form_core` step was completed but did not resolve the prerequisite issue for `assemble_unit`.  

This skill emphasizes the necessity of `shape_joint` for `assemble_unit` while preserving alternative explanations for unobserved cases.
