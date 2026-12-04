---
name: dependency-w10-r04
description: |
  Provisional Skill: Shaping Activated Joints with Prerequisites
---

### Provisional Skill: Shaping Activated Joints with Prerequisites

**Supported Rule:**  
If the *activated joint output* is available in the starting stock, the *shape_joint* tool directly produces the *shaped joint output* (target `output:shape_joint`) without requiring intermediate steps like `calibrate_bench` or `treat_core`. This assumes foundational core and assembly prerequisites have already been completed via reuse.

**Applicability:**  
- **Inputs:**  
  - `output:activate_joint` must be present (as per `starting_stock`).  
  - `core-formation-and-assembly-prerequisites` must have been completed (providing `output:form_core` and `output:assemble_unit`).  
- **Action:**  
  1. [reuse skill: core-formation-and-assembly-prerequisites | when: foundational prerequisites | provides: form_core and assemble_unit]  
  2. Run `shape_joint` to generate `output:shape_joint`.  
- **Validation:** Confirm via `inspect` that `output:shape_joint` is in `available_outputs`, then submit with `finish_work_order`.

**Unresolved Cases:**  
- No evidence rules out the need for additional steps (e.g., `tune_unit`) in other configurations.  
- Untested: Whether `shape_joint` depends on other unmentioned prerequisites (e.g., fixture calibration).  

**Observations from R04:**  
- `output:activate_joint` was preloaded.  
- Direct use of `shape_joint` succeeded, producing the target.  
- No resource conflicts or failures during processing.  

**Alternative Explanations Preserved:**  
- The success might depend on unstated dependencies (e.g., fixture state).  
- Other trajectories could require `calibrate_bench` or `treat_core` for the same target.
