---
name: dependency-w03-r12
description: |
  Provisional Skill: **Activate Joint Prerequisite for Shaped Joint Output**
---

### Provisional Skill: **Activate Joint Prerequisite for Shaped Joint Output**

**Observed Conditions & Supported Rules:**  
The trajectory shows that attempting `shape_joint` without prior activation of the joint (via `activate_joint`) resulted in irreversible failure (`candidate_void`). The system's terminal diagnosis (`missing_processing_prerequisite`) confirms that `shape_joint` required unmet dependencies. While `form_core`, `treat_core`, and `calibrate_bench` were completed, these outputs alone were insufficient to enable `shape_joint`. This establishes that **`activate_joint` is a required prerequisite for `shape_joint`** in this instance.

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** The evidence explicitly invalidates the possibility of producing `output:shape_joint` without completing `activate_joint` first.  
- **Untested:** Alternative dependencies (e.g., whether `tune_unit` or `assemble_unit` might also be prerequisites) remain unverified, as this trajectory did not explore them.  

**Preserved Alternatives:**  
A single trajectory cannot confirm if `activate_joint` is universally required for `shape_joint` or if other configurations (e.g., different tool ordering, additional preprocessing) might also satisfy the prerequisite. Further testing is needed to generalize this rule.  

**Actionable Insight:**  
To produce `output:shape_joint`, ensure `activate_joint` is completed before attempting `shape_joint`. Reuse available outputs like `output:form_core` and `output:treat_core` where applicable, but prioritize resolving missing prerequisites first.
