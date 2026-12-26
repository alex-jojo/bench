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

<trajectory_skill id="R19">


### Provisional Skill for Floor-Plan Model Completion

**Supported Rule:**  
To deliver the `complete_model` (room floors and walls with door openings), **extrude walls** to generate `wall_solids`, **resolve door positions** (`door_positions`), **cut openings** in walls (`walls_with_openings`), and **build floor slabs** (`floor_slabs`) **before publishing**.  

**Applicability:**  
- Observed in trajectory **R19**: The attempt to `publish` failed after only `wall_footprints` were built. This establishes that **`wall_footprints` alone are insufficient** for the deliverable.  
- The required output `complete_model` likely depends on **`walls_with_openings`** (walls with cut openings) and **`floor_slabs`**, which were not produced in R19.  

**Evidence Rules Out:**  
- Publishing before **`extrude_walls`** (to create `wall_solids`) and **`cut_openings`** (to create `walls_with_openings`) is invalid.  
- The failure in R19 confirms that **`wall_footprints`** are not the final wall state required for the deliverable.  

**Untested Possibility:**  
Whether **`build_floor_slabs`** is strictly required or if `room_boundaries` (from `trace_rooms`) could suffice for floor delivery. However, the task explicitly requests "room floors," which aligns with `floor_slabs`.  

**Alternative Explanations:**  
- The `complete_model` might require **`metric_mosaic`** (from `calibrate_mosaic`), but this was not attempted in R19.  
- The order of operations (e.g., `resolve_door_positions` before `cut_openings`) may vary, but **`door_positions`** must precede `cut_openings`.  

**Trajectory Context:**  
- R19 failed at step 7 (`publish`) due to missing `walls_with_openings` and `floor_slabs`.  
- The process score of 0.5 suggests **3/6 required operations** were completed (e.g., `stitch_sheets`, `split_intersections`, `build_wall_footprints`).  

**Action Plan for Future Tasks:**  
1. After `wall_footprints`, run `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
2. Concurrently, run `build_floor_slabs`.  
3. Confirm all required outputs (`walls_with_openings`, `floor_slabs`) are present before `publish`.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Room Floor Slab Delivery Workflow

**Supported Rule**:  
When the target is *"Deliver the floor slab for every enclosed room"* and the required output is `floor_slabs`, the following sequence is valid:  
1. **`weld_endpoints`** (to form `wall_network` from existing `wall_axes`/`split_axes`).  
2. **`trace_rooms`** (to generate `room_boundaries` from `wall_network`).  
3. **`build_floor_slabs`** (to produce `floor_slabs` using `room_boundaries`).  
4. **`publish`** (once `floor_slabs` is confirmed in inventory).  

**Observations from Trajectory R20**:  
- Starting stock included `assembled_plan`, `split_axes`, and `wall_axes`, implying prior calibration/stitching steps were already completed.  
- `weld_endpoints` and `trace_rooms` were required to derive `room_boundaries`, which was missing initially.  
- `build_floor_slabs` succeeded immediately after `room_boundaries` was available.  
- Submission via `publish` was valid only after `floor_slabs` was confirmed.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled out**: No need for `extrude_walls` or `cut_openings` (not part of the deliverable).  
- **Untested**: Whether `split_intersections` or `extract_wall_axes` could be skipped if `split_axes` is already in starting_stock.  

**Caveats**:  
- This sequence is provisional; a single example cannot confirm universal dependencies.  
- Alternative paths (e.g., reordering `weld_endpoints`/`trace_rooms`) may exist but were not tested here.  

**Applicability**:  
Use this workflow when the deliverable explicitly requires `floor_slabs` and the starting_stock includes `wall_axes`/`split_axes` but not `room_boundaries`.
</trajectory_skill>