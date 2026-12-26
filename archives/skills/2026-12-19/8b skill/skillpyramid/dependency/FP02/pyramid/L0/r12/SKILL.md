---
name: dependency-fp02-r12
description: |
  Provisional Skill: Sequential Processing for Complete Model Assembly
---

### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
1. **Wall Extrusion Precedes Door Resolution:**  
   - After `extrude_walls` produces `wall_solids`, `resolve_door_positions` must be executed to generate `door_positions`. This ensures door placements are modeled before cutting openings.  
   - *Evidence:* Trajectory R12 steps 2→3 show `extrude_walls` (step 2) directly precedes `resolve_door_positions` (step 3).  

2. **Opening Cuts Depend on Door Positions:**  
   - `cut_openings` requires `door_positions` (produced in step 3) as input. This step generates `walls_with_openings`, which is a prerequisite for subsequent room tracing.  
   - *Evidence:* Step 4 in R12 uses `door_positions` (from step 3) to produce `walls_with_openings`.  

3. **Room Boundaries Require Wall Networks:**  
   - `trace_rooms` depends on `wall_network` (from starting stock) and `walls_with_openings` (from step 4) to create `room_boundaries`.  
   - *Evidence:* Step 5 in R12 uses `wall_network` (initial inventory) and `walls_with_openings` (step 4 output) to produce `room_boundaries`.  

4. **Final Assembly Requires All Components:**  
   - `publish` is valid only when `floor_slabs` (from step 6) and `room_boundaries` (step 5) are present alongside existing outputs like `assembled_plan` and `metric_mosaic`.  
   - *Evidence:* Step 7 in R12 triggers `publish` after `floor_slabs` (step 6) and `room_boundaries` (step 5) are available.  

**Unresolved Cases:**  
- **Alternative Order for Room Tracing:**  
  Could `trace_rooms` be executed before `cut_openings`? The trajectory rules this out, as `walls_with_openings` (step 4) is a prerequisite for `room_boundaries` (step 5). Without openings, room boundaries cannot be accurately traced.  
- **Dependency on Starting Stock:**  
  The presence of `wall_network` in starting stock enables `trace_rooms` without needing prior steps like `weld_endpoints`. This may not apply to instances lacking `wall_network`.  

**Applicability:**  
This sequence applies when starting stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network`. It assumes wall footprints are already extruded and door positions resolved.  

**Caveats:**  
- A single successful trajectory (R12) does not validate this as a universal rule.  
- Missing intermediate outputs (e.g., no `wall_network`) would invalidate steps like `trace_rooms`.  

**Trajectory Reference:**  
- **R12** confirms the sequence `extrude_walls → resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs → publish` as valid under the given conditions.
