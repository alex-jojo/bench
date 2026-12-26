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

<trajectory_skill id="R17">


### Provisional Skill: Wall Opening Preparation Workflow

**Supported Rule:**  
To deliver `walls_with_openings`, the required sequence is:  
1. **`extrude_walls`** → produces `wall_solids`  
2. **`resolve_door_positions`** → produces `door_positions` (pre-requisite for cutting openings)  
3. **`cut_openings`** → uses `wall_solids` + `door_positions` to produce `walls_with_openings`  

**Applicability:**  
- Observed in trajectory R17: `extrude_walls` (step 5) successfully generated `wall_solids`.  
- Missing `resolve_door_positions` (untested possibility) and `cut_openings` (required for deliverable).  
- Unnecessary step: `build_floor_slabs` (step 7) does not contribute to `walls_with_openings`.  

**Unresolved Cases:**  
- No evidence confirms whether `resolve_door_positions` depends on prior operations (e.g., `trace_rooms` or `wall_network`).  
- The failure to publish (step 8) was due to missing `walls_with_openings`, not resource exhaustion.  

**Cited Observations:**  
- Trajectory R17: `wall_solids` available after step 5, but `walls_with_openings` never produced.  
- `resolve_door_positions` was not executed, leaving its necessity untested.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Wall Model Construction for Scheduled Openings

**Supported Rule:**  
To deliver `walls_with_openings`, execute the sequence:  
1. **`build_wall_footprints`** (requires no inputs, produces `wall_footprints`)  
2. **`extrude_walls`** (requires `wall_footprints`, produces `wall_solids`)  
3. **`resolve_door_positions`** (requires `wall_solids`, produces `door_positions`)  
4. **`cut_openings`** (requires `wall_solids` and `door_positions`, produces `walls_with_openings`).  

**Applicability:**  
This sequence is valid when starting_stock includes `wall_footprints` (as in R19) or when `build_wall_footprints` is explicitly needed. The required output `walls_with_openings` depends on prior completion of `extrude_walls` and `resolve_door_positions`.  

**Observations from R19:**  
- `build_wall_footprints` was required to generate `wall_footprints` (missing in starting_stock).  
- `extrude_walls` built `wall_solids`, a prerequisite for `resolve_door_positions` and `cut_openings`.  
- `resolve_door_positions` provided `door_positions` to `cut_openings`, which finalized `walls_with_openings`.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `resolve_door_positions` be omitted if openings are pre-defined in `wall_footprints`?  
- **Evidence-Ruled Out:** `cut_openings` cannot proceed without both `wall_solids` and `door_positions` (R19’s success confirms this dependency).  

**Alternative Explanations:**  
If starting_stock already included `wall_solids` and `door_positions`, skipping earlier steps might be viable. However, R19’s trajectory confirms the full sequence is necessary when those artifacts are missing.
</trajectory_skill>