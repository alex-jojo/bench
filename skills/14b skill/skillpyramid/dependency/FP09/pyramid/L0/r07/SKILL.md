---
name: dependency-fp09-r07
description: |
  Provisional Skill: Door Position Calibration Workflow
---

### Provisional Skill: Door Position Calibration Workflow

**Established Rule:**  
To deliver *door_positions* (target of work order `floor-plan-FP09-training-R07`), the `resolve_door_positions` tool **must** be executed after wall axes are processed. This is inferred from the failed attempt to publish without `door_positions` in the inventory, despite completing `split_axes` (step 4).

**Observations from Trajectory R07:**  
- `calibrate_east_sheet` (step 1) and `stitch_sheets` (step 2) prepared the drawing fragments.  
- `extract_wall_axes` (step 3) and `split_intersections` (step 4) processed wall geometry but did **not** trigger `resolve_door_positions`.  
- The inventory at step 5 lacked `door_positions`, causing `publish` to reject the deliverable.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Whether `resolve_door_positions` could have been triggered earlier (e.g., after `wall_network` or `wall_solids`).  
- **Ruled Out:** The assumption that `split_axes` or `assembled_plan` directly produce `door_positions` (no tool in the context links these outputs to the target).  

**Alternative Explanations Preserved:**  
- The agent may have misinterpreted dependencies between `split_axes` and `resolve_door_positions`.  
- Resource constraints (e.g., work units) might have prevented executing `resolve_door_positions` if it required additional inputs.  

**Applicability:**  
This rule applies to tasks requiring `door_positions` when wall geometry is processed via `split_axes`. Future workflows must explicitly invoke `resolve_door_positions` after wall-axis processing to satisfy publication requirements.
