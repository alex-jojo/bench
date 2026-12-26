---
name: dependency-fp03-r03
description: |
  Provisional Skill: Resolving Door Positions Requires Assembled Plan, Wall Network, and Room Boundaries
---

### Provisional Skill: Resolving Door Positions Requires Assembled Plan, Wall Network, and Room Boundaries  

**Supported Rules:**  
1. **Dependency Chain:** To produce `door_positions`, the following outputs must be present in the inventory:  
   - `assembled_plan` (from `stitch_sheets`),  
   - `wall_network` (from `weld_endpoints`),  
   - `room_boundaries` (from `trace_rooms`).  
   This sequence was observed in trajectory R03, where these outputs were available before invoking `resolve_door_positions`.  

2. **Order of Operations:**  
   - Calibration (`calibrate_east_sheet`, `calibrate_west_sheet`) and sheet assembly (`stitch_sheets`) are prerequisites for `assembled_plan`.  
   - Wall axis extraction (`extract_wall_axes`) and intersection splitting (`split_intersections`) are required to form `wall_network`.  
   - Room tracing (`trace_rooms`) is necessary to define boundaries before resolving door positions.  

**Untested Possibilities:**  
- Could `door_positions` be resolved without `room_boundaries`? The evidence from R03 does not rule this out, as the trajectory included `trace_rooms` but alternative workflows might omit it.  
- Could `wall_network` alone suffice for door positioning? The observed trajectory required `room_boundaries`, but this might depend on the specific design constraints of the drawing.  

**Evidence-Ruled Out:**  
- Repeating `resolve_door_positions` after `door_positions` was already generated (e.g., in R03, step 7) would void the candidate, as per the rule that completed processing cannot be repeated.  
- Using `metric_mosaic` or `calibrate_mosaic` was unnecessary in this case, as the trajectory did not invoke these tools.  

**Alternative Explanations:**  
- The presence of `source_sheets` and `west_metric` in the starting stock might imply that calibration steps are optional in some cases, but R03 explicitly used `calibrate_east_sheet` to produce `east_metric` before `stitch_sheets`.  
- The `door_positions` tool might require additional inputs (e.g., `wall_solids` or `cut_openings`) not explicitly tracked in the trajectory, but the observed success suggests these were not needed here.  

**Applicability:**  
This skill applies to work orders requiring `door_positions` as the deliverable, provided the dependencies are met. It does not generalize to all scenarios, as the example is limited to FP03's specific conditions.
