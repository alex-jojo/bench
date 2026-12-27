---
name: dependency-fp04-r05
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence of steps `trace_rooms`, `resolve_door_positions`, and `cut_openings` is required to produce `walls_with_openings` for the deliverable "Deliver the walls with all scheduled openings cut."  

**Observed Conditions:**  
- `trace_rooms` (produces `room_boundaries`) is necessary to identify room boundaries, which are prerequisites for locating door openings.  
- `resolve_door_positions` (produces `door_positions`) is critical to map openings in model coordinates, enabling the next step.  
- `cut_openings` (produces `walls_with_openings`) directly fulfills the required output by modifying wall solids.  
- The final `publish` action succeeds only after all three steps are completed, confirming the deliverable is accepted.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could alternative tools (e.g., `split_intersections` or `weld_endpoints`) indirectly enable `cut_openings` without explicitly resolving door positions? The trajectory does not explore this.  
- **Ruled-Out:** `calibrate_east_sheet` or `calibrate_west_sheet` (producing `east_metric`/`west_metric`) are irrelevant here, as they pertain to fragment calibration, not wall modifications.  

**Alternative Explanations:**  
- `split_axes` (from `split_intersections`) might refine wall axes but is not used in this trajectory.  
- `stitch_sheets` (producing `assembled_plan`) is already in starting stock, so it does not contribute to the final output.  

**Key Rule:**  
The required output `walls_with_openings` depends on sequential processing of room boundaries, door positions, and wall modifications, with no overlap allowed between steps.
