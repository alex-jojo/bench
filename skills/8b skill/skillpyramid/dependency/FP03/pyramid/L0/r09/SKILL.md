---
name: dependency-fp03-r09
description: |
  Provisional Skill: Sequential Processing for Complete Model Assembly
---

### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Extrude walls before tracing rooms**: The trajectory shows `extrude_walls` (producing `wall_solids`) must precede `trace_rooms` (producing `room_boundaries`), as wall solids are required to define room boundaries.  
2. **Resolve door positions before cutting openings**: `resolve_door_positions` (generating `door_positions`) is a prerequisite for `cut_openings` (producing `walls_with_openings`), as door positions determine where openings are made.  
3. **Build floor slabs after extruding walls**: `build_floor_slabs` (producing `floor_slabs`) follows `extrude_walls`, implying floor slabs are constructed after wall structures are complete.  
4. **Dependence on starting stock**: The initial inventory included `assembled_plan`, `wall_network`, and calibrated sheets (`east_metric`, `west_metric`), which were reused without additional processing, suggesting these are foundational artifacts.  

**Applicability:**  
This sequence applies to work orders requiring wall extrusion, room boundary tracing, floor slab construction, and door opening integration. The order of operations is critical to avoid voiding the candidate model (e.g., cutting openings without resolved door positions).  

**Unresolved Cases:**  
- **Alternative paths**: The trajectory does not use `stitch_sheets` or `calibrate_mosaic`, which might be required for other configurations (e.g., non-assembled plans).  
- **Calibration dependency**: The starting stock includes `east_metric` and `west_metric`, but their role in the successful trajectory is untested; they may or may not be necessary depending on the initial plan state.  
- **Tool redundancy**: `split_intersections` and `weld_endpoints` are not used here, but their absence does not invalidate the sequence, as the existing `wall_network` and `split_axes` may suffice.  

**Caveats:**  
This skill is derived from a single successful trajectory (R09) and cannot establish universal rules. For example, `calibrate_mosaic` might be required in cases where fragments are not pre-assembled. Always verify dependencies based on the starting stock and required output.  

**Cited Evidence:**  
- Trajectory R09: `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish` achieved task success.  
- Observations confirm irreversible progress and no voided candidates, validating the sequence.
