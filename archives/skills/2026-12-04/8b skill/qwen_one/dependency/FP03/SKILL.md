

### Reusable Skill: Floor-Plan Construction Workflow

**Supported Rules**  
1. **Sheet Calibration and Assembly**  
   - **Calibrate** both east and west sheets (`calibrate_east_sheet`, `calibrate_west_sheet`) to produce `east_metric` and `west_metric`.  
   - **Stitch** the calibrated sheets into an `assembled_plan` to unify the drawing fragments.  
   - **Apply** to all trajectories requiring coordinate alignment (e.g., R01, R03, R13, R17).  

2. **Wall Network Preparation**  
   - **Extract** wall axes (`extract_wall_axes`) and **split** intersections (`split_intersections`) to create `split_axes`.  
   - **Weld** endpoints into a network (`weld_endpoints`) to form `wall_network`.  
   - **Trace** rooms (`trace_rooms`) to identify `room_boundaries`.  
   - **Apply** to workflows involving walls or rooms (e.g., R01, R05, R16, R18).  

3. **Floor Slab Construction**  
   - **Build** floor slabs (`build_floor_slabs`) after room boundaries are traced.  
   - **Publish** `floor_slabs` only when all prior steps (e.g., `room_boundaries`, `wall_network`) are completed.  
   - **Apply** to room-floor tasks (e.g., R01, R07, R12, R20).  

4. **Door Positioning and Openings**  
   - **Resolve** door positions (`resolve_door_positions`) using `room_boundaries` and `wall_network`.  
   - **Cut** openings (`cut_openings`) into wall solids (`wall_solids`) to produce `walls_with_openings`.  
   - **Apply** to wall-model tasks (e.g., R05, R09, R14, R16).  

5. **Validation and Submission**  
   - **Publish** only when all required outputs (e.g., `floor_slabs`, `walls_with_openings`, `door_positions`) are in inventory.  
   - Avoid premature submission (e.g., R04, R07, R10).  

**Unresolved Cases**  
- **Conflicting Order**: Some workflows (e.g., R02, R04) fail due to missing steps (e.g., `build_wall_footprints` before `extrude_walls`).  
- **Optional Steps**: `build_wall_footprints` and `extrude_walls` are required for wall models (R05, R14) but not for floor slabs (R01, R12).  
- **Redundant Calibration**: Trajectories with pre-assembled plans (e.g., R08, R19) skip sheet calibration, but this may risk errors if alignment is incomplete.  

**Applicability**  
This skill works for tasks requiring room floors (`floor_slabs`), walls with openings (`walls_with_openings`), or door positions (`door_positions`). It assumes starting stock includes `source_sheets` and at least one metric fragment (`east_metric` or `west_metric`).  

**Counterexamples**  
- **R02**: Failed due to missing `build_wall_footprints` before `extrude_walls`.  
- **R10**: Failed because `resolve_door_positions` was skipped, leading to incomplete `room_boundaries`.  
- **R15**: Rejected due to missing `build_wall_footprints` before `cut_openings`.  

This skill balances standardization with flexibility, ensuring core steps are prioritized while allowing adjustments for task-specific requirements.