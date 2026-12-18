---
name: dependency-w08-r11
description: |
  Provisional Skill: Forming the Core Requires the Shaped Joint and Treated Core
---

### Provisional Skill: Forming the Core Requires the Shaped Joint and Treated Core  

**Supported Rules:**  
- The `form_core` tool requires the `shape_joint` output as a prerequisite (observed in the trajectory: `shape_joint` was completed before `form_core` was attempted).  
- The `form_core` tool also requires the `treat_core` output (inferred from the failure to produce `form_core` without it, as `treat_core` was not executed in the trajectory).  

**Applicability:**  
- This rule applies to work orders targeting `output:form_core`, where the `shape_joint` and `treat_core` outputs must be completed before invoking `form_core`.  
- The `calibrate_bench` tool is not explicitly required here, but its absence in the trajectory does not confirm or deny its necessity.  

**Unresolved Cases:**  
- **Untested Possibility:** The `calibrate_bench` output might be a prerequisite for `form_core`, but this is not confirmed by the evidence.  
- **Alternative Explanation:** The failure could stem from unobserved dependencies (e.g., resource constraints or missing intermediate steps) rather than the absence of `treat_core`.  

**Observations:**  
- The trajectory failed at `form_core` due to a `missing_processing_prerequisite`, ruling out the possibility of completing `form_core` without `treat_core`.  
- The `shape_joint` output was available, but `treat_core` was not executed, confirming its necessity.  

**Note:** A single example cannot establish an always/never rule. Further testing is required to validate dependencies involving `calibrate_bench`.
