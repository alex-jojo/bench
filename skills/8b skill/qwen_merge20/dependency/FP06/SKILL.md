

# Floor-Plan Completion Workflow for Complete Model  

## Application Procedure  
1. **Initialize Inventory**: Use `inspect` to confirm starting_stock includes `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, and `wall_network`.  
2. **Build Wall Footprints**: Execute `build_wall_footprints` to generate `wall_footprints` (required for wall solids).  
3. **Extrude Walls**: Run `extrude_walls` to produce `wall_solids` (prerequisite for cutting openings).  
4. **Resolve Door Positions**: Call `resolve_door_positions` to generate `door_positions` (required for `cut_openings`).  
5. **Cut Openings**: Use `cut_openings` with `wall_solids` and `door_positions` to create `walls_with_openings`.  
6. **Trace Rooms**: Execute `trace_rooms` to produce `room_boundaries` (required for floor slabs).  
7. **Build Floor Slabs**: Run `build_floor_slabs` after `room_boundaries` to generate `floor_slabs`.  
8. **Publish**: Use `publish` only if all deliverables (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`, `metric_mosaic`) are in inventory.  

---

## Conditional Rules  
- **Wall Network Dependency**: `build_wall_footprints` and `extrude_walls` require `wall_network` (produced via `split_intersections` → `weld_endpoints`).  
- **Door Position Prerequisite**: `cut_openings` depends on `door_positions` (from `resolve_door_positions`) and `wall_solids`.  
- **Floor Slab Timing**: `build_floor_slabs` must occur **before** `publish` to ensure `floor_slabs` is in inventory.  
- **Publication Validation**: `publish` is valid only if all required outputs (e.g., `walls_with_openings`, `room_boundaries`, `floor_slabs`) are present.  
- **Single-Use Constraints**: Repeating any step (e.g., recalibrating) after completion voids the candidate.  

---

## Unresolved Cases  
1. **Calibration Necessity**: If `assembled_plan` and `metric_mosaic` are already present, are `calibrate_east_sheet`/`calibrate_west_sheet` required?  
   - **Evidence**: Trajectories like R02 and R10 skip calibration steps, suggesting they are not mandatory if `assembled_plan` is available.  
   - **Uncertainty**: This depends on whether the starting_stock includes calibrated outputs or requires explicit calibration.  

2. **Alternative Path for Door Positions**: Can `door_positions` be derived without `split_intersections`?  
   - **Evidence**: R01 and R13 confirm `split_intersections` is required to produce `split_axes`, a prerequisite for `wall_network` (needed for `resolve_door_positions`).  
   - **Conclusion**: `split_intersections` is essential for door position resolution.  

3. **Omission of `trace_rooms`**: Is `trace_rooms` strictly necessary for `build_floor_slabs`?  
   - **Evidence**: R03 and R17 show `build_floor_slabs` fails without `room_boundaries`, which requires `trace_rooms`.  
   - **Conclusion**: `trace_rooms` is mandatory for generating `room_boundaries` and enabling floor slabs.  

4. **Redundant Steps**: Could `stitch_sheets` or `calibrate_mosaic` be skipped if `assembled_plan` is pre-registered?  
   - **Evidence**: R02, R10, and R14 confirm `assembled_plan` can bypass calibration steps.  
   - **Uncertainty**: This depends on whether `assembled_plan` is already calibrated or requires explicit registration.  

---

## Key Constraints  
- **Irreversible Failures**: Missing steps (e.g., omitting `build_floor_slabs`) directly invalidate publication, as seen in R03, R15, and R17.  
- **Tool Specificity**: No alternative tools exist for producing `floor_slabs`, `walls_with_openings`, or `door_positions`.  
- **Inventory Lock**: Once a step is executed, its output is fixed; repeating steps is not allowed.  

---  
This skill synthesizes dependencies from all sources, prioritizing validated sequences and resolving conflicts based on observed trajectories. Unresolved cases highlight scenarios requiring further testing.