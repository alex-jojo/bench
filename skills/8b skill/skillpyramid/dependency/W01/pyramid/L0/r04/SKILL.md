---
name: dependency-w01-r04
description: |
  Provisional Skill: Direct Shaping from Activated Joint
---

### Provisional Skill: Direct Shaping from Activated Joint  
**Supported Rules**:  
- If the starting stock includes `output:activate_joint` and the target is `output:shape_joint`, then `shape_joint` can be executed directly without intermediate steps.  
- The `finish_work_order` tool is valid for submission when the required output (`output:shape_joint`) is available.  

**Observations**:  
- The trajectory confirms that `shape_joint` produces the target output when `output:activate_joint` is pre-present (starting stock).  
- Inspection after `shape_joint` verifies the output is available, and submission via `finish_work_order` completes the task.  

**Untested Possibilities**:  
- Could other tools (e.g., `calibrate_bench`, `form_core`) be prerequisites in different contexts? The evidence rules this out for this instance, as they are not required here.  
- Might `shape_joint` require additional inputs in other work orders? The example does not generalize, but the rule remains conditional on the presence of `output:activate_joint`.  

**Alternative Explanations**:  
- If the target were a product order (e.g., requiring multiple outputs), additional steps might be necessary. This case only applies to local orders targeting `output:shape_joint`.  
- The absence of failed steps in this trajectory does not prove the rule is universally applicable, but it is valid for the observed conditions.
