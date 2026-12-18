---
name: dependency-w02-r12
description: |
  Provisional Skill: **Shape Joint Requires Activation**
---

### Provisional Skill: **Shape Joint Requires Activation**

**Supported Rules:**  
- **Prerequisite Dependency:** The `shape_joint` tool requires the `activate_joint` output to be produced before it can be executed.  
- **Observation:** In the failed trajectory, `shape_joint` was called without prior execution of `activate_joint`, leading to a "missing_processing_prerequisite" error.  
- **Applicability:** This rule applies to work orders targeting `output:shape_joint` where the starting stock does not include `activate_joint`.  

**Unresolved Cases:**  
- **Alternative Explanation:** The failure might also stem from unobserved dependencies (e.g., `form_core` or `treat_core` requiring additional steps). However, the evidence rules out these possibilities because `form_core` and `treat_core` were present in the starting stock or produced earlier.  
- **Untested Possibility:** If `activate_joint` is not required, the failure could be due to resource constraints (e.g., insufficient work units). However, the trajectory shows 21 work units remaining after step 4, suggesting resources were not the limiting factor.  

**Key Inference:**  
The terminal failure confirms that `shape_joint` cannot be executed without `activate_joint`, establishing a dependency that must be respected in future workflows. This does not preclude other dependencies but prioritizes `activate_joint` as a critical prerequisite.
