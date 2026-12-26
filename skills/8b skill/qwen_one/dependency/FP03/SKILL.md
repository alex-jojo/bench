

### Reusable Skill: Floor-Plan Model Preparation and Publication

**Supported Rules:**  
1. **Core Preparation Sequence:**  
   - **Calibrate Sheets:** Calibrate east and west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) to produce `east_metric` and `west_metric`.  
   - **Assemble Plan:** Stitch calibrated fragments into a unified plan (`stitch_sheets`) to produce `assembled_plan`.  
   - **Extract Wall Axes:** Identify wall axes across the plan (`extract_wall_axes`) to produce `wall_axes`.  
   - **Split Intersections:** Split axes at crossings/junctions (`split_intersections`) to produce `split_axes`.  
   - **Weld Endpoints:** Join coincident endpoints into a wall network (`weld_endpoints`) to produce `wall_network`.  
   - **Trace Rooms:** Identify enclosed rooms and boundaries (`trace_rooms`) to produce `room_boundaries`.  

2. **Target-Specific Operations:**  
   - **For Floor Slabs:**  
     - Build floor slabs from room boundaries (`build_floor_slabs`) to produce `floor_slabs`.  
   - **For Walls with Openings:**  
     - Extrude walls into 3D solids (`extrude_walls`) to produce `wall_solids`.  
     - Resolve door positions in model coordinates (`resolve_door_positions`) to produce `door_positions`.  
     - Cut openings in wall solids (`cut_openings`) to produce `walls_with_openings`.  
   - **For Door Positions:**  
     - Resolve door positions directly after tracing rooms (`resolve_door_positions`).  

3. **Final Publication:**  
   - Use `publish` only when all required outputs for the target are in the inventory.  

**Applicability:**  
- **Successful Trajectories:** R01, R03, R05, R09, R12, R16, R18, R20.  
- **Failed Trajectories:** R02, R04, R06, R07, R08, R10, R13, R15, R17, R19.  

**Unresolved Cases:**  
- **Missing Prerequisites:** Trajectories like R04 failed because they skipped `resolve_door_positions` before `cut_openings`.  
- **Alternative Paths:** Some workflows (e.g., R03) bypassed wall extrusion for door-position tables, but the core preparation steps remained consistent.  

**Key Insight:**  
The core sequence ensures structural integrity (calibration, assembly, axis processing, room tracing) before applying target-specific operations. Publication depends on completing all required outputs for the deliverable.  

**Skill Summary:**  
This skill combines foundational steps for model preparation with adaptable target-specific actions. It prioritizes sequential dependencies and ensures publication only after all prerequisites are met, avoiding irreversible failures from missing operations.