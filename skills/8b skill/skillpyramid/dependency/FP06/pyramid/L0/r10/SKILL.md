---
name: dependency-fp06-r10
description: |
  Provisional Skill: Sequential Processing for Complete Model Assembly
---

### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Door Position Resolution Precedes Wall Openings:** `resolve_door_positions` must precede `cut_openings` to ensure openings are accurately placed in wall solids.  
2. **Room Boundaries Require Tracing:** `trace_rooms` must occur after `cut_openings` to define room boundaries using updated wall configurations.  
3. **Floor Slabs Depend on Room Boundaries:** `build_floor_slabs` requires `trace_rooms` to generate floors aligned with room boundaries.  
4. **Final Publication Depends on All Artifacts:** `publish` is valid only when `floor_slabs`, `walls_with_openings`, and `room_boundaries` are present.  

**Observations:**  
- Trajectory R10 successfully completes the workflow by ordering `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish`, with each step’s output enabling the next.  
- Starting_stock already includes `assembled_plan`, `metric_mosaic`, and `wall_network`, but missing components (e.g., `room_boundaries`, `floor_slabs`) are generated sequentially.  

**Unresolved Cases:**  
- **Alternative Order for `trace_rooms` and `build_floor_slabs`:** While this trajectory traces rooms before building floors, other workflows might prioritize floor slabs first. This possibility remains untested.  
- **Dependency on `metric_mosaic`:** The role of `metric_mosaic` in calibration is implied but not explicitly validated against other tools like `calibrate_east_sheet` or `calibrate_west_sheet`.  

**Applicability:**  
This sequence applies to instances where the starting_stock includes `assembled_plan`, `metric_mosaic`, and foundational wall data (e.g., `wall_solids`). It assumes door positions and room boundaries are critical for finalizing the model.  

**Caveats:**  
A single trajectory cannot confirm this sequence as universally mandatory. Variations in starting_stock or deliverable requirements may necessitate different orders.
