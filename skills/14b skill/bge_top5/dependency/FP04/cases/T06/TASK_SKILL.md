<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rules**  
1. **Calibrate Assembled Plan First**: `calibrate_mosaic` must precede wall-axis extraction (`extract_wall_axes`) to ensure metric consistency.  
2. **Axis Processing Sequence**:  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` (creates `wall_network`).  
   - `trace_rooms` requires `wall_network` to define room boundaries.  
3. **Door Position Dependency**: `resolve_door_positions` needs `room_boundaries` (from `trace_rooms`) and `assembled_plan` (from starting_stock).  

**Applicability**  
- This sequence was validated in trajectory **R01** for target "Door-position table."  
- All steps were executed without voiding the candidate, confirming the workflow's validity for this deliverable.  

**Unresolved Cases**  
- **Untested Possibility**: Whether `calibrate_east_sheet`/`calibrate_west_sheet` could substitute for `calibrate_mosaic` if `assembled_plan` were absent.  
- **Evidence Rules Out**: No need for `build_wall_footprints`, `extrude_walls`, or `cut_openings` for this task, as they are unrelated to door-position derivation.  

**Alternative Explanations**  
- The `assembled_plan` in starting_stock may have implicitly included calibrated metrics, bypassing separate fragment calibration.  
- `resolve_door_positions` might accept `wall_axes` directly, but trajectory R01 required `room_boundaries` as an intermediate.  

**Cited Trajectory**: R01 (steps 1–7, outcome: `task_success`).
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Wall Model Construction Workflow

**Established Rules from Observations (Trajectory R08):**  
- **Prerequisite Dependency Chain**:  
  `stitch_sheets` → `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → **`extrude_walls`** → **`cut_openings`** → **`resolve_door_positions`** → `publish`.  
  *Observations confirm that `resolve_door_positions` failed when attempted before `extrude_walls` and `cut_openings` (steps 1–6). The required output `walls_with_openings` depends on `cut_openings`, which was never executed in this trajectory.*  

- **Critical Missing Link**:  
  The trajectory omitted **`extrude_walls`** (produces `wall_solids`) and **`cut_openings`** (produces `walls_with_openings`), which are required to generate the deliverable. The attempt to call `resolve_door_positions` (step 6) failed because it likely depends on `wall_solids` (from `extrude_walls`) to locate openings in model coordinates.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled Out**:  
  - `resolve_door_positions` cannot be executed without prior completion of `extrude_walls` and `cut_openings`.  
  - The trajectory’s failure confirms that skipping `extrude_walls`/`cut_openings` invalidates the workflow for `walls_with_openings`.  

- **Untested**:  
  - Whether reordering `resolve_door_positions` after `cut_openings` would succeed.  
  - Whether alternative paths (e.g., using `build_wall_footprints` instead of `extrude_walls`) could achieve `walls_with_openings`.  

**Alternative Explanations Preserved**:  
- The failure in step 6 might also stem from incomplete calibration (e.g., missing `calibrate_east_sheet`/`calibrate_west_sheet` before `stitch_sheets`), but these were not explicitly ruled out by the observations.  
- The dependency graph for `resolve_door_positions` remains partially unresolved; it could theoretically depend on `assembled_plan` or `metric_mosaic` instead of `wall_solids`.  

**Applicability**:  
This skill applies to tasks requiring `walls_with_openings` in workflows involving fragmented drawings. Future steps must prioritize completing `extrude_walls` → `cut_openings` before attempting to resolve door positions or publish.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Model Completion

**Supported Rules**  
- **Required Operations**: To deliver `complete_model`, both `floor_slabs` and `walls_with_openings` must be present in the inventory.  
  - `floor_slabs` is produced by `build_floor_slabs` (confirmed in trajectory R09, step 5).  
  - `walls_with_openings` requires:  
    1. `extrude_walls` (produces `wall_solids`)  
    2. `cut_openings` (applied to `wall_solids` with `door_positions`).  
  - These steps were **untested** in trajectory R09, leading to `publish` rejection (observed in step 7).  

**Applicability**  
- The trajectory confirms that `resolve_door_positions` (step 6) is insufficient without `extrude_walls` and `cut_openings`.  
- The evidence **rules out** completing the deliverable without `walls_with_openings`, but does **not confirm** whether `extrude_walls` and `cut_openings` are the only valid path (alternative workflows untested).  

**Unresolved Cases**  
- No evidence confirms whether `extrude_walls` depends on `wall_network` (produced in step 3) or if `cut_openings` requires `door_positions` (produced in step 6).  
- Trajectory R09 does not test if `assembled_plan` or `metric_mosaic` (starting_stock) could bypass steps like `extract_wall_axes` or `split_intersections`.  

**Cited Observations**  
- Trajectory R09 failed `publish` despite having `floor_slabs` and `door_positions` (step 6), confirming `walls_with_openings` was missing.  
- Process score stagnated at 0.6, indicating incomplete deliverable requirements.  

**Preserved Alternatives**  
- Other workflows (e.g., reordering `resolve_door_positions` before `extrude_walls`) remain untested.  
- No rule excludes using `wall_footprints` (unmentioned in trajectory) as an alternative to `wall_network`.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Model Assembly Workflow

**Supported Rules**  
1. **Wall Network Initialization**: `weld_endpoints` must precede wall footprint operations to establish connected wall segments (`wall_network`).  
   - Observed in trajectory R10: `weld_endpoints` (step 1) generated `wall_network`, enabling subsequent `build_wall_footprints` (step 2).  

2. **Wall Solids Dependency Chain**:  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` is required to generate `walls_with_openings`.  
   - Trajectory R10 confirmed this sequence (steps 2 → 3 → 7), with `wall_solids` (step 3 output) serving as input for `cut_openings` (step 7).  

3. **Room Boundaries and Floor Slabs**:  
   - `trace_rooms` (step 4) must occur after `extrude_walls` to define room enclosures, enabling `build_floor_slabs` (step 5) to align slabs with room boundaries.  

4. **Door Positioning**:  
   - `resolve_door_positions` (step 6) requires `wall_solids` (from step 3) and `room_boundaries` (from step 4) to map openings accurately.  

**Applicability**  
- This workflow applies when starting_stock includes `assembled_plan`, `split_axes`, and `wall_axes` (as in R10).  
- Assumes `metric_mosaic` and `source_sheets` are pre-calibrated, avoiding need for `calibrate_east_sheet`/`calibrate_west_sheet`.  

**Unresolved Cases**  
- **Alternative Sequences**: Could `trace_rooms` be deferred until after `cut_openings`? Trajectory R10 does not test this.  
- **Redundant Steps**: Are `split_axes`/`wall_axes` required for `build_floor_slabs`? The trajectory assumes they are pre-existing but does not validate their necessity for slab generation.  

**Evidence**  
- Trajectory R10 (success): Confirmed dependencies for `complete_model` via the observed sequence.  
- Failed episodes (not shown) might reveal conflicts if `cut_openings` is attempted without `door_positions` or if `weld_endpoints` is skipped.  

**Preservation of Alternatives**  
- Other calibration steps (e.g., `calibrate_mosaic`) are not tested here and may be optional depending on starting_stock.  
- Reordering `resolve_door_positions` and `cut_openings` might be valid if door data is precomputed.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Floor-Plan Model Assembly Workflow

**Supported Rules**  
1. **Floor and Wall Construction Sequence**:  
   - *Build floor slabs* (`build_floor_slabs`) must precede wall operations to establish the base structure.  
   - *Extrude walls* (`extrude_walls`) requires prior wall footprints (`build_wall_footprints`) and wall axes (`extract_wall_axes`), which are inferred from the starting_stock.  

2. **Door Opening Integration**:  
   - *Resolve door positions* (`resolve_door_positions`) must occur before *cutting openings* (`cut_openings`) to ensure accurate placement in wall solids.  

3. **Publication Requirements**:  
   - The deliverable `complete_model` requires `floor_slabs` and `walls_with_openings` in the inventory. These are confirmed in trajectory **R16** (steps 1–5) before submission via `publish`.  

**Applicability**  
- This workflow applies to tasks requiring room floors, walls, and scheduled openings. Starting_stock elements like `assembled_plan`, `wall_network`, and `split_axes` (from trajectory R16) bypass redundant preprocessing.  

**Unresolved Cases**  
- **Order Flexibility**: While `build_wall_footprints` and `extrude_walls` are sequential here, the rules do not confirm if `resolve_door_positions` could precede `cut_openings` in alternate configurations.  
- **Dependency Gaps**: No evidence rules out whether `metric_mosaic` or `room_boundaries` (from starting_stock) directly influence the success of `walls_with_openings`.  

**Citations**  
- Trajectory **R16** confirms that completing `build_floor_slabs`, `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings` enables valid submission.  
- The process_score progression (0.166 → 1.0) validates these steps as required for `complete_model`.
</trajectory_skill>