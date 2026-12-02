---
name: dependency-w02-r02
description: |
  Provisional Skill: Form Core Output When Required
---

### Provisional Skill: Form Core Output When Required

**Supported Rules & Observations**  
- The `form_core` tool must be executed to produce the required `output:form_core` when it is not present in the starting stock.  
- Inspection confirmed the absence of `output:form_core` initially, but its availability after running `form_core` satisfied the work order target.  
- Submission via `finish_work_order` succeeded only after `form_core` completed, aligning with the rule that product orders require all outputs in their acceptance rule.  

**Applicability**  
- This rule applies when the target explicitly requires `output:form_core` and it is not pre-existing in the starting stock.  
- Independent operations (e.g., `inspect`, `finish_work_order`) were reordered without conflict, adhering to the "independent legal operations may be reordered" instruction.  

**Unresolved Cases**  
- Untested possibilities: Whether `treat_core` or other tools could indirectly influence `form_core` production (e.g., via calibration or assembly).  
- Evidence rules out: The need for `calibrate_bench` or `assemble_unit` in this specific case, as their outputs were not required for acceptance.  

**Preserved Alternatives**  
- A single example cannot confirm that `form_core` is universally required for all `output:form_core` targets. Other trajectories might involve prerequisites (e.g., `treat_core` as input).  
- The role of `inspect` in diagnosing missing outputs remains critical for generalization.
