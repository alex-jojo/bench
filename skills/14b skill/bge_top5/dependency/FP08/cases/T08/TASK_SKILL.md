<trajectory_skill id="R02">


### Provisional Skill: Floor Slab Generation from Assembled Plan

**Supported Rules**  
1. **Wall Network Dependency**: To generate `floor_slabs`, first derive `wall_network` via the sequence:  
   `extract_wall_axes` → `split_intersections` → `weld_endpoints` (Trajectory R02 Steps 1–3).  
2. **Room Boundaries Requirement**: `trace_rooms` must execute after `wall_network` to produce `room_boundaries`, which are required for `build_floor_slabs` (Step 5 → Step 6).  
3. **Publish Condition**: Submission via `publish` succeeds only when `floor_slabs` is in confirmed inventory (Step 7).  

**Applicability**  
This sequence applies to tasks requiring floor slabs from an assembled plan (`assembled_plan` in starting_stock). The trajectory confirms that `metric_mosaic` and `source_sheets` are non-essential for this path.  

**Unresolved Cases**  
- **Untested Alternatives**: Calibration of fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or mosaic calibration (`calibrate_mosaic`) were not required here but are not ruled out for other scenarios.  
- **Reordering Risk**: While steps 1–3 (axis processing) are ordered in this case, the rules do not confirm whether `split_intersections` could precede `weld_endpoints` in other contexts.  

**Observations**  
- Trajectory R02 confirms `floor_slabs` is achievable without recalibrating fragments (starting_stock already includes `metric_mosaic`).  
- Evidence rules out direct generation of `floor_slabs` without prior `room_boundaries` (Step 5 is mandatory).  

**Alternative Explanations**  
- If `assembled_plan` were missing, `stitch_sheets` might be required first.  
- `build_wall_footprints` (Step 4) may be optional if `wall_network` suffices for `trace_rooms`, but this trajectory includes it as a redundant step.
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

<trajectory_skill id="R12">


### Provisional Skill: Floor Slab Delivery Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms (`floor_slabs`), the following dependencies must be satisfied:  
1. **`trace_rooms`** requires **`wall_footprints`** and **`wall_network`** (produced by `weld_endpoints`).  
2. **`build_floor_slabs`** requires **`room_boundaries`** (from `trace_rooms`).  
3. **`publish`** requires **`floor_slabs`** in the confirmed inventory.  

**Applicability:**  
- Starting stock includes `assembled_plan`, `split_axes`, and `wall_axes`, but not `wall_footprints` or `wall_network`.  
- Trajectory R12 demonstrates the sequence:  
  `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs` → `publish` (accepted).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `extrude_walls` or `cut_openings` could be omitted if door positions are irrelevant to floor slabs.  
- **Ruled Out:** Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or the mosaic (`calibrate_mosaic`) are unnecessary for this task, as `metric_mosaic` is already in starting stock.  

**Residual Uncertainty:**  
A single trajectory cannot confirm if `weld_endpoints` is strictly required (e.g., could `wall_footprints` be derived from `wall_axes` directly?). Alternative paths involving `split_intersections` or `resolve_door_positions` remain unvalidated.  

**Cited Evidence:**  
- Trajectory R12 steps 1–5, observations confirming `floor_slabs` and `room_boundaries` as prerequisites for publication.  
- Starting stock excludes `wall_footprints` and `wall_network`, necessitating their explicit construction.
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

<trajectory_skill id="R15">


### Provisional Skill: **Build Floor Slabs After Room Boundaries**

**Observations from Trajectory R15**  
- The required output `floor_slabs` was never generated.  
- `trace_rooms` (step 2) produced `room_boundaries`, which likely defines room geometry needed for slab creation.  
- The `build_floor_slabs` tool (unexecuted) is the only operation producing `floor_slabs`.  
- Submission failed because `floor_slabs` was absent from `available_outputs`.  

**Supported Rule**  
To deliver `floor_slabs`, execute `build_floor_slabs` **after** obtaining `room_boundaries` via `trace_rooms`.  

**Untested Possibilities**  
- Could `wall_footprints` (in starting_stock) alone suffice for `build_floor_slabs`?  
- Might `split_axes` or `wall_network` also contribute to slab generation?  

**Evidence-Ruled-Out Cases**  
- `extrude_walls`, `cut_openings`, and `resolve_door_positions` do not produce `floor_slabs`.  
- `publish` failed due to missing `floor_slabs`, confirming it is a required deliverable.  

**Alternative Explanations**  
- If `build_floor_slabs` requires additional inputs (e.g., `wall_solids` or `metric_mosaic`), they were not validated here.  
- The task might require reordering steps (e.g., `build_floor_slabs` before `cut_openings`).  

**Applicability**  
This rule applies to work orders targeting `floor_slabs` when `room_boundaries` are available. Further testing is needed to confirm input dependencies.
</trajectory_skill>