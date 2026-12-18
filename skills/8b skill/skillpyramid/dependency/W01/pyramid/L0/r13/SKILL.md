---
name: dependency-w01-r13
description: |
  Skill: Assemble Unit Requires Formed Core
---

### Skill: Assemble Unit Requires Formed Core  
**Supported Rules**:  
- **Dependency Rule**: `assemble_unit` requires `form_core` as a prerequisite.  
- **Applicability**: This rule applies to all instances where `assemble_unit` is used to produce `output:assemble_unit`.  
- **Unresolved Cases**: The evidence does not confirm whether other outputs (e.g., `tune_unit`, `package_unit`) are required for `assemble_unit`, but the failure in this case rules out the possibility that `assemble_unit` could succeed without `form_core`.  

**Observations**:  
- The trajectory failed at step 5 when `assemble_unit` was called, citing a "missing_processing_prerequisite".  
- Prior to this step, `form_core` had not been executed (no `output:form_core` in `available_outputs`).  
- The failure explicitly attributes the error to an unmet prerequisite, implicating `form_core` as the missing input.  

**Alternative Explanations**:  
- The failure could also stem from unobserved dependencies (e.g., `tune_unit` or `package_unit`), but the evidence does not support these.  
- The `assemble_unit` tool might require multiple outputs, but the observed failure confirms `form_core` is critical.  

**Conclusion**:  
The trajectory establishes that `form_core` must precede `assemble_unit` in this instance. While the tool’s description does not explicitly list dependencies, the failure rules out the possibility of completing `assemble_unit` without `form_core`. This creates a provisional dependency rule for future tasks.
