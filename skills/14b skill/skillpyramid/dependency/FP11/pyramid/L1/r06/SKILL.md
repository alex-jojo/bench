---
name: dependency-fp11-r06
description: |
  Provisional Skill: Door Position Calibration Workflow
---

### Provisional Skill: Door Position Calibration Workflow

**Supported Rule:**  
To deliver door positions in model coordinates (`door_positions`), the `resolve_door_positions` tool must be executed **after** wall geometry is fully defined. This requires completing the wall processing pipeline:  
1. `extract_wall_axes` → [reuse skill: generate-room-boundaries | when: wall axes defined | provides: room boundaries] → `extrude_walls` → `cut_openings`  
2. Then execute `resolve_door_positions` to locate openings in model coordinates.  

**Applicability:**  
Observed in trajectory **R06**:  
- `extract_wall_axes` was completed (step 3), but `resolve_door_positions` was never executed.  
- Attempted `publish` failed because `door_positions` was missing from inventory.  

**Unresolved Cases:**  
- Whether `resolve_door_positions` depends on `cut_openings` output or if `extrude_walls` alone suffices (not tested in this trajectory).  
- Whether `split_intersections` and `weld_endpoints` are strictly required for door position resolution (not confirmed here).  

**Alternative Explanations:**  
- The failure in R06 might have been avoided if `resolve_door_positions` was executed immediately after `extract_wall_axes`, though this contradicts the tool's dependency on fully realized wall geometry.  
- The evidence rules out that `extract_wall_axes` alone generates `door_positions` (as observed in R06's failed submission).
