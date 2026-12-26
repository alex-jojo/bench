<trajectory_skill id="R01">


### Provisional Skill: Floor Slab Construction Workflow

**Established Rules:**  
1. **Assemble fragments first**: Stitching sheets (`stitch_sheets`) is required to create `assembled_plan` before wall-axis extraction.  
2. **Wall-axis pipeline**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` is necessary to generate `room_boundaries`, which directly enables `build_floor_slabs`.  
3. **Final delivery**: `publish` requires `floor_slabs` and all intermediate outputs (e.g., `room_boundaries`, `wall_footprints`) to be confirmed in inventory.  

**Observations from R01:**  
- Starting stock (`east_metric`, `west_metric`, `source_sheets`) required `stitch_sheets` to assemble the plan.  
- `trace_rooms` depended on `wall_footprints`, which required `weld_endpoints` (dependent on `split_axes` from `extract_wall_axes`).  
- `build_floor_slabs` succeeded only after `room_boundaries` were confirmed.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested**: Alternative paths (e.g., skipping `split_intersections` or reordering `weld_endpoints`/`build_wall_footprints`) are not validated here.  
- **Ruled out**: No evidence supports bypassing `stitch_sheets` or `trace_rooms` for `floor_slabs`.  

**Limitations:**  
This trajectory does not confirm whether partial workflows (e.g., using pre-assembled `assembled_plan`) or alternative calibration steps (e.g., `calibrate_mosaic`) could achieve the same result.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Wall Model Construction Workflow

**Supported Rules**  
1. **Required Sequence for Wall Openings**:  
   To deliver `walls_with_openings`, the trajectory confirms the necessity of:  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `resolve_door_positions` → `cut_openings`  
   These steps were executed in this order and earned cumulative rewards, confirming their interdependence.  

2. **Submission Dependency**:  
   `publish` is only valid when `walls_with_openings` is confirmed in `available_outputs`, as seen in step 8.  

3. **Starting Stock Utilization**:  
   Pre-existing `assembled_plan`, `wall_axes`, and metric sheets (`east_metric`, `west_metric`) were reused without reprocessing, aligning with the rule to avoid redundant operations.  

**Applicability**  
- This sequence applies to work orders requiring wall solids with openings, given the same starting_stock.  
- `split_intersections` and `weld_endpoints` are critical for preparing wall networks before extrusion.  

**Unresolved Cases**  
- **Untested Possibilities**: Alternative paths (e.g., reordering `trace_rooms` and `resolve_door_positions`) are not ruled out but untested here.  
- **Resource Constraints**: The trajectory used 7 calls and 7 work units; efficiency under different resource limits is unproven.  

**Cited Evidence**  
- Trajectory R06 (FP07) steps 1–8, with `process_score` progression confirming the sequence’s validity.  
- Final `publish` step (step 8) validated the delivery of `walls_with_openings`.  

**Note**: This skill is provisional; further testing is needed to confirm universal applicability.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Wall Processing Sequence**:  
   - `extrude_walls` (to generate `wall_solids`) must precede `cut_openings` (to create `walls_with_openings`).  
   - Observed in trajectory R10: `extrude_walls` (step 1) → `cut_openings` (step 5).  

2. **Room and Floor Dependencies**:  
   - `trace_rooms` (to produce `room_boundaries`) and `build_floor_slabs` are required to define spatial structure before final publication.  
   - Trajectory R10 confirmed `trace_rooms` (step 2) and `build_floor_slabs` (step 3) as prerequisites for `publish`.  

3. **Door Positioning**:  
   - `resolve_door_positions` (to generate `door_positions`) must occur before `cut_openings` to align openings with model coordinates.  
   - Trajectory R10 executed `resolve_door_positions` (step 4) → `cut_openings` (step 5).  

**Applicability**  
- These rules apply when the deliverable requires `complete_model` (room floors + walls with openings).  
- Starting_stock must include `wall_footprints`, `split_axes`, and `assembled_plan` (as in R10) to bypass earlier calibration/stitching steps.  

**Unresolved Cases**  
- **Untested Alternatives**:  
  - Could `calibrate_east_sheet`/`calibrate_west_sheet` be skipped if `east_metric`/`west_metric` are already in starting_stock? (Not ruled out; R10 did not require them.)  
  - Could `weld_endpoints` or `extract_wall_axes` be substituted for `split_axes`? (Unconfirmed; R10 used `split_axes` directly.)  

- **Ruled Out**:  
  - Repeating operations (e.g., rerunning `extrude_walls`) voids the candidate. Trajectory R10 avoided this by using single-use processing.  

**Trajectory Evidence**  
- R10: Steps 1–6 confirmed the sequence: `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish`.  
- Final inventory included all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`).  

**Note**: This skill assumes starting_stock includes pre-calibrated metrics and assembled plans. Alternative workflows (e.g., manual calibration) remain untested.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Floor-Plan Model Completion

**Supported Rules:**  
- **Trace Rooms First:** `trace_rooms` must be executed before `build_floor_slabs` to define room boundaries, as observed in trajectory R16 (step 1).  
- **Build Floor Slabs After Room Boundaries:** `build_floor_slabs` depends on `room_boundaries` (produced by `trace_rooms`) to generate slabs, confirmed in R16 (steps 1–2).  
- **Resolve Door Positions Before Cutting Openings:** `resolve_door_positions` (step 3) is required to locate openings before `cut_openings` (step 4) can modify wall solids.  
- **Publish When Required Outputs Are Complete:** Submission via `publish` succeeds only when `floor_slabs` and `walls_with_openings` are in the inventory (R16 step 5).  

**Applicability:**  
- This sequence applies to work orders targeting `complete_model` with room floors and walls with openings.  
- Assumes `wall_solids` (from starting_stock) are pre-generated, avoiding redundant `extrude_walls`.  

**Unresolved Cases:**  
- **Untested Alternatives:** Could `stitch_sheets` or `calibrate_mosaic` be required if `assembled_plan` were missing? Not ruled out here.  
- **Dependencies on Starting Stock:** If `wall_solids` were absent, `extrude_walls` would be mandatory (not tested in R16).  
- **Order Flexibility:** Could `resolve_door_positions` and `cut_openings` be reordered? Not confirmed; R16’s success depends on their current sequence.  

**Observations from R16:**  
- `trace_rooms`, `build_floor_slabs`, `resolve_door_positions`, and `cut_openings` were sufficient for acceptance.  
- Reuse of `wall_solids` from starting_stock avoided unnecessary processing.  

**Alternative Explanations Preserved:**  
- Other paths (e.g., recalibrating fragments via `calibrate_east_sheet`/`calibrate_west_sheet`) might be valid if `assembled_plan` were incomplete.  
- `split_intersections` or `weld_endpoints` might be required in cases with complex wall networks.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Floor-Plan Assembly Workflow

**Established Rules from Observations (Trajectory R19):**  
1. **Calibration and Assembly Sequence**:  
   - Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching them (`stitch_sheets`) produces an `assembled_plan`, which is required before extracting wall axes (`extract_wall_axes`).  
   - Splitting intersections (`split_intersections`) and welding endpoints (`weld_endpoints`) generates a `wall_network`, which precedes constructing wall footprints (`build_wall_footprints`).  

2. **Publication Requirements**:  
   - The `publish` tool failed because the required `complete_model` output (rooms + walls with openings) was not confirmed. The inventory lacked `floor_slabs` and `walls_with_openings` at submission.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled Out**:  
  - Publishing without `floor_slabs` and `walls_with_openings` is invalid (observed in R19).  
  - Repeating completed operations (e.g., re-calibrating sheets) voids the candidate (per public instructions).  

- **Untested Possibilities**:  
  - Whether `extrude_walls` (to generate `wall_solids`) and `cut_openings` (requiring `door_positions` from `resolve_door_positions`) are mandatory for `walls_with_openings`.  
  - Alternative paths to `complete_model` (e.g., skipping `wall_network` if `wall_footprints` suffice).  

**Constraints and Alternatives**:  
- A single trajectory cannot confirm if `build_wall_footprints` alone satisfies wall requirements or if `extrude_walls` and `cut_openings` are also needed.  
- The `trace_rooms` tool (producing `room_boundaries`) and `build_floor_slabs` may be required for floors but were not executed in R19.  

**Applicability**:  
This skill applies to tasks requiring floor-wall assembly with openings. Future steps should verify if `walls_with_openings` depends on `resolve_door_positions` and `cut_openings`, and whether `floor_slabs` requires `trace_rooms`.
</trajectory_skill>