---
name: dependency-w01-r04
description: |
  Provisional Skill: Shaped Joint Production
---

### Provisional Skill: Shaped Joint Production

**Supported Rule:**  
If the *activated joint output* is present in the starting stock and the target is to produce the *shaped joint output*, then directly applying the `shape_joint` tool suffices to complete the work order. This path requires no additional prerequisites beyond the already-present activated joint.

**Applicability:**  
- Confirmed by the trajectory: The `shape_joint` tool was executed immediately after inspection, leveraging the pre-existing `output:activate_joint` to generate `output:shape_joint`.  
- The submission via `finish_work_order` succeeded, confirming the shaped joint met the target.  

**Unresolved Cases:**  
- **Untested Possibility:** Whether other tools (e.g., `activate_joint`, `calibrate_bench`) are required in scenarios where the activated joint is not pre-present.  
- **Evidence Rules Out:** No need for `treat_core`, `form_core`, or packaging/tuning steps in this specific case, as they were unused and irrelevant to the shaped joint target.  

**Alternative Explanations Preserved:**  
- The trajectory does not confirm whether `shape_joint` depends on other hidden prerequisites (e.g., fixture calibration).  
- A single example cannot establish that `shape_joint` *always* requires the activated joint or *never* interacts with other systems.
