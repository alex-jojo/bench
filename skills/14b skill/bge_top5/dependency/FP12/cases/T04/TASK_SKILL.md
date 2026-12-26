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

<trajectory_skill id="R06">


### Provisional Skill: Wall Model Assembly Workflow

**Supported Rules:**
- **Prerequisite Order:** `stitch_sheets` → `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` (observed in trajectory R06, steps 1–4; failure at step 6 suggests `build_wall_footprints` is not a valid predecessor to `cut_openings`).
- **Inventory Dependency:** `cut_openings` requires `wall_solids` (produced by `extrude_walls`) and `door_positions` (produced by `resolve_door_positions`), both untested in this trajectory.

**Applicability:**
- The trajectory confirms that `build_wall_footprints` cannot be used to generate `walls_with_openings` directly (ruled out by irreversible failure in step 6).
- Untested possibility: `extrude_walls` → `resolve_door_positions` → `cut_openings` may be the correct path to `walls_with_openings`.

**Unresolved Cases:**
- No evidence confirms whether `extrude_walls` or `resolve_door_positions` is required for `cut_openings` (trajectory R06 did not execute these steps).
- Alternative explanations for failure: `build_wall_footprints` might depend on uncalibrated metrics (e.g., `east_metric`/`west_metric`), but this is speculative.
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

<trajectory_skill id="R20">


### Provisional Skill: Floor-Plan Model Completion

**Supported Rule**:  
To deliver a complete floor-plan model with rooms, floors, and walls including scheduled door openings, the required sequence involves:  
1. **`build_wall_footprints`** (to create wall foundations)  
2. **`extrude_walls`** (to generate full-height wall solids)  
3. **`resolve_door_positions`** (to locate openings in model coordinates)  
4. **`cut_openings`** (to finalize wall solids with openings)  
5. **`publish`** (once all required artifacts are confirmed).  

**Applicability**:  
- The starting inventory included `floor_slabs`, `assembled_plan`, and `wall_network`, but `walls_with_openings` was missing. The trajectory explicitly filled this gap by executing the above steps.  
- The `publish` step succeeded only after `walls_with_openings` was produced, confirming it as a required artifact for `complete_model`.  

**Unresolved Cases**:  
- **Untested**: Whether `build_wall_footprints` could be skipped if `wall_network` sufficed (not tested here).  
- **Evidence Rules Out**: Reusing `wall_solids` from prior steps (e.g., `extrude_walls` was required despite `wall_solids` being in starting_stock, implying it was incomplete or outdated).  

**Trajectory ID**: R20  
**Observation**: The process_score increased incrementally with each required operation, peaking at 1.0 upon successful publication.
</trajectory_skill>