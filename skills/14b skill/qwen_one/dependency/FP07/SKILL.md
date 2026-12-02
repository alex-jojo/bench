

### Reusable Skill for FP07 Floor-Plan Tasks

#### **Supported Rules**
1. **Floor Slab Delivery (floor_slabs)**  
   - **Prerequisites**:  
     - `assembled_plan` (via `stitch_sheets` on `east_metric`/`west_metric` and `source_sheets`).  
     - `wall_network` (via `weld_endpoints` after `split_intersections` and `extract_wall_axes`).  
     - `room_boundaries` (via `trace_rooms` on `wall_footprints`).  
   - **Sequence**:  
     `stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs → publish`.  
   - **Success Cases**: R01, R03, R13, R18.  

2. **Wall Model with Openings (walls_with_openings)**  
   - **Prerequisites**:  
     - `wall_solids` (via `extrude_walls` on `wall_footprints`).  
     - `door_positions` (via `resolve_door_positions` after `trace_rooms`).  
   - **Sequence**:  
     `stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → trace_rooms → resolve_door_positions → cut_openings → publish`.  
   - **Success Cases**: R06, R10, R14, R16.  

3. **Door Position Table (door_positions)**  
   - **Prerequisites**:  
     - `room_boundaries` (via `trace_rooms` on `wall_network`).  
   - **Sequence**:  
     `stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → trace_rooms → resolve_door_positions → publish`.  
   - **Success Cases**: R03, R12, R20.  

4. **Complete Model (complete_model)**  
   - **Prerequisites**:  
     - Both `floor_slabs` and `walls_with_openings` must be present.  
   - **Sequence**: Combine steps from Rules 1 and 2, ensuring both deliverables are completed before `publish`.  
   - **Failure Cases**: R02, R09, R19 (missing `floor_slabs` or `walls_with_openings`).  

---

#### **Key Dependencies**
- **`stitch_sheets`** must precede `extract_wall_axes` (requires `assembled_plan`).  
- **`weld_endpoints`** is critical for forming `wall_network`, a prerequisite for `trace_rooms`.  
- **`trace_rooms`** is required for both `floor_slabs` and `door_positions`.  
- **`cut_openings`** depends on `door_positions` and `wall_solids`.  

---

#### **Unresolved Cases**
- **Multiple Paths to `assembled_plan`**:  
  - `stitch_sheets` is required only if `assembled_plan` is not in starting_stock (e.g., R05 failed due to missing `assembled_plan`).  
- **Order Flexibility**:  
  - `extrude_walls` (for `walls_with_openings`) can be placed after `build_wall_footprints` but before or after `trace_rooms` (see R06 vs. R10).  

---

#### **Counterexample Checks**
- **R04**: Failed to publish `walls_with_openings` because `cut_openings` was skipped.  
- **R07**: Failed to publish `door_positions` because `trace_rooms` was not executed.  
- **R15**: Failed to deliver `floor_slabs` due to missing `room_boundaries` (incomplete `trace_rooms`).  

---

**Action Plan**: For future tasks, validate required outputs against dependencies and ensure all prerequisites are completed in the correct order before publishing. Use `inspect` to confirm inventory state if uncertain.