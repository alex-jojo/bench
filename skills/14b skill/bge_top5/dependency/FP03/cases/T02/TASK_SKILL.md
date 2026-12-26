<trajectory_skill id="R03">


### Provisional Skill: Door Position Resolution Workflow

**Observed Dependencies (from trajectory R03):**
- **Calibration prerequisites**: `calibrate_east_sheet` and `calibrate_west_sheet` must complete before `stitch_sheets` to assemble a unified plan (`assembled_plan`).  
- **Wall network pipeline**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` generates `wall_network` and `room_boundaries`, which are required for accurate door positioning.  
- **Door resolution dependency**: `resolve_door_positions` requires `assembled_plan`, `wall_network`, and `room_boundaries` to compute `door_positions`.  

**Evidence-Based Rules:**  
- ✅ `door_positions` can only be generated after `assembled_plan`, `wall_network`, and `room_boundaries` are confirmed in inventory.  
- ❌ Repeating prior operations (e.g., re-running `calibrate_east_sheet`) voids the candidate, as seen in the irreversible failure rule.  

**Unresolved Alternatives:**  
- The trajectory assumes `stitch_sheets` requires both `east_metric` and `west_metric` (from starting_stock). It is unclear if partial calibration (e.g., only `west_metric`) could suffice.  
- The order of wall processing steps (`split_intersections` vs. `weld_endpoints`) may be reorderable if dependencies are met, but this was not tested.  

**Submission Triggers:**  
- `publish` is valid only when `door_positions` is in inventory, alongside all intermediate artifacts.  

**Caveat:**  
A single trajectory cannot confirm universal rules (e.g., "always calibrate both fragments first"). Alternative paths (e.g., skipping `trace_rooms`) remain untested.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Extrude Walls First**: `extrude_walls` must precede operations requiring wall solids (e.g., `cut_openings`). Observed in trajectory R09, where `extrude_walls` generated `wall_solids` (needed for later door-cutting).  
2. **Room Boundaries Dependency**: `trace_rooms` must occur before `build_floor_slabs` to define room boundaries for slab creation. Trajectory R09 confirmed this sequence: `trace_rooms` → `build_floor_slabs`.  
3. **Door Positioning Precedence**: `resolve_door_positions` must precede `cut_openings` to locate openings in model coordinates. Trajectory R09 executed this order, enabling `cut_openings` to produce `walls_with_openings`.  

**Applicability**  
- **Required for `complete_model`**: All steps (`extrude_walls`, `trace_rooms`, `build_floor_slabs`, `resolve_door_positions`, `cut_openings`) are necessary to fulfill the deliverable.  
- **Inventory Check**: If `wall_solids`, `room_boundaries`, `door_positions`, and `walls_with_openings` are confirmed in inventory, `publish` is valid.  

**Unresolved Cases**  
- **Alternative Sequences**: Could `trace_rooms` be deferred until after `extrude_walls`? Uncertain; trajectory R09 used `trace_rooms` before `extrude_walls`, but dependencies may vary.  
- **Unused Tools**: Tools like `weld_endpoints` or `split_intersections` were not required here (starting_stock already included `wall_network` and `split_axes`).  

**Evidence**  
- Trajectory R09 confirmed the sequence:  
  `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish`.  
- Observations ruled out reusing `stitch_sheets` or recalibrating fragments (starting_stock already included `assembled_plan`, `east_metric`, `west_metric`).  

**Note**: A single trajectory cannot confirm universal rules. Reordering steps (e.g., `trace_rooms` after `extrude_walls`) may be valid in other contexts.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rule:**  
To deliver `door_positions` in model coordinates, the following sequence is required:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to resolve axis crossings.  
3. **Weld endpoints** (`weld_endpoints`) to form continuous wall networks.  
4. **Trace rooms** (`trace_rooms`) to identify enclosed boundaries.  
5. **Resolve door positions** (`resolve_door_positions`) using the processed geometry.  

**Applicability:**  
- **Starting prerequisites:** `assembled_plan`, `east_metric`, `west_metric` (supplied in starting_stock).  
- **Inventory requirements:** All intermediate outputs (`wall_axes`, `split_axes`, `wall_network`, `room_boundaries`) must be confirmed before invoking `resolve_door_positions`.  

**Unresolved Cases:**  
- **Untested possibility:** Could `resolve_door_positions` bypass earlier steps (e.g., use raw `assembled_plan` directly)?  
- **Ruled out:** No evidence supports skipping `extract_wall_axes` or `weld_endpoints` for this task.  

**Observations from Trajectory R11:**  
- All steps earned rewards, confirming their necessity for this instance.  
- `publish` succeeded only after `door_positions` was confirmed in inventory.  

**Alternative Explanations Preserved:**  
- Other workflows (e.g., using `calibrate_mosaic` first) are not excluded by this evidence.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules & Dependencies**  
1. **Wall Footprint → Extrusion → Door Positioning**:  
   - `build_wall_footprints` (step 1) must precede `extrude_walls` (step 2) to generate `wall_solids`, which are required for `resolve_door_positions` (step 5) and `cut_openings` (step 6).  
   - *Observation*: Trajectory R14 confirmed this sequence enabled `walls_with_openings` (available after step 6).  

2. **Room Boundaries → Floor Slabs**:  
   - `trace_rooms` (step 3) produces `room_boundaries`, which likely informs `build_floor_slabs` (step 4).  
   - *Observation*: `floor_slabs` were completed after room boundaries were established.  

3. **Publication Requirements**:  
   - Final submission via `publish` (step 7) required `floor_slabs` (step 4) and `walls_with_openings` (step 6), along with pre-existing `assembled_plan` and `split_axes` from starting_stock.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**: Whether `stitch_sheets` or `calibrate_mosaic` could substitute for pre-existing `assembled_plan` (starting_stock).  
- **Ruled Out**: No need for `calibrate_east_sheet`/`calibrate_west_sheet` (starting_stock already included `east_metric`/`west_metric`).  

**Alternative Explanations**  
- The order of `trace_rooms` (step 3) and `build_floor_slabs` (step 4) might be flexible if `room_boundaries` are already inferred from `wall_network` (starting_stock).  
- `split_intersections` (not used) could potentially replace `split_axes` in starting_stock, but this was not tested here.  

**Applicability**  
This skill applies to instances requiring `complete_model` with room floors and walls-with-openings, given pre-assembled plans and metrics. Reuse of starting_stock outputs avoids redundant processing.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Wall Model with Openings

**Supported Rule**:  
To deliver `walls_with_openings`, perform the following sequence:  
1. **Build wall footprints** (`build_wall_footprints`) to establish foundational geometry.  
2. **Extrude walls** (`extrude_walls`) to create full-height solids.  
3. **Resolve door positions** (`resolve_door_positions`) to map openings in model coordinates.  
4. **Cut openings** (`cut_openings`) using the resolved positions to finalize the wall structure.  
5. **Publish** the result once `walls_with_openings` is confirmed in inventory.  

**Applicability**:  
- This sequence was validated in trajectory **R16** (observed steps 1–5).  
- Starting stock included `wall_network` and `split_axes`, but `walls_with_openings` was missing, requiring the above steps.  
- The order ensures dependencies are met: `extrude_walls` requires `wall_footprints`, and `cut_openings` depends on `wall_solids` and `door_positions`.  

**Unresolved Cases**:  
- **Untested possibility**: Could `resolve_door_positions` be deferred until after `cut_openings`? (Not ruled out; depends on whether door data is static.)  
- **Evidence rules out**: Reusing `wall_solids` from prior steps (trajectory explicitly built them via `extrude_walls`).  

**Alternative Explanations**:  
- If `door_positions` were precomputed in starting stock, `resolve_door_positions` could be skipped.  
- Other paths (e.g., using `stitch_sheets` or `calibrate_mosaic`) are unrelated to this deliverable.  

**Observation**:  
Trajectory R16 confirmed that the sequence completes the task with 5 steps and 12 work units. No conflicts arose from reusing `wall_network` or `split_axes` from starting stock.
</trajectory_skill>