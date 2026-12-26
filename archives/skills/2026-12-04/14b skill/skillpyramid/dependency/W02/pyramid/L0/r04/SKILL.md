---
name: dependency-w02-r04
description: |
  Provisional Skill: Shaping Joint Output
---

### Provisional Skill: Shaping Joint Output

**Supported Rule**:  
If the target is to produce `output:shape_joint` and `output:activate_joint` is already present in the starting stock, then executing `shape_joint` directly is sufficient to meet the deliverable. Inspection confirms the availability of prerequisites, and submission via `finish_work_order` completes the task.

**Applicability**:  
- **Required Output**: `output:shape_joint`  
- **Prerequisite**: `output:activate_joint` must be present (as per starting_stock).  
- **Steps**:  
  1. Use `inspect` to confirm `output:activate_joint` is available.  
  2. Execute `shape_joint` to generate the target output.  
  3. Use `finish_work_order` to submit the completed workpiece.  

**Unresolved Cases**:  
- No evidence confirms whether other operations (e.g., `calibrate_bench`, `treat_core`) are redundant or required in this context.  
- Alternative paths (e.g., assembling or packaging) are untested but not ruled out by this instance.  

**Observations**:  
- The trajectory successfully produced `output:shape_joint` without unnecessary steps, validating the direct shaping approach.  
- Repeating `inspect` after processing confirmed the operation’s success, aligning with the rule that inspection reports completed operations.  

**Limitations**:  
This rule applies only to cases where `output:activate_joint` is pre-existing and the target is `output:shape_joint`. It does not generalize to other outputs or scenarios with missing prerequisites.
