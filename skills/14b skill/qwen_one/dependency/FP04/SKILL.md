

### Reusable Skill: Floor-Plan Model Assembly and Publication

#### **Rules and Applicability**
1. **Preprocessing Dependencies**  
   - **`calibrate_mosaic`** (if `metric_mosaic` is not in starting_stock).  
   - **`extract_wall_axes` → `split_intersections` → `weld_endpoints`** to form a connected wall network (`wall_network`).  
   - **`trace_rooms`** is required to identify room boundaries (`room_boundaries`) for floor slabs or door positioning.  

2. **Target-Specific Requirements**  
   - **`door_positions`**:  
     - Required: `trace_rooms` + `resolve_door_positions`.  
     - Skip `build_floor_slabs` and `cut_openings` unless required by the deliverable.  
   - **`walls_with_openings`**:  
     - Required: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
   - **`complete_model`**:  
     - Requires **both** `floor_slabs` (via `build_floor_slabs` after `trace_rooms`) and `walls_with_openings` (via the full wall-processing chain).  

3. **Publication Validation**  
   - **Publish only when** the required output (e.g., `door_positions`, `walls_with_openings`, or `complete_model`) is in `available_outputs`.  
   - **Rejects** if dependencies are missing (e.g., R02 failed to publish `walls_with_openings` without `cut_openings`).  

#### **Unresolved Alternatives**  
- **Order flexibility**: Some steps (e.g., `build_wall_footprints` vs. `extrude_walls`) may be reordered if starting_stock includes intermediate outputs, but trajectories show strict dependencies (e.g., `extrude_walls` requires `wall_footprints`).  
- **Redundant calibration**: If `metric_mosaic` is already in starting_stock, `calibrate_mosaic` is unnecessary but harmless (e.g., R03 skipped it).  

#### **Counterexamples**  
- **Failed cases**:  
  - R02: Published `walls_with_openings` without `cut_openings`.  
  - R06: Published `door_positions` without completing `trace_rooms`.  
  - R08: `resolve_door_positions` failed due to incomplete wall network.  
- **Successful cases**:  
  - R01: `door_positions` via `trace_rooms` + `resolve_door_positions`.  
  - R12: `complete_model` via full wall-processing chain + `build_floor_slabs`.  

#### **Action Plan**  
1. Check starting_stock for `assembled_plan`, `metric_mosaic`, and required outputs.  
2. Execute preprocessing steps in order: `extract_wall_axes` → `split_intersections` → `weld_endpoints`.  
3. Use `trace_rooms` to enable floor slabs or door positioning.  
4. For walls_with_openings: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
5. Validate inventory before `publish`.  

**Cited Trajectories**: R01, R02, R03, R12, R14, R19, R20.