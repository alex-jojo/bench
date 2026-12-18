---
name: dependency-w11-r04
description: |
  Provisional Skill: Shaped Joint Production
---

### Provisional Skill: Shaped Joint Production  
**Supported Rules:**  
- **Dependency:** `shape_joint` requires `output:activate_joint` as a prerequisite (already present in starting stock).  
- **Acceptance Condition:** Once `output:shape_joint` is produced, submission via `finish_work_order` completes the task.  
- **Observation:** The trajectory confirms that `shape_joint` can be executed directly when `output:activate_joint` is available, bypassing other tools like `calibrate_bench` or `form_core`.  

**Applicability:**  
Valid for work orders targeting `output:shape_joint` with `output:activate_joint` pre-existing in starting stock.  

**Unresolved Cases:**  
- **Alternative Path:** If `output:activate_joint` were absent, additional steps (e.g., `activate_joint`) would be required, but this case does not test that scenario.  
- **Tool Redundancy:** The use of `inspect` before submission is confirmed here, but its necessity in other configurations (e.g., complex product orders) remains untested.  

**Evidence Rules Out:**  
- Repeating `shape_joint` after success would scrap the workpiece (per tool constraints).  
- Skipping `inspect` before submission risks invalid submissions, as seen in the terminal diagnostic (`prefix_correct_steps` errors).  

**Caveat:** This skill is context-specific to the given trajectory and does not generalize to all work orders or tool combinations.
