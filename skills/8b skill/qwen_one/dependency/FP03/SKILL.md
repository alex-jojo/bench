

### Reusable Skill: Floor-Plan Assembly and Wall Processing

**Supported Rules**  
1. **Sheet Calibration and Stitching**  
   - **Rule**: Begin with calibrating both east and west sheets (`calibrate_east_sheet`, `calibrate_west_sheet`) to align fragments.  
   - **Applicability**: Required for all tasks involving assembled plans (e.g., `assembled_plan`).  
   - **Counterexample**: Trajectory R04 failed by skipping west sheet calibration, leading to incomplete metrics.  

2. **Wall Network Construction**  
   - **Rule**: Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to form a coherent wall network.  
   - **Applicability**: Mandatory for room tracing and door positioning.  
   - **Counterexample**: Trajectory R10 failed due to unresolved door positions after skipping wall network steps.  

3. **Room Boundaries and Floor Slabs**  
   - **Rule**: Trace rooms (`trace_rooms`) to identify boundaries, then build floor slabs (`build_floor_slabs`) using room boundaries.  
   - **Applicability**: Critical for floor slab delivery (e.g., `floor_slabs`).  
   - **Counterexample**: Trajectory R07 failed by omitting room tracing before floor slab construction.  

4. **Door Positioning and Openings**  
   - **Rule**: Resolve door positions (`resolve_door_positions`) using room boundaries, then cut openings (`cut_openings`) in wall solids.  
   - **Applicability**: Required for wall models with openings (e.g., `walls_with_openings`).  
   - **Counterexample**: Trajectory R02 failed due to missing door position resolution before cutting openings.  

5. **Final Validation and Submission**  
   - **Rule**: Ensure all required outputs (e.g., `floor_slabs`, `walls_with_openings`, `door_positions`) are present before publishing.  
   - **Applicability**: All tasks require final inspection (`inspect`) and publication.  
   - **Counterexample**: Trajectory R06 failed by publishing prematurely without resolving door positions.  

**Unresolved Cases**  
- **Order Flexibility**: Trajectories like R05 and R16 bypassed some steps (e.g., skipping sheet stitching) but succeeded. This suggests alternative paths exist, but the skill prioritizes the most reliable sequence.  
- **Tool Dependencies**: Some steps (e.g., `extrude_walls`) are task-specific and may not apply universally.  

**Skill Summary**  
This skill ensures systematic processing of floor plans by calibrating, aligning, and structuring walls, followed by room tracing, floor slab creation, and door handling. It emphasizes sequential dependencies and final validation to avoid publication rejections. Trajectories that deviate from this order risk failure, as seen in R04, R10, and R06.