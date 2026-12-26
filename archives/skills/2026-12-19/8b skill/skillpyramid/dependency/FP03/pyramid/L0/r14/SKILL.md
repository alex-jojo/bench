---
name: dependency-fp03-r14
description: |
  Provisional Skill: Sequential Processing for Complete Model Assembly
---

### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rule**:  
To fulfill the target deliverable "complete_model," the following sequence of operations is required:  
1. **Build wall footprints** (`build_wall_footprints`) → produces `wall_footprints`.  
2. **Extrude walls** (`extrude_walls`) → produces `wall_solids`.  
3. **Trace rooms** (`trace_rooms`) → produces `room_boundaries`.  
4. **Build floor slabs** (`build_floor_slabs`) → produces `floor_slabs`.  
5. **Resolve door positions** (`resolve_door_positions`) → produces `door_positions`.  
6. **Cut openings** (`cut_openings`) → produces `walls_with_openings`.  
7. **Publish** (`publish`) → requires all artifacts (`assembled_plan`, `floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.).  

**Observations Establish**:  
- The trajectory (R14) confirms that each step’s output is critical and added to the inventory in order.  
- The final `publish` action succeeds only after all required outputs (e.g., `walls_with_openings`, `floor_slabs`, `room_boundaries`) are present.  
- Skipping steps (e.g., `trace_rooms` before `build_floor_slabs`) would void the candidate, as seen in the irreversible failure rule.  

**Untested Possibility**:  
Alternative sequences might exist if dependencies are relaxed (e.g., `stitch_sheets` or `calibrate_mosaic` could be inserted). However, the evidence rules out such deviations in this instance, as the starting_stock and step order enforce a strict workflow.  

**Unresolved Case**:  
The role of `split_intersections` or `weld_endpoints` is untested here, as they are not used in the successful trajectory. Their inclusion might depend on specific plan complexity not observed in this case.
