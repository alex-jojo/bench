---
name: dependency-w05-r04
description: |
  Provisional Skill: Shape Joint Output from Activated Joint
---

### Provisional Skill: Shape Joint Output from Activated Joint

**Supported Rules:**  
- When the `output:activate_joint` is present in starting stock, the `shape_joint` tool produces the required `output:shape_joint` directly.  
- Inspection confirms availability of `output:shape_joint` after successful execution of `shape_joint`.  
- Submission via `finish_work_order` is valid once the target output is available.  

**Applicability:**  
This sequence applies when the target is `output:shape_joint` and `output:activate_joint` is already present in starting stock. No intermediate steps (e.g., calibration, core treatment) are required for this specific goal.  

**Unresolved Cases:**  
- Whether other operations (e.g., `calibrate_bench`, `treat_core`) could interfere or be prerequisites in different configurations (not tested here).  
- Whether `shape_joint` depends on unmentioned prerequisites (not ruled out by this evidence).  

**Observed Steps:**  
1. `inspect` confirmed `output:activate_joint` was available.  
2. `shape_joint` was executed, producing `output:shape_joint`.  
3. `inspect` verified completion of `shape_joint`.  
4. `finish_work_order` submitted the target successfully.  

**Evidence Rules Out:**  
- Unnecessary processing like `calibrate_bench` or `tune_unit` for this specific task.  

**Alternative Explanations Preserved:**  
- The trajectory does not confirm whether `shape_joint` could fail or require additional inputs in other scenarios.
