---
name: dependency-w06-r12
description: |
  Provisional Skill: Shaped Joint Production Dependency
---

### Provisional Skill: Shaped Joint Production Dependency

**Supported Rule:**  
To produce the *shaped joint output* (`output:shape_joint`), the *formed core* (`output:form_core`) must be created. However, this alone is insufficient, as the attempt to run `shape_joint` failed due to a missing prerequisite.

**Observations:**  
- The trajectory confirms that `form_core` (step 2) was successfully executed, producing `output:form_core` alongside the existing `output:treat_core`.  
- The subsequent attempt to run `shape_joint` (step 4) resulted in irreversible failure (`candidate_void`), indicating a missing prerequisite for `shape_joint`.  

**Applicability:**  
- The evidence establishes that `form_core` is a **required but insufficient** step for `shape_joint`.  
- No other steps (e.g., `activate_joint`, `assemble_unit`, `calibrate_bench`) were executed in this trajectory, so their role as prerequisites remains **untested**.  

**Unresolved Cases:**  
- **Untested Possibilities:** The missing prerequisite could involve any unexecuted tool (e.g., `activate_joint`, `assemble_unit`, `tune_unit`) or additional processing rules not inferred from this trajectory.  
- **Ruled Out:** The assumption that `form_core` alone suffices for `shape_joint` is invalid based on the failure in step 4.  

**Alternative Explanations:**  
- The prerequisite might involve a dependency on `output:activate_joint` (joint activation) or a calibration step (`calibrate_bench`).  
- The failure could also stem from incomplete resource allocation (e.g., insufficient work units or calls), though the trajectory shows 23 work units and 30 remaining calls at the time of failure.  

**Preservation of Alternatives:**  
This instance does not confirm a universal dependency chain. Further testing is required to identify the exact prerequisite(s) for `shape_joint`.

[reuse skill: form-core-output | when: output:form_core needed | provides: formed core production]
