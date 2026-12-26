<trajectory_skill id="R09">


### Provisional Skill for Floor-Plan Model Completion

**Supported Rule:**  
To deliver a complete floor-plan model with rooms and door openings, **trace_rooms** must first define room boundaries, followed by **build_floor_slabs**, **build_wall_footprints**, **extrude_walls**, and **cut_openings** to generate all required components. Final publication succeeds only when all artifacts (`floor_slabs`, `walls_with_openings`, and existing starting_stock items) are confirmed.

**Applicability:**  
- Observed in trajectory **R09**, where sequential execution of these steps (with no repeated or missing inputs) achieved `task_success`.  
- Starting_stock included `assembled_plan`, `door_positions`, and calibration metrics, but required outputs like `floor_slabs` and `walls_with_openings` were explicitly built in order.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `extrude_walls` or `cut_openings` be reordered with other steps (e.g., after `stitch_sheets`)? The evidence does not rule this out.  
- **Ruled Out:** Repeating completed operations (e.g., re-running `build_floor_slabs`) permanently voids the candidate, as per the rules.  

**Alternative Explanations:**  
The trajectory assumes `trace_rooms` is prerequisites for floor slabs, but dependencies between `wall_network`/`wall_axes` and `extrude_walls` remain unverified. Other sequences might work if starting_stock differs.  

Cite: Trajectory **R09** confirms this workflow, but single-example limitations prevent generalizing to all cases.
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

<trajectory_skill id="R16">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules (Confirmed by Trajectory R16):**  
- **`weld_endpoints` → `wall_network`** must precede wall-related operations (e.g., `build_wall_footprints`, `extrude_walls`) to establish connected wall structures.  
- **`resolve_door_positions` → `door_positions`** is required before `cut_openings` to ensure openings align with model coordinates.  
- **`trace_rooms` → `room_boundaries`** is necessary for defining spatial enclosures before building floors (`build_floor_slabs`).  
- **`build_floor_slabs` and `cut_openings`** are final steps for deliverables, requiring prior completion of wall solids (`wall_solids`).  
- **Publication** requires all artifacts: `floor_slabs`, `walls_with_openings`, and `room_boundaries` (implied by trajectory steps).  

**Applicability:**  
This sequence applies when starting with `assembled_plan`, `split_axes`, and `wall_axes` (as in R16's starting_stock). The order ensures dependencies (e.g., wall network before extrusion) are met.  

**Unresolved Cases:**  
- Untested: Whether `calibrate_mosaic` or `calibrate_east/west_sheet` could be omitted if `assembled_plan` is already metric-aligned.  
- Evidence rules out: Reusing `wall_axes` directly for `extrude_walls` without `weld_endpoints` (trajectory R16 voided no steps, implying dependency on `wall_network`).  

**Alternative Explanations:**  
Other trajectories might reorder `trace_rooms` and `resolve_door_positions` if door data is precomputed. However, R16 confirms the above workflow as valid.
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