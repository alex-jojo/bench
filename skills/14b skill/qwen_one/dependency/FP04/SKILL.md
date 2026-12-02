

### Reusable Skill for Floor-Plan Work Orders

#### **Supported Rules**
1. **Door Position Target (`door_positions`)**  
   - **Prerequisite**: `trace_rooms` must be completed before `resolve_door_positions`.  
   - **Path**:  
     `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `resolve_door_positions` → `publish`.  
   - **Example**: Trajectory **R01** and **R03** succeeded by following this sequence. Trajectory **R06** failed because `trace_rooms` was skipped before `resolve_door_positions`.

2. **Wall Model Target (`walls_with_openings`)**  
   - **Prerequisite**: `resolve_door_positions` must be completed before `cut_openings`.  
   - **Path**:  
     `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `resolve_door_positions` → `cut_openings` → `publish`.  
   - **Example**: Trajectory **R05** and **R19** succeeded by following this sequence. Trajectory **R02** failed because `cut_openings` was omitted.

3. **Complete Model Target (`complete_model`)**  
   - **Requirements**: Both `floor_slabs` and `walls_with_openings` must be present.  
   - **Path**:  
     Combine steps from both door-position and wall-model rules, ensuring:  
     - `build_floor_slabs` is called after `trace_rooms`.  
     - `cut_openings` is called after `resolve_door_positions`.  
   - **Example**: Trajectory **R10** and **R16** succeeded by fulfilling both requirements. Trajectory **R04** failed due to missing `floor_slabs`.

4. **Dependency Chains**  
   - **Wall Network**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `wall_network`.  
   - **Wall Solids**: `build_wall_footprints` → `extrude_walls` → `wall_solids`.  
   - **Room Boundaries**: `trace_rooms` → `room_boundaries` (required for `resolve_door_positions`).

#### **Unresolved Cases**
- **Alternative Paths**: Some steps (e.g., `calibrate_mosaic`, `stitch_sheets`) may be skipped if `metric_mosaic` or `assembled_plan` is already in `starting_stock` (e.g., R02 vs. R08).  
- **Optional Steps**: `build_floor_slabs` is only required for `floor_slabs` or `complete_model` targets.  
- **Order Flexibility**: Steps like `build_wall_footprints` and `trace_rooms` may be reordered if dependencies are met (e.g., R10 vs. R16).

#### **Counterexamples**
- **Failure in R02**: Omitted `cut_openings`, missing `walls_with_openings` for `complete_model`.  
- **Failure in R08**: `resolve_door_positions` called before `trace_rooms`, leading to voided output.  
- **Success in R10**: Both `floor_slabs` and `walls_with_openings` were explicitly generated before `publish`.

#### **Application**
For any work order:  
1. Identify the **target output** (e.g., `door_positions`, `walls_with_openings`, `complete_model`).  
2. Validate that all **prerequisite outputs** (e.g., `room_boundaries`, `walls_with_openings`) are present in `starting_stock` or generated via required steps.  
3. Execute steps in the **correct order**, avoiding redundant operations.  
4. Submit only when all required artifacts are confirmed in `available_outputs`.  

This skill ensures minimal calls and adherence to dependencies, leveraging observed success patterns across trajectories.