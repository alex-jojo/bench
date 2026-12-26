

### Reusable Skill: Floor-Plan Model Construction Workflow

**Supported Rules and Applicability**  
1. **Calibration and Assembly**  
   - **Rule**: Begin by calibrating both east and west sheets (`calibrate_east_sheet`, `calibrate_west_sheet`) to align fragments into an `assembled_plan` (used in R01, R02, R05, R09).  
   - **Applicability**: Required for all tasks involving coordinate alignment (e.g., `door_positions`, `walls_with_openings`).  
   - **Counterexample**: R10 failed when skipping calibration, leading to incomplete axes.  

2. **Wall Network and Room Boundaries**  
   - **Rule**: Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to form a `wall_network` (R01, R02, R05, R09).  
   - **Applicability**: Mandatory for tasks requiring wall solids or room tracing.  
   - **Unresolved**: R03 omitted `trace_rooms` before building floor slabs, causing a failed publication.  

3. **Room and Floor Slab Generation**  
   - **Rule**: Trace rooms (`trace_rooms`) to identify boundaries, then build floor slabs (`build_floor_slabs`) using `room_boundaries` (R02, R09, R11).  
   - **Applicability**: Required for `floor_slabs` targets.  
   - **Counterexample**: R06 skipped `trace_rooms`, leading to rejected publication.  

4. **Wall Construction and Openings**  
   - **Rule**: Build wall footprints (`build_wall_footprints`), extrude walls (`extrude_walls`), resolve door positions (`resolve_door_positions`), and cut openings (`cut_openings`) to produce `walls_with_openings` (R05, R09, R14).  
   - **Applicability**: Essential for complete models (`complete_model`).  
   - **Counterexample**: R03 failed due to missing `build_wall_footprints` before extrusion.  

5. **Final Publication**  
   - **Rule**: Publish only after all required outputs (e.g., `walls_with_openings`, `floor_slabs`, `door_positions`) are available.  
   - **Applicability**: All tasks require this step.  
   - **Counterexample**: R04 published prematurely without `walls_with_openings`, resulting in rejection.  

**Unresolved Cases**  
- **Order Flexibility**: Some steps (e.g., `split_intersections` vs. `weld_endpoints`) may be reordered without failure, but R03’s failure suggests dependencies exist.  
- **Optional Steps**: `calibrate_mosaic` is absent in successful workflows, implying it’s not required for the instance’s targets.  

**Citations**  
- **Successful Sequences**: R01, R02, R05, R09, R11, R14, R16, R18, R20.  
- **Failed Cases**: R03, R04, R07, R10, R13, R15, R17, R19.  

This skill ensures minimal steps by prioritizing prerequisite operations and avoiding redundant actions, while preserving flexibility for edge cases.