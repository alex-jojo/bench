---
name: dependency-fp06-r01
description: |
  Provisional Skill: Door Position Resolution Dependency
---

### Provisional Skill: Door Position Resolution Dependency  
**Supported Rule**: To produce `door_positions`, the sequence `calibrate_mosaic → extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions` is required.  
**Observations**:  
- Trajectory R01 successfully generates `door_positions` only after completing all preceding steps (steps 1–5).  
- The `assembled_plan` (from starting_stock) and `metric_mosaic` (from `calibrate_mosaic`) are prerequisites for subsequent wall-related operations.  
- `split_intersections` and `weld_endpoints` are critical for forming a coherent `wall_network`, which is necessary for accurate door positioning.  

**Untested Possibility**:  
- Could `resolve_door_positions` be executed earlier without `split_intersections` or `weld_endpoints`? The evidence does not rule this out, but the observed trajectory explicitly requires these steps.  

**Alternative Explanations**:  
- The dependency might arise from the need to align wall axes and resolve geometric conflicts before locating openings.  
- Other trajectories might bypass some steps if starting_stock includes intermediate outputs (e.g., pre-split axes).  

**Applicability**: Valid only when `assembled_plan` and `source_sheets` are present.
