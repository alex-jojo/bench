---
name: dependency-w09-r11
description: |
  Provisional Skill: Core Formation Prerequisites
---

### Provisional Skill: Core Formation Prerequisites

**Observed Rule**:  
To produce the `output:form_core`, the `treat_core` operation must be completed before attempting `form_core`. This is inferred from the failure of `form_core` in the trajectory, which occurred despite completing `shape_joint` and `calibrate_bench`. The terminal error "missing_processing_prerequisite" indicates that `treat_core` (or another untested dependency) was not executed prior to `form_core`.

**Applicability**:  
This rule applies to work orders targeting `output:form_core` when the starting stock includes `output:activate_joint` but not `output:treat_core`. The trajectory confirms that `treat_core` was not performed, and its absence likely caused the failure.

**Unresolved Cases**:  
- It is unclear whether `treat_core` is universally required for `form_core` or if alternative dependencies (e.g., `assemble_unit`, `tune_unit`) could suffice.  
- The trajectory does not confirm whether `treat_core` alone would resolve the prerequisite issue, as it was never tested.  

**Preserved Alternatives**:  
Other dependencies (e.g., `calibrate_bench`, `shape_joint`) may still be valid prerequisites in different configurations, but the evidence here rules out their sufficiency without `treat_core`.  

**Action Guidance**:  
For future tasks targeting `output:form_core`, prioritize completing `treat_core` before `form_core`, while verifying if other dependencies (e.g., `calibrate_bench`) remain valid.
