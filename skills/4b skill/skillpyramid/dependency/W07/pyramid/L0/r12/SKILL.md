---
name: dependency-w07-r12
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
To produce the shaped joint output, the formed core and treated core must be present. However, the trajectory shows that both are available after `form_core` is completed, yet `shape_joint` fails with a "missing_processing_prerequisite" error. This suggests an untested possibility: the shaped joint process may require an additional prerequisite (e.g., a calibration step or intermediate state) not explicitly stated in the tool description. The evidence rules out the need for further processing of the treated core or formed core, but the failure indicates a dependency not captured by the observed outputs.  

**Observed Conditions:**  
- Starting stock includes `treat_core`.  
- `form_core` is successfully completed, adding `form_core` to available outputs.  
- `shape_joint` is attempted but fails, ending the work order.  

**Unresolved Cases:**  
- The failure of `shape_joint` implies an untested prerequisite (e.g., a calibration step like `calibrate_bench`) that is not explicitly required by the tool’s description.  
- The system’s rejection of `shape_joint` despite available inputs suggests a dependency not accounted for in the current rules.  

**Alternative Explanation:**  
The error could stem from a missing intermediate step (e.g., `tune_unit` or `activate_joint`) that is implicitly required for `shape_joint` to succeed, even though no such dependency is stated in the tool’s description.
