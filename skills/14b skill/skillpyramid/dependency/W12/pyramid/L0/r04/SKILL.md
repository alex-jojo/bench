---
name: dependency-w12-r04
description: |
  Provisional Skill: Shaped Joint Production Dependency
---

### Provisional Skill: Shaped Joint Production Dependency

**Established Rule:**  
The `shape_joint` tool requires the `output:activate_joint` as a prerequisite input to produce the `output:shape_joint`. This is supported by the observation that the `output:activate_joint` was present in the starting stock, and the `shape_joint` operation succeeded when executed (Step 2). The resulting `output:shape_joint` was confirmed via inspection (Step 3), satisfying the work order target.

**Applicability:**  
- **Required Input:** `output:activate_joint` must be available before invoking `shape_joint`.  
- **Submission:** Once `output:shape_joint` is available, `finish_work_order` can be used to complete the task (as done in Step 4).  

**Unresolved Cases:**  
- **Untested Possibilities:** The trajectory does not confirm whether `shape_joint` could be executed without `output:activate_joint` (e.g., if other inputs or prior steps were involved).  
- **Alternative Paths:** No evidence rules out dependencies on other tools (e.g., `calibrate_bench` or `treat_core`) or sequences involving intermediate steps like `assemble_unit` or `tune_unit`.  

**Constraints:**  
This rule applies only to this instance’s configuration. A single example cannot establish universal dependencies; further testing is needed to validate if `output:activate_joint` is strictly required for `shape_joint` across all scenarios.
