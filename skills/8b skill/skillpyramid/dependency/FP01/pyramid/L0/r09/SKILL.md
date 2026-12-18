---
name: dependency-fp01-r09
description: |
  Provisional Skill: Floor-Plan Completion Workflow
---

### Provisional Skill: Floor-Plan Completion Workflow  
**Supported Rule**: To deliver a complete floor-plan model, the following sequence is required:  
1. **Build wall footprints** (`build_wall_footprints`) → 2. **Extrude walls** (`extrude_walls`) → 3. **Resolve door positions** (`resolve_door_positions`) → 4. **Cut openings** (`cut_openings`) → 5. **Trace rooms** (`trace_rooms`) → 6. **Build floor slabs** (`build_floor_slabs`) → 7. **Publish** (`publish`).  

**Applicability**: This order ensures walls are solidified before openings are cut, rooms are defined post-openings, and floors are finalized last. The trajectory (R09) confirms this sequence as critical for the deliverable.  

**Unresolved Cases**:  
- **Calibration steps** (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`) are absent here, though their absence does not invalidate their potential use in other instances.  
- **Alternative tool use**: The trajectory skips `split_intersections` and `weld_endpoints`, which are not required for this workflow, but their omission does not rule out their necessity in different configurations.  

**Observations**:  
- The trajectory (R09) successfully completes the task by strictly following the above sequence, with all intermediate outputs (e.g., `wall_solids`, `walls_with_openings`, `room_boundaries`) generated in order.  
- The final `publish` step is valid only after all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are in the inventory.  

**Caveat**: This rule applies to the recorded conditions (e.g., starting_stock with `assembled_plan`, `wall_network`, and `source_sheets`). Variations in starting inventory or deliverable requirements may necessitate adjustments.
