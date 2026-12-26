<trajectory_skill id="R06">


### Provisional Skill: **Floor Slab Construction Dependency**  
**Supported Rule**: To complete the task of delivering floor slabs for enclosed rooms, the sequence must include calibrating both fragments (`calibrate_west_sheet`), stitching sheets (`stitch_sheets`), extracting wall axes (`extract_wall_axes`), and explicitly building floor slabs (`build_floor_slabs`) before publication.  

**Observations**:  
- The trajectory successfully executed `calibrate_west_sheet`, `stitch_sheets`, and `extract_wall_axes`, producing intermediate outputs (`west_metric`, `assembled_plan`, `wall_axes`).  
- The final `publish` step failed because `floor_slabs`—the required deliverable—was absent from the inventory.  
- The process score incrementally increased with valid steps but plateaued at 0.375, confirming the missing critical operation (`build_floor_slabs`).  

**Distinguished Cases**:  
- **Ruled Out**: Publishing without `floor_slabs` is invalid (confirmed by the rejected publication).  
- **Untested Possibility**: Alternative paths (e.g., skipping wall axes extraction) might yield results, but the evidence here prioritizes the sequence involving `extract_wall_axes` as necessary for downstream steps.  

**Unresolved Case**: The absence of `build_floor_slabs` in the trajectory does not definitively prove it is always required, but it is the only missing step in the required output chain. Other steps (e.g., `resolve_door_positions`, `cut_openings`) are unrelated to the floor slab task.  

**Citation**: Trajectory `R06` (FP01) demonstrates that `floor_slabs` must be explicitly generated to satisfy the work order’s target.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rules:**  
1. **Extrude walls** (`extrude_walls`) must precede **resolving door positions** (`resolve_door_positions`) to generate `wall_solids`, which are required for `door_positions` and subsequent `walls_with_openings`.  
2. **Cut openings** (`cut_openings`) depends on both `door_positions` and `wall_solids` to produce `walls_with_openings`.  
3. **Trace rooms** (`trace_rooms`) requires `wall_network` (from starting_stock) and `wall_axes` (from starting_stock) to derive `room_boundaries`, which are needed for `floor_slabs`.  
4. **Build floor slabs** (`build_floor_slabs`) depends on `room_boundaries` and `wall_solids` to produce `floor_slabs`.  
5. **Publish** (`publish`) is valid only when all required outputs (`assembled_plan`, `walls_with_openings`, `floor_slabs`, `room_boundaries`, etc.) are present.  

**Applicability:**  
This sequence is validated by trajectory **R10**, where each step incrementally increases the `process_score` and culminates in a successful publication. The order ensures dependencies are met (e.g., `wall_solids` → `door_positions` → `walls_with_openings`).  

**Untested Possibilities:**  
- Could `trace_rooms` be reordered before `cut_openings`? The evidence does not rule this out, as `room_boundaries` and `walls_with_openings` might be independent in some workflows.  
- Could `calibrate_mosaic` or `stitch_sheets` be used to replace `assembled_plan`? The starting_stock includes `assembled_plan`, so its necessity is untested here.  

**Ruled Out Cases:**  
- Skipping `extrude_walls` would prevent `wall_solids`, which are critical for `cut_openings` and `walls_with_openings`.  
- Reusing `wall_network` (from starting_stock) without `split_axes` or `wall_axes` is invalid, as these are prerequisites for `wall_network` in other contexts.  

**Alternative Explanations:**  
This trajectory may not account for workflows where `calibrate_mosaic` or `stitch_sheets` are used earlier. The skill assumes the given sequence is optimal but does not exclude other valid paths.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Sequential Processing for Floor Slab Generation  
**Supported Rules:**  
1. **Dependent Ordering:** To generate `floor_slabs`, the following sequence is required:  
   `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`.  
   Each step’s output is a prerequisite for the next (e.g., `wall_axes` → `split_axes` → `wall_network` → `room_boundaries`).  
2. **Publication Trigger:** `publish` is valid only when `floor_slabs` is in the inventory and all prior steps are completed.  

**Applicability:**  
This sequence is applicable for work orders requiring `floor_slabs` as the deliverable, provided starting_stock includes `east_metric`, `west_metric`, and `source_sheets`.  

**Unresolved Cases:**  
- **Alternative Paths:** The trajectory assumes a linear workflow; deviations (e.g., parallel processing of `calibrate_mosaic` or `extrude_walls`) may yield different outcomes.  
- **Missing Inputs:** If any intermediate output (e.g., `wall_solids` or `door_positions`) is absent, `build_floor_slabs` may fail, but this is not tested here.  

**Evidence:**  
Trajectory R12 (FP01) confirms success via incremental process_score increases and a publication_accepted terminal state. No irreversible failures occurred, validating the sequence.  

**Caveats:**  
A single successful instance does not confirm this sequence is universally optimal. Other workflows (e.g., calibrating fragments before stitching) may also work but are untested.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Wall Openings Workflow  
**Rule**: To deliver *walls_with_openings*, sequentially execute:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to resolve axis crossings.  
3. **Weld endpoints** (`weld_endpoints`) to form a continuous wall network.  
4. **Build wall footprints** (`build_wall_footprints`) from the network.  
5. **Extrude walls** (`extrude_walls`) to create full-height solids.  
6. **Resolve door positions** (`resolve_door_positions`) to locate openings.  
7. **Cut openings** (`cut_openings`) using resolved positions.  
8. **Publish** (`publish`) the final output.  

**Applicability**: Valid when starting stock includes `assembled_plan`, `east_metric`, `source_sheets`, and `west_metric`. Requires no prior wall solids or openings.  

**Observations**:  
- The trajectory confirms this sequence produces `walls_with_openings` with no irreversible failures.  
- Each step’s output is a prerequisite for the next (e.g., `wall_axes` → `split_axes` → `wall_network`).  
- The final `publish` action is accepted, validating the workflow.  

**Unresolved Cases**:  
- **Alternative paths**: Could `build_wall_footprints` be skipped if footprints are inferred from `assembled_plan`? The evidence does not test this.  
- **Tool redundancy**: `stitch_sheets` or `calibrate_mosaic` are unused here; their necessity for other configurations is untested.  

**Caveat**: This sequence works for this instance but does not generalize to all scenarios (e.g., pre-existing wall solids or different fragment calibration methods).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill:  
**Rule:** To produce `floor_slabs`, first create a wall network via `weld_endpoints`, then trace rooms with `trace_rooms`, and finally execute `build_floor_slabs`.  

**Applicability:**  
This sequence is valid when the starting inventory includes `wall_axes`, `split_axes`, and `assembled_plan`, and the target requires `floor_slabs`. The trajectory confirms this workflow succeeds in the given instance (trajectory R20).  

**Supported Observations:**  
- `weld_endpoints` (step 1) generates `wall_network`, which is a prerequisite for `trace_rooms` (step 2).  
- `trace_rooms` (step 2) produces `room_boundaries`, directly enabling `build_floor_slabs` (step 3).  
- `build_floor_slabs` (step 3) completes the required output, validated by the publication acceptance (step 4).  

**Unresolved Cases:**  
- Alternative methods to derive room boundaries (e.g., using `wall_solids` or `door_positions`) are untested here.  
- If `wall_network` is absent, `trace_rooms` might fail, but this case assumes the workflow is valid for the given inputs.  

**Caveat:**  
This rule applies to the specific conditions of trajectory R20. Variations in starting stock (e.g., missing `split_axes`) may necessitate different steps.
</trajectory_skill>