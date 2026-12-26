---
name: dependency-fp11-r03
description: |
  Provisional Skill: Resolving Door Positions Requires Sequential Wall and Room Processing
---

### Provisional Skill: Resolving Door Positions Requires Sequential Wall and Room Processing

**Supported Rules:**  
1. **Calibration of Fragments:** To resolve door positions, both east and west fragments must be calibrated (`calibrate_east_sheet`, `calibrate_west_sheet`) to produce `east_metric` and `west_metric`.  
   - *Applicability:* Confirmed in trajectory R03, where `calibrate_east_sheet` was executed despite `west_metric` being in starting_stock.  
   - *Evidence:* The `assembled_plan` (step 2) depends on both calibrated fragments.  

2. **Stitching and Wall Network Formation:**  
   - `stitch_sheets` (step 2) and subsequent wall processing (`extract_wall_axes`, `split_intersections`, `weld_endpoints`, `trace_rooms`) are prerequisites for `resolve_door_positions`.  
   - *Applicability:* Trajectory R03 explicitly follows this sequence, producing `wall_network` and `room_boundaries` before resolving door positions.  

3. **Door Position Resolution Dependency:**  
   - `resolve_door_positions` (step 7) requires `room_boundaries` and `wall_network` as inputs.  
   - *Evidence:* The `door_positions` output is only available after these steps in the trajectory.  

**Unresolved Cases:**  
- **Alternative Path:** Could `resolve_door_positions` bypass wall/room processing if door locations are directly derivable from `assembled_plan`?  
  - *Evidence Rules Out:* Trajectory R03’s success depends on prior wall/room steps, implying these are necessary. However, this does not preclude alternative workflows in different contexts.  

**Caveats:**  
- This sequence is validated in R03 but may not generalize to all instances (e.g., if `assembled_plan` already contains door data).  
- Reordering steps (e.g., skipping `trace_rooms`) would void the workflow, as seen in the irreversible failure rule.  

**Skill Summary:**  
To deliver `door_positions`, calibrate both fragments, stitch sheets, extract and process walls/rooms, then resolve door positions. This sequence is validated in R03 but remains context-dependent.
