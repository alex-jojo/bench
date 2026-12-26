

### Reusable Skill for Floor-Plan Work Orders

#### **Supported Rules**
1. **Floor Slab Delivery (floor_slabs)**  
   - **Required Steps**:  
     - Calibrate fragments (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`)  
     - Stitch sheets (`stitch_sheets`) to create `assembled_plan`  
     - Extract wall axes (`extract_wall_axes`) and split intersections (`split_intersections`)  
     - Weld endpoints (`weld_endpoints`) to form `wall_network`  
     - Trace rooms (`trace_rooms`) to generate `room_boundaries`  
     - Build floor slabs (`build_floor_slabs`)  
   - **Submission**: Use `publish` only after `floor_slabs` is in inventory.  
   - **Counterexample**: R07 failed by skipping `trace_rooms` and `build_floor_slabs` before publishing.  

2. **Door Position Table (door_positions)**  
   - **Required Steps**:  
     - Calibrate fragments and stitch sheets (as above)  
     - Extract axes, split intersections, weld endpoints, trace rooms  
     - Resolve door positions (`resolve_door_positions`)  
   - **Submission**: Use `publish` after `door_positions` is available.  
   - **Counterexample**: R15 failed by skipping `resolve_door_positions` before publishing.  

3. **Wall Model with Openings (walls_with_openings)**  
   - **Required Steps**:  
     - Build wall footprints (`build_wall_footprints`)  
     - Extrude walls (`extrude_walls`) to create `wall_solids`  
     - Resolve door positions and cut openings (`cut_openings`)  
   - **Submission**: Use `publish` after `walls_with_openings` is available.  
   - **Counterexample**: R04 failed by skipping `build_wall_footprints` and `extrude_walls`.  

4. **Complete Model (complete_model)**  
   - **Required Steps**:  
     - Combine all steps for `floor_slabs` and `walls_with_openings`  
   - **Submission**: Use `publish` only after both `floor_slabs` and `walls_with_openings` are in inventory.  
   - **Counterexample**: R09 failed by omitting `cut_openings` and `build_wall_footprints`.  

#### **Unresolved Cases**  
- **Order Independence**: Some steps (e.g., `calibrate_east_sheet` vs. `calibrate_west_sheet`) may be interchangeable if both fragments are required, but this depends on the starting stock.  
- **Redundant Steps**: Trajectories like R13 and R20 show that `split_intersections` and `weld_endpoints` can be skipped if `wall_network` is already in starting stock.  

#### **Key Constraints**  
- **Prerequisites**: Steps like `trace_rooms` must precede `build_floor_slabs`.  
- **Inventory Checks**: Always verify required outputs (e.g., `floor_slabs`, `walls_with_openings`) are present before using `publish`.  
- **Single-Use Processing**: Repeating steps like `stitch_sheets` voids the work order.  

This skill ensures minimal calls by reusing existing outputs (e.g., `assembled_plan`, `wall_network`) and completing only the missing steps for the target deliverable.