

### Reusable Skill: Floor-Plan Processing Workflow

#### **Supported Rules**
1. **Door Position Table (door_positions)**  
   - **Required Steps**:  
     - `trace_rooms` (requires `split_intersections` and `weld_endpoints`)  
     - `resolve_door_positions`  
   - **Dependencies**:  
     - `split_intersections` → `weld_endpoints` → `trace_rooms` → `resolve_door_positions`  
   - **Submission**: Only valid if `door_positions` is in inventory.  
   - **Example**: Trajectory **R01** (success), **R07** (failure due to missing `trace_rooms`).

2. **Wall Model (walls_with_openings)**  
   - **Required Steps**:  
     - `build_wall_footprints` (requires `trace_rooms` for `room_boundaries`)  
     - `extrude_walls`  
     - `resolve_door_positions`  
     - `cut_openings`  
   - **Dependencies**:  
     - `trace_rooms` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`  
   - **Submission**: Only valid if `walls_with_openings` is in inventory.  
   - **Example**: Trajectory **R05** (success), **R02** (failure due to missing `cut_openings`).

3. **Room Floors (floor_slabs)**  
   - **Required Steps**:  
     - `trace_rooms` (requires `split_intersections` and `weld_endpoints`)  
     - `build_floor_slabs`  
   - **Dependencies**:  
     - `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`  
   - **Submission**: Only valid if `floor_slabs` is in inventory.  
   - **Example**: Trajectory **R03** (success), **R08** (failure due to unnecessary `build_wall_footprints`).

4. **Complete Model (complete_model)**  
   - **Required Steps**:  
     - Combine **floor_slabs** and **walls_with_openings** workflows.  
   - **Dependencies**:  
     - Both `floor_slabs` and `walls_with_openings` must be present.  
   - **Example**: Trajectory **R10** (success), **R09** (failure due to missing `cut_openings`).

---

#### **Unresolved Cases**
- **`calibrate_mosaic`**: Used in some trajectories (e.g., **R01**, **R06**) but not always required. Its role is unclear for outputs like `door_positions` or `floor_slabs`.  
- **`stitch_sheets`**: Only used in **R06** (failed), suggesting it may be optional unless `assembled_plan` is missing.  
- **`build_wall_footprints`**: Fails if `room_boundaries` are not present (e.g., **R06**), but this is enforced by the dependency on `trace_rooms`.

---

#### **Key Constraints**
- **Order Sensitivity**: Steps like `cut_openings` must follow `resolve_door_positions`.  
- **Inventory Checks**: Submission is only valid if all required outputs (e.g., `door_positions`, `walls_with_openings`) are confirmed.  
- **No Repeats**: Reusing completed steps (e.g., `extrude_walls`) voids the order if inputs are missing.  

This skill prioritizes minimal steps by leveraging pre-existing outputs and enforcing dependencies to avoid voiding the work order.