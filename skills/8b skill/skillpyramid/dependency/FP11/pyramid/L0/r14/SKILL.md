---
name: dependency-fp11-r14
description: |
  Provisional Skill: Completing a Floor-Plan Model
---

### Provisional Skill: Completing a Floor-Plan Model  
**Supported Rules:**  
1. **Sequential Processing:**  
   - `trace_rooms` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish` is a validated sequence for constructing a complete model.  
   - *Applicability:* Requires starting_stock with `assembled_plan`, `split_axes`, `wall_axes`, `wall_network`, and calibrated fragments (`east_metric`, `west_metric`).  

2. **Dependency Chain:**  
   - `cut_openings` depends on both `resolve_door_positions` (to locate openings) and `extrude_walls` (to create wall solids).  
   - *Applicability:* Confirmed by trajectory R14, where `cut_openings` succeeded after these prerequisites.  

**Unresolved Cases:**  
- **Alternative Order:** Could `resolve_door_positions` be executed before `extrude_walls`? The evidence does not rule this out, as door positions might theoretically be resolved from footprints. However, the trajectory explicitly uses `extrude_walls` first, so this remains untested.  

**Evidence Rules Out:**  
- Reusing incomplete outputs (e.g., `wall_footprints` without `extrude_walls`). Trajectory R14’s success depends on `wall_solids` being generated before `cut_openings`.  

**Caveats:**  
- This sequence assumes starting_stock includes `assembled_plan` and calibrated sheets. Variations in initial inventory may require adjustments (e.g., `stitch_sheets` if fragments are misaligned).  
- The skill does not address cases where door positions conflict with wall geometries, which could invalidate `cut_openings`.  

**Cited Trajectory:** R14 demonstrates the validity of the sequence under the given conditions.
