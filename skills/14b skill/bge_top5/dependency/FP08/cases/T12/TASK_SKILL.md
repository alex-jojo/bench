<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Assembly Workflow

**Established Rules from Observations (Trajectory R09):**  
- **Required sequence for walls_with_openings**:  
  `extrude_walls` → `resolve_door_positions` → `cut_openings`  
  *(Evidence: Missing `wall_solids` in starting_stock; `cut_openings` depends on wall_solids, which requires `extrude_walls`)*  

- **Dependency for complete_model**:  
  `walls_with_openings` and `floor_slabs` are required for submission.  
  *(Evidence: Publish failed despite `floor_slabs` and `door_positions`; `walls_with_openings` was never generated)*  

**Untested Possibility**:  
- Could `stitch_sheets` or `calibrate_mosaic` indirectly contribute to wall_solids?  
  *(Unresolved: No evidence links these tools to wall_solids; their outputs (assembled_plan, metric_mosaic) are unrelated to structural geometry)*  

**Evidence-Ruled-Out Cases**:  
- **No**: `build_wall_footprints` alone suffices for walls_with_openings.  
  *(Ruled out: `cut_openings` requires `wall_solids`, which `build_wall_footprints` does not produce)*  
- **No**: `trace_rooms` or `split_intersections` affect wall_solids generation.  
  *(Ruled out: These tools operate on planar axes/room boundaries, not 3D wall geometry)*  

**Alternative Explanations Preserved**:  
- If `extrude_walls` were omitted due to insufficient `wall_axes` (but `wall_axes` was in starting_stock).  
- If `cut_openings` could use `wall_footprints` instead of `wall_solids` (but tool definitions explicitly require wall_solids).  

**Actionable Insight**:  
Always verify `wall_solids` existence before invoking `cut_openings`. If missing, prioritize `extrude_walls` after `weld_endpoints` and `build_wall_footprints`.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Completion Workflow

**Supported Rule:**  
To deliver the complete floor-plan model (`complete_model`), **build floor slabs** (`build_floor_slabs`) and **cut scheduled door openings** (`cut_openings`) are required. These steps depend on:  
- Pre-existing `wall_solids` (from starting_stock).  
- `door_positions` derived via `resolve_door_positions` (which requires `wall_solids` as input).  

**Applicability:**  
- Observed in trajectory **R10** (successful outcome):  
  - `build_floor_slabs` and `cut_openings` were executed, producing `floor_slabs` and `walls_with_openings`, which were present in the final inventory for `publish`.  
  - `resolve_door_positions` was used to locate openings before cutting.  

**Unresolved Cases:**  
- **Untested Possibility:** If `wall_solids` are missing from starting_stock, prior steps like `extrude_walls` (from `wall_network`) might be required.  
- **Evidence Rules Out:** No need for calibration (`calibrate_east_sheet`, `calibrate_west_sheet`) or stitching (`stitch_sheets`) in this instance, as `assembled_plan` and `metric_mosaic` were already in starting_stock.  

**Alternative Explanations:**  
- `trace_rooms` (executed in R10) may not be strictly necessary if `room_boundaries` are already in starting_stock. However, it was included in the successful path, suggesting it may be redundant here but not harmful.  

**Note:** A single trajectory cannot confirm universal dependencies (e.g., whether `trace_rooms` is always required).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules:**  
1. **Wall Network Construction**  
   - *Required:* `weld_endpoints` (produces `wall_network`) must precede wall footprint operations.  
   - *Observation (R13):* `wall_network` was available before `build_wall_footprints` was executed.  

2. **Wall Solids Dependency Chain**  
   - *Sequence:* `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
   - *Observation (R13):* `wall_solids` (from `extrude_walls`) was required for `resolve_door_positions` and `cut_openings`.  

3. **Room Boundaries and Floor Slabs**  
   - *Order:* `trace_rooms` (produces `room_boundaries`) must occur before `build_floor_slabs`.  
   - *Observation (R13):* `room_boundaries` was available prior to `build_floor_slabs`.  

4. **Publication Requirements**  
   - *Final Check:* `publish` requires `floor_slabs` and `walls_with_openings` in confirmed inventory.  
   - *Observation (R13):* Both artifacts were present in `available_outputs` at submission.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `trace_rooms` could be deferred until after `build_floor_slabs` (alternative ordering).  
- **Ruled Out:** No need to recalibrate fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or stitch sheets (`stitch_sheets`) due to `assembled_plan` and `metric_mosaic` already being in `starting_stock`.  

**Unresolved Cases:**  
- No evidence confirms whether `split_intersections` or `extract_wall_axes` are optional when `split_axes` is already in `starting_stock`.  
- No data on whether `inspect` could validate intermediate steps to avoid redundant processing.  

**Cited Trajectory:** R13 (successful task completion).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Floor-Plan Model Completion

**Supported Rules**  
- To deliver `complete_model` (room floors + walls with door openings), **`build_floor_slabs`** and **`cut_openings`** are required.  
- **`cut_openings`** depends on **`resolve_door_positions`** (door positions in model coordinates) and **`wall_solids`** (from `extrude_walls`).  
- **`build_floor_slabs`** requires **`room_boundaries`** (from `trace_rooms`), which was not executed in this trajectory.  

**Applicability**  
- Observed steps in **R18** included `extrude_walls` (producing `wall_solids`) but **not** `cut_openings` or `build_floor_slabs`.  
- The failed `publish` indicates the deliverable required **both** floor slabs and walls-with-openings, which were missing.  

**Unresolved Cases**  
- **Untested possibility**: Could `trace_rooms` (to get `room_boundaries`) have been skipped if `floor_slabs` was inferred from `assembled_plan`?  
- **Evidence rules out**: Reusing `metric_mosaic` or `assembled_plan` directly as floor slabs (no tool maps these to `floor_slabs`).  

**Alternative Explanations**  
- The trajectory might have assumed `room_boundaries` was precomputed, but the starting_stock only included `assembled_plan`, not `room_boundaries`.  
- `resolve_door_positions` was not executed, so `cut_openings` could not proceed even if `wall_solids` existed.  

**Trajectory Evidence**  
- **R18** failed at `publish` despite completing `extrude_walls` (producing `wall_solids`). Missing: `cut_openings` (needs `door_positions` and `wall_solids`) and `build_floor_slabs` (needs `room_boundaries`).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor-Plan Model Completion

**Supported Rules**:  
- To deliver the `complete_model` (room floors and walls with door openings), **build_floor_slabs** and **cut_openings** are required.  
- **cut_openings** depends on **wall_solids** (from **extrude_walls**) and **door_positions** (from **resolve_door_positions**).  
- **resolve_door_positions** must precede **cut_openings** to ensure openings are mapped to wall solids.  
- **publish** is valid only when `floor_slabs` and `walls_with_openings` are confirmed in inventory.  

**Applicability**:  
- Observed in trajectory **R20** (success). Starting from `wall_footprints` and `split_axes`, the sequence **extrude_walls → resolve_door_positions → cut_openings → build_floor_slabs → publish** completed the deliverable.  
- **wall_network** and **room_boundaries** in starting_stock were unused here, suggesting they are not strictly required for this task.  

**Unresolved Cases**:  
- Untested: Could **build_floor_slabs** be deferred until after **cut_openings**? The evidence does not rule this out.  
- Untested: Could **stitch_sheets** or **calibrate_mosaic** contribute to the deliverable? Not required here, but not explicitly excluded.  

**Evidence**:  
- Trajectory **R20** confirmed that `walls_with_openings` (from **cut_openings**) and `floor_slabs` (from **build_floor_slabs**) were sufficient for publication.  
- Repeating **extrude_walls** or **resolve_door_positions** would void the candidate, per rules.  

**Alternative Explanations**:  
- A single trajectory cannot confirm that other paths (e.g., using **weld_endpoints** first) are invalid.
</trajectory_skill>