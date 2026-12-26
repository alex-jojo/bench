---
name: dependency-w11-r13
description: |
  Provisional Skill: Assembly-Station Output Dependency
---

### Provisional Skill: Assembly-Station Output Dependency  
**Supported Rules:**  
- To produce `output:assemble_unit`, the following prerequisites must be met:  
  1. `output:form_core` (formed core) must be completed.  
  2. `output:treat_core` (treated core) must be completed.  
  3. `output:shape_joint` (shaped joint) and `output:calibrate_bench` (calibrated fixture) must be available.  

**Applicability:**  
This rule applies to work orders requiring `output:assemble_unit` as the target deliverable. The sequence `form_core → treat_core → assemble_unit` is necessary, as the failure in the trajectory (step 5) was caused by a missing prerequisite (`form_core` not completed).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `output:tune_unit` or other steps (e.g., `package_unit`) be indirectly required for `assemble_unit`? The evidence does not confirm this, as the trajectory omitted these steps without explicit failure.  
- **Alternative Explanation:** The failure might stem from a missing input unrelated to `form_core`, such as a resource constraint (e.g., insufficient work units). However, the terminal cause explicitly cited "missing_processing_prerequisite," which aligns with the absence of `form_core`.  

**Observations:**  
- The trajectory successfully completed `shape_joint`, `calibrate_bench`, `tune_unit`, and `treat_core`, but failed at `assemble_unit` due to a voided candidate.  
- The starting stock included `output:activate_joint`, which is not a prerequisite for `assemble_unit` in this case.  

**Conclusion:**  
The evidence rules out the possibility of producing `assemble_unit` without `form_core`. The untested possibility of additional dependencies (e.g., `tune_unit`) remains unresolved but is not supported by the observed failure.
