<trajectory_skill id="R01">


### Provisional Skill: Floor Slab Construction Workflow  
**Supported Rule**: To deliver floor slabs for all enclosed rooms, the sequence `calibrate_west_sheet → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` is required.  
**Applicability**: Valid when starting stock includes `east_metric` and `source_sheets`, and the target is `floor_slabs`.  
**Observations**:  
- The trajectory (R01) confirms that calibrating both fragments (`east_metric`, `west_metric`) and stitching them into `assembled_plan` is foundational.  
- Wall axis extraction (`wall_axes`) and splitting intersections (`split_axes`) precede welding endpoints (`wall_network`), which is necessary for room boundary tracing (`room_boundaries`).  
- `trace_rooms` directly enables `build_floor_slabs`, as evidenced by the successful output.  
**Unresolved Cases**:  
- Alternative orderings (e.g., `split_intersections` before `extract_wall_axes`) may exist but are untested.  
- The role of `source_sheets` beyond initial calibration is unspecified.  
**Rule Scope**: This sequence works for the recorded conditions but does not establish an absolute rule for all instances.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Extrude Walls → Trace Rooms → Build Floor Slabs → Resolve Door Positions → Cut Openings → Publish**  
   - The trajectory demonstrates that these steps are required in this order to produce the final deliverable (`complete_model`).  
   - **Observations**:  
     - `extrude_walls` (step 1) generates `wall_solids`, a prerequisite for `cut_openings` (step 5).  
     - `trace_rooms` (step 2) produces `room_boundaries`, a necessary output for defining enclosed spaces.  
     - `resolve_door_positions` (step 4) and `cut_openings` (step 5) are interdependent: door positions guide openings in wall solids.  
     - `build_floor_slabs` (step 3) is executed after wall and room structures are defined.  
     - `publish` (step 6) is the terminal action, validated by the presence of all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`).  

2. **Avoid Unnecessary Calibration Steps**  
   - **Ruled Out**: The trajectory does not use `calibrate_east_sheet`, `calibrate_west_sheet`, or `calibrate_mosaic`, despite the starting stock including `east_metric`, `west_metric`, and `source_sheets`.  
   - **Untested Possibility**: Calibration might be optional in this instance, but its absence does not invalidate the workflow. Alternative explanations (e.g., pre-calibrated inputs) are preserved.  

**Unresolved Cases**:  
- **Alternative Path**: Could `stitch_sheets` or `split_intersections` be required in other scenarios? The trajectory’s success without these tools does not rule out their necessity in different contexts.  
- **Order Flexibility**: Could `trace_rooms` or `build_floor_slabs` be reordered? The trajectory’s sequence suggests dependencies (e.g., walls must exist before floor slabs), but this requires further validation.  

**Applicability**: This skill applies to instances where the target deliverable includes walls with openings, room boundaries, and floor slabs, and where starting stock includes `assembled_plan`, `wall_network`, and `split_axes`.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Building Floor Slabs Requires Room Boundaries  
**Supported Rule**: To produce `floor_slabs`, the intermediate output `room_boundaries` must first be generated via `trace_rooms`. This requires prior steps:  
1. **Split axes** (`split_intersections`) to prepare wall axes.  
2. **Weld endpoints** (`weld_endpoints`) to form a coherent wall network.  
3. **Trace rooms** (`trace_rooms`) to identify enclosed spaces.  

**Observations**:  
- In trajectory `R12`, `room_boundaries` was generated after `split_intersections`, `weld_endpoints`, and `trace_rooms`, enabling `build_floor_slabs` to complete successfully.  
- The sequence is irreversible: omitting `trace_rooms` (or prior steps) would leave `room_boundaries` missing, blocking `floor_slabs` production.  

**Unresolved Cases**:  
- Alternative workflows might exist if `room_boundaries` is derived differently (e.g., from `wall_solids` or `wall_footprints`), but this trajectory rules out such paths.  
- The necessity of `split_intersections` and `weld_endpoints` depends on the initial `wall_axes` availability, which may vary across instances.  

**Applicability**: Valid only when `assembled_plan`, `wall_axes`, and `source_sheets` are present in starting_stock, as in this case.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Completing a Floor-Plan Model  
**Supported Rules:**  
1. **Wall Extrusion and Door Integration**: To achieve a complete model, wall footprints must be extruded into full-height wall solids (`extrude_walls` → `wall_solids`), and door openings must be resolved via `resolve_door_positions` and `cut_openings` to produce `walls_with_openings`.  
2. **Floor Slabs Requirement**: The `build_floor_slabs` tool is mandatory to fulfill the target deliverable of "room floors and walls."  
3. **Sequence Dependency**: The `publish` tool requires all intermediate outputs (`assembled_plan`, `wall_network`, `wall_solids`, `walls_with_openings`, `floor_slabs`) to be present in the inventory.  

**Observations from Trajectory R19:**  
- The trajectory failed at `publish` due to missing outputs: `wall_solids`, `walls_with_openings`, and `floor_slabs`.  
- Steps completed included `stitch_sheets`, `extract_wall_axes`, `split_intersections`, `weld_endpoints`, and `build_wall_footprints`, but critical steps like `extrude_walls`, `resolve_door_positions`, and `build_floor_slabs` were omitted.  

**Untested Possibility vs. Evidence-Ruled Out Cases:**  
- **Untested**: Could `build_wall_footprints` implicitly generate wall solids? The evidence rules this out, as `wall_solids` was not produced.  
- **Ruled Out**: The `publish` tool cannot accept partial outputs. The failure confirms that all required artifacts (e.g., `walls_with_openings`, `floor_slabs`) must be explicitly generated.  

**Alternative Explanations:**  
- The order of operations might allow parallel processing (e.g., calibrating sheets before extruding walls), but the trajectory’s linear approach omitted critical steps.  
- Missing `calibrate_mosaic` could affect alignment, but the `assembled_plan` was already created, suggesting calibration was sufficient.  

**Applicability**: This skill applies to instances where the starting stock includes `source_sheets` and `west_metric`, and the target requires integrated walls, floors, and door openings.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill:  
**Sequence for Generating Floor Slabs**  
To produce `floor_slabs`, the following steps are required in this order:  
1. **`weld_endpoints`** to create `wall_network` (joining wall endpoints into a network).  
2. **`trace_rooms`** to derive `room_boundaries` (identifying enclosed rooms).  
3. **`build_floor_slabs`** using `room_boundaries` to generate the final output.  

**Observations Establish:**  
- The trajectory confirms that this sequence successfully produces `floor_slabs` (step 3) when `room_boundaries` (step 2) and `wall_network` (step 1) are available.  
- The starting_stock included `wall_axes` and `split_axes`, which may inform earlier steps (e.g., `split_intersections` or `extract_wall_axes`), but these were not explicitly used in this instance.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested possibility:** Could `trace_rooms` be performed before `weld_endpoints`? The evidence does not rule this out, as `room_boundaries` might theoretically be derived from `wall_axes` or other inputs.  
- **Ruled out:** Repeating `weld_endpoints` after `floor_slabs` is built would void the candidate (per the "single-use" rule), but this was not attempted in the trajectory.  

**Alternative Explanations Preserved:**  
- The reliance on `room_boundaries` might depend on prior steps like `extract_wall_axes` or `split_intersections`, which were not executed here.  
- The success of this sequence does not preclude other valid workflows (e.g., using `calibrate_mosaic` or `stitch_sheets` if the target required assembled_plan adjustments).  

**Citation:** Trajectory `R20` (FP03) confirms the sequence works under the recorded conditions.
</trajectory_skill>