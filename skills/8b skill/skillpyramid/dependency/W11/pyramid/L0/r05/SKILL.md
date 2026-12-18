---
name: dependency-w11-r05
description: |
  Provisional Skill: Assembly-Station Output Production
---

### Provisional Skill: Assembly-Station Output Production  
**Supported Rules:**  
1. **Prerequisite Chain:** To produce `output:assemble_unit`, the `form_core` operation must be completed first. This is inferred from the trajectory where `form_core` was executed before `assemble_unit`, and the latter's success depended on the former's output.  
2. **Inspection Requirement:** After `form_core`, an inspection (`inspect`) is necessary to confirm its completion. The trajectory includes an inspection step post-`form_core`, which validated the availability of `output:form_core` and allowed progression.  
3. **Submission Tool:** The `finish_work_order` tool is the correct submission mechanism for the target `output:assemble_unit`, as demonstrated by the successful terminal acceptance in the trajectory.  

**Applicability:**  
- This rule set applies to work orders requiring `output:assemble_unit` as the deliverable, provided the starting stock includes `output:treat_core` (as in this case).  
- The `form_core` step is critical, even if `output:treat_core` is pre-existing, because the trajectory explicitly used `form_core` to generate `output:form_core` as an input for `assemble_unit`.  

**Unresolved Cases:**  
- **Alternative Input Dependency:** While `output:treat_core` is present in starting stock, the trajectory does not use it. This could imply it is unnecessary for this specific task, but other workflows might require it.  
- **Inspection Necessity:** The inspection after `form_core` was performed, but the trajectory does not confirm whether omitting it would fail. Thus, the rule "inspect after `form_core`" is supported here but not universally proven.  

**Cited Observations:**  
- `form_core` → `assemble_unit` dependency is explicitly validated by the trajectory's step sequence and output availability.  
- `finish_work_order` submission succeeded, confirming its correctness for this target.  
- `output:treat_core` was unused, suggesting it is not required for this particular deliverable.  

**Preserved Alternatives:**  
- The `treat_core` output might be required in other workflows but is irrelevant here.  
- The inspection step could be optional in some contexts, though this instance mandates it.
