

### Reusable Skill: Floor-Plan Construction Workflow

**Supported Rules:**  
1. **Calibration and Assembly:**  
   - Calibrate both east and west sheets (`calibrate_east_sheet`, `calibrate_west_sheet`) to produce `east_metric` and `west_metric`.  
   - Stitch the calibrated sheets into an assembled plan (`stitch_sheets`) to create `assembled_plan`.  

2. **Wall Network Preparation:**  
   - Extract wall axes from the assembled plan (`extract_wall_axes`) to generate `wall_axes`.  
   - Split intersections in the wall axes (`split_intersections`) to produce `split_axes`.  
   - Weld endpoints of the axes into a coherent wall network (`weld_endpoints`) to create `wall_network`.  

3. **Room and Door Positioning:**  
   - Resolve scheduled door positions using the wall network (`resolve_door_positions`) to generate `door_positions`.  
   - Trace enclosed rooms from the wall network (`trace_rooms`) to produce `room_boundaries`.  

4. **Structural Construction:**  
   - Build floor slabs for traced rooms (`build_floor_slabs`) to generate `floor_slabs`.  
   - Construct wall footprints (`build_wall_footprints`) and extrude them into full-height walls (`extrude_walls`) to create `wall_solids`.  
   - Cut openings in walls using resolved door positions (`cut_openings`) to produce `walls_with_openings`.  

5. **Final Validation:**  
   - Ensure all required outputs (`floor_slabs`, `walls_with_openings`, `door_positions`, etc.) are present before publishing.  
   - Submit the final deliverable via `publish` only when the inventory matches the target output.  

**Applicability:**  
- **Door-position table (R01, R07, R12):** Skip floor/wall construction; focus on `resolve_door_positions` and `stitch_sheets`.  
- **Room floors (R02, R11, R20):** Prioritize `trace_rooms` and `build_floor_slabs` over wall extrusion.  
- **Complete model (R09, R16, R18):** Require full workflow: calibrate → assemble → process walls → resolve doors → build floors/walls → cut openings.  

**Unresolved Cases:**  
- **Missing intermediate steps:** Trajectories like R03/R04 failed due to omitted `build_wall_footprints` or `extrude_walls` steps.  
- **Order dependency:** Publishing without `walls_with_openings` (R03) or `floor_slabs` (R06) caused rejections.  
- **Tool conflicts:** R10 failed due to a `build_wall_footprints` error, suggesting tool-specific constraints.  

**Key Insight:**  
The workflow prioritizes sequential dependencies (calibration → assembly → wall processing → structural construction → final validation) while allowing flexibility to omit non-essential steps based on the target output. Always verify inventory completeness before submission.