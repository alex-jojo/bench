

### Reusable Skill for Floor-Plan Work Orders

#### **Supported Rules**
1. **Assemble Drawing Fragments**  
   - **Action**: `stitch_sheets`  
   - **Prerequisites**: `east_metric`, `west_metric`, `source_sheets`  
   - **Output**: `assembled_plan`  
   - **Applicability**: Required for tasks needing a unified plan (e.g., `door_positions`, `floor_slabs`).  
   - **Example**: Trajectory R01, R03, R06, R12, R18.

2. **Extract and Process Wall Geometry**  
   - **Sequence**:  
     - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints`  
   - **Outputs**: `wall_network`, `wall_footprints`  
   - **Purpose**: Prepares wall data for room tracing and slab/wall generation.  
   - **Example**: Trajectory R01, R03, R06, R12, R18.

3. **Identify Rooms and Boundaries**  
   - **Action**: `trace_rooms`  
   - **Prerequisite**: `wall_network`  
   - **Output**: `room_boundaries`  
   - **Purpose**: Required for `floor_slabs` and `complete_model`.  
   - **Example**: Trajectory R01, R03, R06, R12, R18.

4. **Generate Floor Slabs**  
   - **Action**: `build_floor_slabs`  
   - **Prerequisite**: `room_boundaries`  
   - **Output**: `floor_slabs`  
   - **Purpose**: Required for tasks targeting `floor_slabs` or `complete_model`.  
   - **Example**: Trajectory R01, R13, R18.

5. **Prepare Walls with Openings**  
   - **Sequence**:  
     - `extrude_walls` → `resolve_door_positions` → `cut_openings`  
   - **Outputs**: `walls_with_openings`  
   - **Purpose**: Required for `walls_with_openings` or `complete_model`.  
   - **Example**: Trajectory R06, R10, R14, R16.

6. **Publish When All Required Outputs Are Met**  
   - **Submission Prerequisites**:  
     - For `floor_slabs`: `floor_slabs` must be present.  
     - For `walls_with_openings`: `walls_with_openings` must be present.  
     - For `complete_model`: Both `floor_slabs` and `walls_with_openings` must be present.  
   - **Example**: Trajectory R01 (success), R02 (failure: missing `walls_with_openings`), R06 (success).

---

#### **Unresolved Cases**
- **Optional Steps**:  
  - `calibrate_east_sheet`/`calibrate_west_sheet` may be skipped if `east_metric`/`west_metric` are already in `starting_stock`.  
  - `extrude_walls` is sometimes skipped if `wall_solids` are already present (e.g., R04, R06).  

- **Ambiguity in Order**:  
  - `build_floor_slabs` can be done before or after `resolve_door_positions` (see R01 vs. R06).  
  - `trace_rooms` may not strictly require `wall_footprints` (e.g., R13 succeeded without it).

---

#### **Counterexamples**
- **Failed Publication**:  
  - **R02**: Published without `walls_with_openings` (only `wall_solids`).  
  - **R04**: Published without `walls_with_openings` (only `wall_solids`).  
  - **R07**: Published without `room_boundaries` or `wall_footprints`.  

- **Irreversible Failures**:  
  - **R05**: `trace_rooms` failed due to missing `wall_network` (no prior `weld_endpoints`).  
  - **R11**: `resolve_door_positions` failed due to missing `room_boundaries`.

---

#### **Summary**
Always ensure:  
- `assembled_plan` is created if fragments are split.  
- Wall geometry (`wall_network`, `wall_footprints`) is processed before room tracing.  
- Required deliverables (`floor_slabs`, `walls_with_openings`) are explicitly generated.  
- **Publish only when all required outputs are confirmed in `available_outputs`.**