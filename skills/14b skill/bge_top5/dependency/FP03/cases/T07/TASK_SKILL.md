<trajectory_skill id="R05">


### Provisional Skill: Wall Opening Preparation Workflow

**Supported Rule:**  
To deliver `walls_with_openings`, **extrude_walls** must be executed first to generate `wall_solids` from `wall_footprints` (observed in trajectory R05). This is followed by **resolve_door_positions** to locate openings, then **cut_openings** to finalize the output. Submission via **publish** is valid only when `walls_with_openings` is confirmed in inventory.

**Applicability:**  
- **Required dependencies**: `wall_footprints` (starting_stock) → `extrude_walls` → `wall_solids` → `resolve_door_positions` → `cut_openings` → `walls_with_openings`.  
- **Irrelevant steps**: `trace_rooms` and `split_intersections` (not required for this deliverable, though they may be used in other workflows).  

**Unresolved Cases:**  
- **Untested possibility**: Could `wall_network` (from starting_stock) bypass `extrude_walls`? Evidence does not rule this out, but trajectory R05 explicitly used `extrude_walls`, implying it may be mandatory for this task.  
- **Evidence rules out**: Reusing `wall_footprints` directly without `extrude_walls` (as `walls_with_openings` requires 3D solids, not 2D footprints).  

**Trajectory Reference:**  
- R05: `extrude_walls` (step 1) → `resolve_door_positions` (step 3) → `cut_openings` (step 4) successfully produced `walls_with_openings`.  

**Alternative Explanations Preserved:**  
- Other workflows may use `stitch_sheets` or `calibrate_mosaic` if deliverables require metric alignment, but these were not needed here.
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

<trajectory_skill id="R18">


### Provisional Skill: Floor-Plan Model Assembly

**Established Rules from Observations (Trajectory R18):**  
1. **Required Sequence for `complete_model`:**  
   - `build_floor_slabs` (creates `floor_slabs`) must precede `publish`.  
   - `build_wall_footprints` → `extrude_walls` (produces `wall_solids`) → `resolve_door_positions` → `cut_openings` (produces `walls_with_openings`) are required for wall construction with openings.  
   - All artifacts (`floor_slabs`, `walls_with_openings`) must be in `available_outputs` before `publish` is valid.  

2. **Starting Stock Utilization:**  
   - Pre-existing outputs like `assembled_plan`, `wall_network`, and `room_boundaries` were reused without reprocessing.  
   - No need to repeat operations already in `starting_stock` (e.g., `split_axes`, `east_metric`).  

3. **Dependency Order:**  
   - `extrude_walls` depends on `build_wall_footprints`.  
   - `cut_openings` depends on `resolve_door_positions` and `wall_solids`.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `calibrate_mosaic` or `stitch_sheets` are required if `assembled_plan` were missing (not applicable here, as it was in `starting_stock`).  
- **Ruled Out:** Repeating operations like `build_wall_footprints` (already in `starting_stock`) would void the candidate.  

**Alternative Explanations:**  
- If `wall_solids` were missing, `extrude_walls` would be required.  
- `resolve_door_positions` might be reordered after `cut_openings` in some configurations, but this trajectory confirms the observed sequence.  

**Applicability:**  
This skill applies to tasks requiring `complete_model` with floors and walls with openings, given a `starting_stock` containing `assembled_plan`, `wall_network`, and `room_boundaries`.
</trajectory_skill>