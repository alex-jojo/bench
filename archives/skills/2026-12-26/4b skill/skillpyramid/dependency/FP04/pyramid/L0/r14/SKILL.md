---
name: dependency-fp04-r14
description: |
  **Skill Extracted:**
---

**Skill Extracted:**  
The trajectory confirms that the sequence of operations `extrude_walls → trace_rooms → resolve_door_positions → cut_openings` reliably produces `walls_with_openings` as the required deliverable. This sequence is validated by the successful completion of the work order (task_success: true) and the inclusion of `walls_with_openings` in the final available_outputs.  

**Observed Rules:**  
1. **Dependency Chain:** `cut_openings` requires `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`). The trajectory explicitly uses these inputs, ensuring the tool’s validity.  
2. **Order of Operations:** `trace_rooms` (to identify room boundaries) and `resolve_door_positions` (to locate openings) must precede `cut_openings` to ensure spatial context for cutting.  

**Untested Possibility:**  
Could `resolve_door_positions` be replaced by an alternative method (e.g., direct measurement from `wall_axes`)? The trajectory does not test this, as `resolve_door_positions` was used, but the evidence does not rule out alternative approaches.  

**Evidence-Ruled-Out Possibility:**  
Reusing `wall_solids` without `door_positions` would fail, as `cut_openings` requires both wall solids and opening locations. The trajectory’s success confirms this dependency.  

**Alternative Explanations:**  
- `split_axes` or `weld_endpoints` might have been used to refine wall geometry, but their absence does not invalidate the outcome.  
- `stitch_sheets` or `calibrate_mosaic` were not needed here, as the assembled plan (`assembled_plan`) was already available in the starting stock.  

**Provisional Skill:**  
The skill to cut scheduled openings in walls requires first generating full-height walls (`extrude_walls`), identifying room boundaries (`trace_rooms`), locating door positions (`resolve_door_positions`), and then applying `cut_openings` to produce `walls_with_openings`. This sequence is validated by the trajectory’s successful completion.
