---
name: dependency-w11-r02
description: |
  Provisional Skill: Formed Core Production
---

### Provisional Skill: Formed Core Production  
**Supported Rule**: If the treated core output is available in starting stock, the `form_core` tool can be directly applied to produce the required `output:form_core` without intermediate steps.  
**Applicability**: Valid when the starting stock explicitly includes `output:treat_core` and the target deliverable is `output:form_core`.  
**Observed Validity**: Confirmed in the trajectory (step 2), where `form_core` succeeded after `output:treat_core` was present.  
**Unresolved Cases**:  
- **Untested Possibility**: Could other tools (e.g., `tune_unit`, `assemble_unit`) indirectly enable `form_core` in different contexts?  
- **Evidence Rules Out**: No prior processing (e.g., `shape_joint`, `calibrate_bench`) was required here, as the starting stock already included `output:treat_core`.  
**Caution**: This rule applies only to the specific scenario where `output:treat_core` is pre-existing. Other workflows may require additional steps.
