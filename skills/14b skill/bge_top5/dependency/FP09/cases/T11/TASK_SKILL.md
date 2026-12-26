<trajectory_skill id="R02">


### Provisional Skill: Floor Slab Construction Workflow

**Supported Rules**  
- **Calibration Dependency**: To produce `assembled_plan`, both `east_metric` (via `calibrate_east_sheet`) and `west_metric` (from starting_stock) are required.  
- **Axis Processing Chain**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` is a confirmed sequence to generate `room_boundaries`, a prerequisite for `build_floor_slabs`.  
- **Publication Requirement**: `publish` is valid only when `floor_slabs` is in the inventory, confirmed by the final step in trajectory R02.

**Applicability**  
This sequence applies to work orders requiring `floor_slabs` from enclosed rooms, given starting_stock includes `west_metric` and source_sheets. The steps assume no prior calibration of `metric_mosaic` or door positioning (`door_positions`), which were not required here.

**Unresolved Cases**  
- **Alternative Paths**: Untested whether `trace_rooms` could bypass `weld_endpoints` if `wall_network` is inferred directly from `split_axes`.  
- **Redundancy**: Evidence does not rule out skipping `split_intersections` if `wall_axes` are already non-intersecting.  

**Citations**  
- Trajectory R02 confirms the workflow from `calibrate_east_sheet` to `publish`.  
- Observations show `room_boundaries` are necessary for `build_floor_slabs` (step 6 → 7).  

**Note**  
This skill is provisional; a single trajectory does not establish universal dependencies.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Build Floor Slabs After Room Boundaries Are Traced

**Supported Rule**:  
If room boundaries are identified (`room_boundaries`), then `build_floor_slabs` must be executed to generate floor slabs before final publication. This step is required to fulfill the deliverable "room floors and walls with all scheduled door openings."

**Applicability**:  
Observed in trajectory **R03**, where `trace_rooms` (step 2) produced `room_boundaries`, but `build_floor_slabs` was never executed. The publication attempt failed, indicating that `floor_slabs` (or equivalent) were missing from the inventory. The required output `complete_model` likely depends on both `floor_slabs` and `walls_with_openings`.

**Unresolved Cases**:  
- Whether `floor_slabs` is strictly required for `complete_model` (alternative: `room_boundaries` might suffice for floor inference).  
- Whether `build_floor_slabs` depends on other untested prerequisites (e.g., `wall_footprints` or `room_boundaries` alone).

**Evidence**:  
- Trajectory **R03** confirms that `trace_rooms` → `room_boundaries` (step 2) precedes wall construction but does not trigger floor slab generation.  
- Publication failed despite `walls_with_openings` being present (step 5), implying `floor_slabs` were missing.  

**Untested Possibility**:  
- `build_floor_slabs` might be optional if `room_boundaries` implicitly define floor geometry. However, this is not confirmed by the evidence.  

**Action Plan**:  
After `trace_rooms` (step 2), execute `build_floor_slabs` to ensure `floor_slabs` are in the inventory before calling `publish`.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Room Floor Slab Fabrication Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms, the following sequence is required:  
1. **Stitch drawing fragments** (`stitch_sheets`) to assemble a unified plan.  
2. **Extract wall axes** (`extract_wall_axes`) and **split intersections** (`split_intersections`) to define structural geometry.  
3. **Weld endpoints** (`weld_endpoints`) to form a connected wall network.  
4. **Trace room boundaries** (`trace_rooms`) using the wall network.  
5. **Build floor slabs** (`build_floor_slabs`) based on identified room boundaries.  
6. **Publish** once `floor_slabs` is confirmed in inventory.  

**Applicability:**  
This workflow is valid for work orders targeting `floor_slabs` when starting with fragmented inputs (`east_metric`, `west_metric`, `source_sheets`). The trajectory **R11** confirms this sequence succeeds with 7 steps and 1 publication call.  

**Unresolved Cases:**  
- **Untested possibilities:** Alternative paths (e.g., calibrating fragments first via `calibrate_east_sheet`/`calibrate_west_sheet`) are not ruled out but untested in this case.  
- **Evidence rules out:** Directly building slabs without tracing rooms (`trace_rooms`) is invalid, as `room_boundaries` is a required input for `build_floor_slabs` (per trajectory R11's step 6).  

**Alternative Explanations:**  
Other workflows might exist if additional calibration steps (`calibrate_mosaic`) or wall footprint construction (`build_wall_footprints`) are required, but these are not confirmed here.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Sequential Processing**:  
   - *build_floor_slabs* must precede *extrude_walls* (observed in R18: floor slabs created before wall solids).  
   - *resolve_door_positions* must precede *cut_openings* (door positions resolved before openings were cut in R18).  

2. **Inventory Dependencies**:  
   - *build_wall_footprints* is required to generate *wall_solids* (R18 used wall_footprints → extrude_walls → walls_with_openings).  
   - *assembled_plan* and *wall_network* (from starting_stock) bypass the need for *stitch_sheets* or *weld_endpoints*.  

3. **Publication Requirements**:  
   - *walls_with_openings* and *floor_slabs* are mandatory for *publish* (R18 submitted after both were confirmed).  

**Applicability**  
- This sequence applies when starting_stock includes *assembled_plan*, *wall_network*, and *room_boundaries* (as in R18).  
- *calibrate_east_sheet*/*calibrate_west_sheet* are unnecessary if *east_metric*/*west_metric* are already present.  

**Unresolved Cases**  
- **Untested Possibility**: Could *trace_rooms* or *split_intersections* be skipped if *room_boundaries* and *split_axes* are already in starting_stock?  
- **Evidence-Ruled Out**: *stitch_sheets* is redundant if *assembled_plan* is preloaded (as in R18).  

**Cited Trajectory**  
- R18: Confirmed steps [build_floor_slabs → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → publish] with task_success = true.  

**Alternative Explanations Preserved**  
- Other paths (e.g., using *split_intersections* instead of preloaded *split_axes*) are not invalidated by this trajectory.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor Slab Delivery Workflow

**Supported Rules**  
1. **Required Sequence for Floor Slabs**:  
   - To deliver floor slabs for enclosed rooms, first execute `weld_endpoints` to form a connected wall network (`wall_network`).  
   - Use `trace_rooms` to identify room boundaries (`room_boundaries`) based on the assembled plan.  
   - Apply `build_floor_slabs` to generate the required output (`floor_slabs`).  
   - Confirm all required artifacts (`floor_slabs`, `room_boundaries`, `assembled_plan`) are present before calling `publish`.  

2. **Starting Stock Context**:  
   - Pre-existing outputs (`assembled_plan`, `split_axes`, `wall_axes`, `east_metric`, `west_metric`) were already available, bypassing earlier calibration/stitching steps.  

**Applicability**  
- This workflow applies when the starting stock includes a registered plan (`assembled_plan`) and wall axes data, with the goal of generating room-specific floor slabs.  

**Unresolved Cases**  
- **Untested Possibilities**:  
  - Could `trace_rooms` be deferred until after `build_floor_slabs`? (Not ruled out; this instance’s success does not confirm ordering constraints.)  
  - Might `weld_endpoints` be redundant if `wall_network` already exists in starting_stock? (Unconfirmed; this instance’s starting_stock did not include `wall_network`.)  

**Evidence from Trajectory R20**  
- Observations confirm that `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish` completed the task successfully.  
- The process_score progression (0.25 → 0.5 → 0.75 → 1.0) aligns with completing required operations in sequence.  

**Alternative Explanations**  
- Other sequences (e.g., `split_intersections` → `weld_endpoints`) might achieve the same result but were not tested here.  
- The absence of `calibrate_mosaic` or `stitch_sheets` in the workflow suggests the starting_stock already provided a calibrated, assembled plan.
</trajectory_skill>