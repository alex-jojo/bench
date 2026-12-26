<trajectory_skill id="R02">


### Provisional Skill: **Room Floor Slab Workflow**

**Supported Rules**  
- **To deliver floor slabs for enclosed rooms**, the following sequence is required:  
  1. Calibrate the east fragment (`calibrate_east_sheet`) to complete metric data.  
  2. Stitch fragments into an assembled plan (`stitch_sheets`) using existing `west_metric` from starting stock.  
  3. Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to form a coherent wall network.  
  4. Trace enclosed rooms (`trace_rooms`) to define boundaries.  
  5. Use room boundaries to build floor slabs (`build_floor_slabs`).  
  6. Submit via `publish` once `floor_slabs` is confirmed in inventory.  

**Applicability**  
- This workflow applies when the target is **room floor slabs** and the starting stock includes `west_metric` but lacks `east_metric`.  
- The sequence assumes **no prior wall solids or openings** are required (e.g., `cut_openings` or `extrude_walls` are not used here).  

**Unresolved Cases**  
- **Untested possibilities**:  
  - Could `calibrate_west_sheet` have been omitted if `west_metric` was already sufficient?  
  - Could `split_intersections` and `weld_endpoints` be reordered?  
- **Ruled out by evidence**:  
  - Steps involving `door_positions`, `walls_with_openings`, or `metric_mosaic` are unnecessary for this task.  
  - Reusing `wall_footprints` or `room_boundaries` from prior processing is not required here.  

**Trajectory Evidence**  
- **R02** confirms that `floor_slabs` depends on `room_boundaries`, which requires a complete wall network (`wall_network`).  
- `stitch_sheets` and `calibrate_east_sheet` are mandatory to assemble the plan before tracing rooms.  

**Alternative Explanations**  
- If `assembled_plan` were pre-supplied, `calibrate_east_sheet` and `stitch_sheets` might be skipped.  
- A different starting stock (e.g., missing `west_metric`) would require recalibrating both fragments.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Floor Slab Delivery Workflow

**Supported Rules**  
1. **Calibration & Assembly**: To prepare for floor slab generation, both `calibrate_west_sheet` and `calibrate_east_sheet` must be completed to produce `west_metric` and `east_metric`, which are prerequisites for `stitch_sheets` (producing `assembled_plan`).  
2. **Wall Axis Extraction**: `extract_wall_axes` is required to generate `wall_axes` from the `assembled_plan`, enabling subsequent wall network operations.  
3. **Room Boundary Identification**: `trace_rooms` must be executed to derive `room_boundaries` from the wall axes, which is a direct prerequisite for `build_floor_slabs`.  
4. **Publishing Dependency**: The `publish` tool can only succeed when `floor_slabs` is confirmed in the inventory, which depends on completing `trace_rooms` and `build_floor_slabs`.  

**Applicability**  
- The trajectory **R06** demonstrates that publishing failed because `floor_slabs` was not generated (observed in step 4: `available_outputs` lacked `floor_slabs`).  
- The evidence rules out publishing before `build_floor_slabs` is executed.  

**Untested Possibilities**  
- Alternative sequences (e.g., reordering `extract_wall_axes` and `stitch_sheets`) might be valid but were not tested in this trajectory.  
- The role of `wall_network` or `weld_endpoints` in influencing `trace_rooms` remains unexplored.  

**Unresolved Cases**  
- Whether `calibrate_mosaic` or `metric_mosaic` are indirectly required for floor slab accuracy (not tested here).  
- If `door_positions` or `walls_with_openings` affect room boundary detection (no evidence in this case).  

**Action Plan for Future Tasks**  
1. Complete calibration of both drawing fragments (`calibrate_west_sheet`, `calibrate_east_sheet`).  
2. Stitch fragments into an `assembled_plan`.  
3. Extract `wall_axes` and trace rooms to obtain `room_boundaries`.  
4. Build `floor_slabs` using room boundaries.  
5. Submit via `publish` only when `floor_slabs` is confirmed.  

**Trajectory Evidence**  
- **R06**: Failed publication due to missing `floor_slabs`; confirmed dependency on `trace_rooms` and `build_floor_slabs`.  
- **Observation**: `publish` rejected in step 4 despite `assembled_plan` and `wall_axes` being present, establishing that `floor_slabs` is a mandatory pre-condition.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Room Floor Slab Generation Workflow

**Supported Rules & Applicability:**
- **Stitch Sheets First:** Assemble fragmented plans (`stitch_sheets`) before extracting geometric data. Observed in R12: Starting with `source_sheets` + `east_metric`/`west_metric` required `assembled_plan` for downstream operations.
- **Axis Processing Pipeline:**  
  `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms`  
  *R12 confirmed this sequence produced `room_boundaries`, a prerequisite for `build_floor_slabs`.*
- **Publish When Inventory Complete:** Submission (`publish`) succeeds only when `floor_slabs` and all required dependencies (e.g., `room_boundaries`, `wall_network`) are in `available_outputs`. R12 achieved this at step 6.

**Untested Possibilities vs. Ruled-Out Cases:**
- **Untested:** Could `resolve_door_positions` or `cut_openings` be deferred until after `floor_slabs`? Not confirmed here (no evidence of conflict).
- **Ruled Out:** No need for `calibrate_mosaic` or `build_wall_footprints` in this task. R12’s target (`floor_slabs`) did not require full wall modeling or mosaic calibration.

**Alternative Explanations:**  
The order of `split_intersections` and `weld_endpoints` might be reversed if junctions were already resolved in `source_sheets`, but R12’s success depended on the observed sequence. Reordering independent steps (e.g., `inspect` during processing) remains unvalidated.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Floor Slab Construction Dependency

**Supported Rule:**  
To deliver `floor_slabs` for enclosed rooms, the `build_floor_slabs` tool must be executed **after** obtaining `room_boundaries` via `trace_rooms`. This ensures room boundaries are defined before slab generation.

**Applicability from Observations (Trajectory R15):**  
- The required output `floor_slabs` was never produced, as `build_floor_slabs` was not executed.  
- `room_boundaries` (a prerequisite for `build_floor_slabs`) was absent in `available_outputs` at all steps, indicating `trace_rooms` was never run.  
- The submission failed because `floor_slabs` were missing, confirming the deliverable depends on this unexecuted step.  

**Untested Possibility vs. Evidence-Ruled-Out Cases:**  
- **Untested:** Could `room_boundaries` be derived from `assembled_plan` or `wall_network` without `trace_rooms`? (No evidence confirms or denies this.)  
- **Ruled Out:** `trace_rooms` was not executed, and no alternative tool produces `room_boundaries`. The starting_stock lacked this output, making it impossible to bypass `trace_rooms`.  

**Alternative Explanations Preserved:**  
- The trajectory may have assumed `room_boundaries` were already in `starting_stock`, but this is not supported by the provided context.  
- Reordering steps like `trace_rooms` before `build_wall_footprints` might resolve the dependency, but this was not tested.  

**Key Takeaway:**  
`build_floor_slabs` requires `room_boundaries` (from `trace_rooms`). Without explicitly running `trace_rooms`, the deliverable cannot be completed.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Room Floor Slab Delivery Workflow

**Established Rules from Observations (Trajectory R20):**  
1. **Required Output Dependency**: `floor_slabs` (target deliverable) depends on `room_boundaries` (produced by `trace_rooms`).  
2. **Preprocessing Chain**:  
   - `weld_endpoints` (produces `wall_network`) must precede `trace_rooms` to ensure wall connectivity for room boundary detection.  
   - `trace_rooms` must occur before `build_floor_slabs` to define room geometries.  
3. **Inventory Validation**: The starting stock already included `assembled_plan`, `split_axes`, and `wall_axes`, which are prerequisites for `weld_endpoints` and `trace_rooms`.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out**: No need for `extrude_walls` or `cut_openings` in this task (observed in R20).  
- **Untested**: Whether alternative sequences (e.g., `stitch_sheets` → `calibrate_mosaic`) could replace `weld_endpoints` → `trace_rooms` for room boundary inference.  

**Limitations**:  
- A single trajectory cannot confirm universality; other instances may require different preprocessing (e.g., if `wall_axes` were missing).  
- Alternative explanations exist (e.g., `split_axes` might suffice for `trace_rooms` without `weld_endpoints`).  

**Applicability**:  
This workflow applies to tasks requiring `floor_slabs` from an existing `assembled_plan` with preprocessed wall axes. Reuse `weld_endpoints` → `trace_rooms` → `build_floor_slabs` when room boundaries are unconfirmed.
</trajectory_skill>