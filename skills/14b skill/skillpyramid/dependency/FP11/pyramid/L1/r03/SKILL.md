---
name: dependency-fp11-r03
description: |
  Provisional Skill: Door Position Resolution Workflow with Reused Room Boundary Generation
---

### Provisional Skill: Door Position Resolution Workflow

**Supported Rules**  
To deliver `door_positions`, the following sequence is required:  
1. Calibrate the east sheet (`calibrate_east_sheet`) to produce `east_metric`.  
2. Stitch sheets (`stitch_sheets`) to assemble `assembled_plan` (requires `source_sheets`, `east_metric`, and `west_metric` from starting stock).  
3. [reuse skill: generate-room-boundaries | when: wall_network processing | provides: room_boundaries]  
4. Resolve door positions (`resolve_door_positions`) using the processed plan.  

**Applicability**  
This workflow applies when `door_positions` is the target, and the starting inventory includes `source_sheets` and `west_metric`. All intermediate outputs (`assembled_plan`, `room_boundaries`) are prerequisites for `resolve_door_positions`.  

**Unresolved Cases**  
- **Untested Possibility**: Could `trace_rooms` be skipped if room boundaries are not explicitly required? (Not ruled out; this trajectory includes it but does not confirm its necessity.)  
- **Ruled Out**: Reusing unprocessed outputs (e.g., skipping `split_intersections` or `weld_endpoints`) would fail, as evidenced by the successful execution of all steps in this trajectory.  

**Cited Trajectory**  
- **R03**: Confirmed that all steps from `calibrate_east_sheet` to `resolve_door_positions` are required for `door_positions` delivery.  

**Alternative Explanations**  
- The order of `split_intersections` and `weld_endpoints` might be flexible, but both are required.  
- `stitch_sheets` may depend on both `east_metric` and `west_metric` being present in the inventory.
