---
name: dependency-w03-r02
description: |
  Provisional Skill: Form Core Output
---

### Provisional Skill: Form Core Output

**Supported Rules & Observations**  
- The `form_core` tool is required to produce the `output:form_core` target when the starting stock contains the `output:treat_core` but not the formed core.  
- Inspection confirmed the treated core was present initially but not the formed core. Applying `form_core` added the required output to available resources, enabling submission via `finish_work_order`.  

**Applicability**  
- This rule applies when the target is explicitly `output:form_core` and the starting stock includes `output:treat_core`. The `form_core` tool must be executed once to generate the needed output.  

**Unresolved Cases**  
- **Untested Possibility**: Could other tools (e.g., `treat_core`, `calibrate_bench`) influence the formation of the core? Not ruled out here, as they were not used in this trajectory.  
- **Ruled Out**: The treated core alone (`output:treat_core`) does not satisfy the target, as the `form_core` step was explicitly required to complete the task.  

**Alternative Explanations**  
- The `form_core` tool may depend on unobserved prerequisites (e.g., fixture calibration). However, the trajectory did not require `calibrate_bench`, so this remains unresolved.  

**Preserved Dependencies**  
- `form_core` must be applied to the treated core (already present in starting stock) to generate the formed core. No other steps were necessary for this specific target.
