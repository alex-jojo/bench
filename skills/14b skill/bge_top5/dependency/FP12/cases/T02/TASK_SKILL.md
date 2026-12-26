<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rules**  
1. **Calibration Prerequisite**: To process the assembled plan, calibrate the mosaic (`calibrate_mosaic`) must first be executed. This generates `metric_mosaic`, which is required for subsequent wall-axis extraction.  
   - *Applicability*: Confirmed in trajectory R01, where `calibrate_mosaic` was the first step.  
   - *Unresolved*: Whether `metric_mosaic` is strictly necessary if `assembled_plan` is already calibrated (not tested here).  

2. **Wall Network Dependency**: `resolve_door_positions` requires prior completion of:  
   - `split_axes` (via `split_intersections` on `wall_axes`),  
   - `wall_network` (via `weld_endpoints` on `split_axes`),  
   - `room_boundaries` (via `trace_rooms`).  
   - *Applicability*: Trajectory R01 successfully resolved door positions after these steps.  
   - *Unresolved*: Whether `room_boundaries` is strictly required for door positioning (not explicitly tested here).  

3. **Submission Condition**: Use `publish` only when `door_positions` is in the inventory.  
   - *Applicability*: Trajectory R01 submitted successfully after `resolve_door_positions` generated `door_positions`.  

**Untested Possibilities**  
- Could `calibrate_east_sheet`/`calibrate_west_sheet` replace `calibrate_mosaic` if source sheets are uncalibrated?  
- Might `resolve_door_positions` bypass `trace_rooms` if room boundaries are inferred from `wall_network` alone?  

**Evidence-Ruled-Out Cases**  
- Repeating prior steps (e.g., re-running `calibrate_mosaic`) voids the candidate (trajectory R01 did not attempt this).  
- Publishing without `door_positions` is invalid (trajectory R01 only published after confirming its presence).  

**Trajectory Reference**  
- *R01* confirmed the sequence: `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `resolve_door_positions` → `publish`.  

**Alternative Explanations**  
- The order of `split_intersections` and `weld_endpoints` might be flexible if wall-axis topology is pre-validated.  
- `metric_mosaic` might be a byproduct of `calibrate_mosaic` rather than a direct input for later steps.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Model Assembly Workflow

**Supported Rules:**
- To deliver `walls_with_openings`, the sequence **`extrude_walls` → `resolve_door_positions` → `cut_openings`** is required.  
  - *Observation R05*: These steps were executed in order, producing `wall_solids`, `door_positions`, and finally `walls_with_openings` (confirmed in `available_outputs` before `publish`).  
- `extrude_walls` depends on prior wall network data (e.g., `wall_footprints`, `wall_network` in `starting_stock`).  
  - *Observation R05*: `wall_footprints` and `wall_network` were present in `starting_stock`, enabling `extrude_walls` without prior calibration or stitching steps.  

**Applicability:**  
- This workflow applies when `wall_footprints`/`wall_network` are pre-existing (as in R05) and the target is `walls_with_openings`.  
- No need to repeat prior steps (e.g., `stitch_sheets`, `calibrate_mosaic`) if their outputs are already in `starting_stock`.  

**Unresolved Cases:**  
- **Untested possibility**: Could `resolve_door_positions` precede `extrude_walls` if door positions are precomputed?  
  - *Evidence*: R05 required `resolve_door_positions` after `extrude_walls`, but this may not be universally necessary.  
- **Evidence rules out**: Repeating `extrude_walls` or `cut_openings` (as they void the candidate).  

**Alternative Explanations Preserved:**  
- The `starting_stock` may have included intermediate outputs (e.g., `wall_network`) from prior unobserved steps (e.g., `weld_endpoints`).  
- A single trajectory (R05) does not confirm that `resolve_door_positions` is strictly required for `cut_openings` in all cases.  

**Trajectory Reference:**  
- R05 confirmed the sequence `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish` with `task_success = true`.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Floor-Plan Model Assembly Workflow

**Supported Rules:**  
1. **Room Boundary Identification First:** `trace_rooms` must precede floor slab construction (`build_floor_slabs`) to define spatial boundaries for flooring.  
2. **Wall Network to Solids Pipeline:** `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` is required to generate walls with openings.  
3. **Publication Dependency:** `publish` is only valid when `floor_slabs`, `walls_with_openings`, and `assembled_plan` are confirmed in inventory.  

**Applicability:**  
- Observed in trajectory **R12** (successful outcome).  
- Starting_stock included `wall_network`, which enabled `extrude_walls` without prior `build_wall_footprints` (suggesting `wall_network` may implicitly satisfy wall footprint requirements).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `split_intersections` or `weld_endpoints` have been used to refine wall axes/network before extrusion? (Not required in this case but not ruled out.)  
- **Evidence-Ruled Out:** Reusing `source_sheets` directly for publication is invalid, as `assembled_plan` and `metric_mosaic` were required for acceptance.  

**Alternative Explanations:**  
- The `wall_network` in starting_stock might have been generated via unstated prior steps (e.g., `stitch_sheets` + `split_intersections`).  
- `resolve_door_positions` could theoretically precede `cut_openings`, but this trajectory confirms the observed order as valid.  

**Caveat:** This sequence is provisional; dependencies may vary across instances.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Wall Model Assembly with Openings

**Supported Rule**:  
To deliver walls with scheduled openings cut, perform the sequence:  
1. `build_wall_footprints` → 2. `extrude_walls` → 3. `resolve_door_positions` → 4. `cut_openings` → 5. `publish`.  

**Applicability**:  
- **Observations**: In trajectory R13, this sequence completed the required output `walls_with_openings` with 4 processing steps and 1 submission, achieving `task_success`. The starting inventory included preprocessed data (`assembled_plan`, `wall_network`, etc.), so no calibration or stitching steps were needed.  
- **Dependencies**: `extrude_walls` requires `wall_footprints` (produced by step 1). `cut_openings` requires `wall_solids` (from step 2) and `door_positions` (from step 3).  

**Unresolved Cases**:  
- **Untested Possibility**: Could `resolve_door_positions` be reordered with `extrude_walls`? The evidence does not rule this out.  
- **Alternative Explanations**: The starting inventory might have included `wall_solids` or `door_positions` implicitly, but the trajectory explicitly shows their production.  

**Evidence Rules Out**:  
- Calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`) were unnecessary here, as the starting stock already included `metric_mosaic` and `assembled_plan`.  

**Note**: This rule applies to this instance but cannot be generalized as an "always" rule without further testing.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Floor-Plan Model Completion

**Supported Rule**:  
To deliver a complete floor-plan model with rooms, walls, and door openings, the sequence `extrude_walls → resolve_door_positions → cut_openings → publish` is effective when starting from an inventory containing `assembled_plan`, `floor_slabs`, `wall_network`, and `split_axes`. This chain produces `walls_with_openings`, which, combined with pre-existing `floor_slabs`, satisfies the required output `complete_model`.

**Applicability**:  
- **Observations**: Trajectory **R19** confirmed that `extrude_walls` (generating `wall_solids`), `resolve_door_positions` (producing `door_positions`), and `cut_openings` (yielding `walls_with_openings`) were necessary to fulfill the deliverable. The `publish` step succeeded only after all required artifacts were present.  
- **Inventory Context**: Pre-existing `assembled_plan`, `floor_slabs`, and `wall_network` (from `starting_stock`) eliminated the need for calibration, stitching, or room-tracing steps.  

**Unresolved Cases**:  
- **Untested Possibilities**: Alternative paths (e.g., reusing `wall_footprints` instead of `extrude_walls`) or different orderings of `resolve_door_positions` and `cut_openings` are not ruled out by this evidence.  
- **Constraints**: This rule applies only when `assembled_plan`, `floor_slabs`, and `wall_network` are already present. If these are missing, calibration (`calibrate_east_sheet`, `calibrate_west_sheet`, `stitch_sheets`) or room-tracing (`trace_rooms`) might be required.  

**Caveat**: A single trajectory cannot establish universal dependencies. This skill is provisional and context-specific to the starting_stock of **R19**.
</trajectory_skill>