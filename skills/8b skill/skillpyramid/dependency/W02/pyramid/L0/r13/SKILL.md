---
name: dependency-w02-r13
description: |
  Provisional Skill: Assembly-Station Output Dependency
---

### Provisional Skill: Assembly-Station Output Dependency  
**Supported Rule**: The `assemble_unit` operation requires the `form_core` output as a prerequisite.  
**Applicability**: This rule applies when the target is to produce `output:assemble_unit`, and the available_outputs do not include `output:form_core`.  
**Observations**:  
- The trajectory failed at step 5 when attempting `assemble_unit`, citing a `missing_processing_prerequisite`.  
- Prior steps completed `activate_joint`, `shape_joint`, `calibrate_bench`, and `treat_core`, but `form_core` was never executed.  
- The `assemble_unit` tool’s acceptance rule (unobserved here) likely depends on `form_core` being present.  

**Untested Possibilities**:  
- Could `assemble_unit` require additional outputs (e.g., `tune_unit` or `package_unit`) not accounted for in this case?  
- Might the order of operations (e.g., `form_core` before `treat_core`) affect success?  

**Evidence Rules Out**:  
- The failure explicitly attributes the cause to a missing prerequisite, not insufficient work units or incorrect tool usage.  
- The absence of `form_core` in available_outputs directly correlates with the failure, suggesting it is a required input.  

**Preserved Alternatives**:  
- The `assemble_unit` might require a subset of the completed outputs (e.g., `activate_joint` and `shape_joint`), but this is unconfirmed.  
- The `form_core` step could be optional in other contexts, though this instance rules it out for `assemble_unit`.  

**Note**: This skill is derived from a single failed trajectory and cannot establish universal rules. Further evidence is needed to confirm dependencies.
