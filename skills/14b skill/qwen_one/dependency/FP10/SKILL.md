

### Reusable Skill: Floor-Plan Model Assembly

#### **Supported Rules**
1. **Door Position Table (door_positions)**  
   - **Required Steps**:  
     - `split_intersections` → `weld_endpoints` → `resolve_door_positions`  
     - *Prerequisite*: `assembled_plan` and `wall_axes` must be in starting_stock.  
   - **Validation**:  
     - `resolve_door_positions` must succeed before `publish`.  
     - *Counterexample*: R07 failed because `trace_rooms` and `build_floor_slabs` were executed unnecessarily, wasting calls.  

2. **Wall Model (walls_with_openings)**  
   - **Required Steps**:  
     - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `cut_openings`  
     - *Prerequisite*: `assembled_plan` and `door_positions` must be available.  
   - **Validation**:  
     - `cut_openings` must be executed *after* `extrude_walls` (R02 failed by skipping this).  
     - *Counterexample*: R08 failed due to missing `wall_axes` in starting_stock, invalidating `split_intersections`.  

3. **Room Floors (floor_slabs)**  
   - **Required Steps**:  
     - `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`  
     - *Prerequisite*: `assembled_plan` and `wall_axes` must be in starting_stock.  
   - **Validation**:  
     - `trace_rooms` must precede `build_floor_slabs` (R06 failed by publishing before this).  

4. **Complete Model (complete_model)**  
   - **Required Steps**:  
     - Combine rules for `floor_slabs` and `walls_with_openings` (see above).  
     - *Prerequisite*: Both `floor_slabs` and `walls_with_openings` must be confirmed.  
   - **Validation**:  
     - R09 failed because `cut_openings` was skipped, leaving `walls_with_openings` incomplete.  

#### **Unresolved Alternatives**
- **Calibration Order**:  
  - `calibrate_mosaic` (metric_mosaic) is optional unless `assembled_plan` is derived from fragmented sheets (e.g., R08 used `stitch_sheets` first).  
  - *Conflict*: R01 succeeded without `stitch_sheets`, but R08 required it.  

- **Redundant Steps**:  
  - `inspect` is unused in all trajectories, but may be needed to infer missing dependencies (e.g., R07).  

#### **Action Plan**
- **When Target is `door_positions`**:  
  Execute `split_intersections`, `weld_endpoints`, `resolve_door_positions`, then `publish`.  
- **When Target is `walls_with_openings`**:  
  Execute `split_intersections`, `weld_endpoints`, `build_wall_footprints`, `extrude_walls`, `cut_openings`, then `publish`.  
- **When Target is `floor_slabs`**:  
  Execute `split_intersections`, `weld_endpoints`, `trace_rooms`, `build_floor_slabs`, then `publish`.  
- **When Target is `complete_model`**:  
  Combine both `floor_slabs` and `walls_with_openings` workflows, then `publish`.  

**Note**: Always verify starting_stock for required prerequisites (e.g., `wall_axes`, `assembled_plan`) before proceeding.