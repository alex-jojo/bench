<trajectory_skill id="R01">


### Provisional Skill: Floor Slab Construction Dependency Chain

**Supported Rule**:  
To produce `floor_slabs`, the following steps must be executed in sequence:  
1. **Stitch sheets** (`stitch_sheets`) to create `assembled_plan`.  
2. **Extract wall axes** (`extract_wall_axes`) from the plan.  
3. **Split intersections** (`split_intersections`) to refine axes.  
4. **Weld endpoints** (`weld_endpoints`) to form a wall network.  
5. **Build wall footprints** (`build_wall_footprints`) based on the network.  
6. **Trace rooms** (`trace_rooms`) to identify room boundaries.  
7. **Build floor slabs** (`build_floor_slabs`) using the room boundaries.  

**Applicability**:  
This chain is required when starting stock lacks `wall_footprints`, `room_boundaries`, or `floor_slabs`. The sequence ensures dependencies are met for room boundary detection and slab generation.  

**Unresolved Cases**:  
- If `wall_footprints` or `room_boundaries` are already present, steps 5–6 may be skipped.  
- Alternative workflows might bypass `stitch_sheets` if the `assembled_plan` is pre-existing.  

**Evidence**:  
Trajectory R01 confirms this chain was successful. Missing any step (e.g., omitting `trace_rooms`) would void the `floor_slabs` output, as observed in the `candidate_voided` status of failed attempts.  

**Caveat**:  
This sequence is context-specific to the starting stock (`east_metric`, `west_metric`, `source_sheets`). Other instances with different initial artifacts may require adjustments.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
1. **Extrude walls first** to generate `wall_solids` (required for `cut_openings`).  
2. **Trace rooms** to produce `room_boundaries` (necessary for `build_floor_slabs`).  
3. **Resolve door positions** before cutting openings to ensure accurate `walls_with_openings`.  
4. **Build floor slabs** after room boundaries are defined.  
5. **Publish** only when all artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`, etc.) are available.  

**Applicability:**  
This sequence is valid for work orders requiring a `complete_model` deliverable, given starting stock including `assembled_plan`, `wall_network`, and metric calibrations.  

**Unresolved Cases:**  
- **Alternative order:** Could `split_intersections` or `weld_endpoints` be interleaved? The evidence does not test this.  
- **Dependency gaps:** If `wall_solids` were missing, `cut_openings` would fail, but this trajectory assumes prior steps are complete.  

**Cited Evidence:**  
Trajectory R10 (FP07) successfully completes the task by strictly following this order, with each step’s output directly enabling the next. The terminal `publish` accepts the deliverable, confirming the sequence’s validity for this instance.  

**Note:** This rule is provisional and applies only to the observed conditions. Other workflows may require adjustments.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Building Floor Slabs Requires Room Boundaries and Wall Footprints

**Supported Rules:**  
1. **Sequence Dependency:** To produce `floor_slabs`, the operations `trace_rooms` (to generate `room_boundaries`) and `build_wall_footprints` (to generate `wall_footprints`) must precede `build_floor_slabs`.  
2. **Intermediate Outputs:** The `floor_slabs` output is only valid if `room_boundaries` and `wall_footprints` are present in the inventory.  
3. **Final Publication:** Once `floor_slabs` is generated, the `publish` tool can be used to finalize the work order, as confirmed by the terminal `publication_accepted` status in trajectory R13.  

**Applicability:**  
This sequence applies to work orders requiring `floor_slabs` as the deliverable, provided the starting inventory includes `assembled_plan`, `split_axes`, `wall_axes`, and calibration outputs (`east_metric`, `west_metric`).  

**Unresolved Cases:**  
- **Alternative Paths:** The trajectory does not test whether `build_floor_slabs` could be achieved without `trace_rooms` (e.g., if room boundaries are inferred from other data).  
- **Tool Reordering:** The evidence does not confirm whether steps like `weld_endpoints` or `stitch_sheets` are strictly required for `build_floor_slabs`, though they are used in this instance.  

**Cited Evidence:**  
- Trajectory R13 shows `trace_rooms` (step 3) and `build_wall_footprints` (step 2) precede `build_floor_slabs` (step 4).  
- The `process_score` increments only after each required operation, validating the dependency chain.  
- The terminal `publication_accepted` confirms `floor_slabs` is sufficient for delivery.  

**Ruled Out Possibilities:**  
- Building `floor_slabs` without `room_boundaries` (e.g., skipping `trace_rooms`) is invalid in this context, as the trajectory includes `room_boundaries` as a prerequisite.  
- Reordering steps like `build_floor_slabs` before `trace_rooms` would void the candidate, as seen in the irreversible failure of repeated operations.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Floor-Plan Completion Sequence

**Supported Rules:**  
1. **Trace Rooms First:** `trace_rooms` must precede `build_floor_slabs` to establish room boundaries for slab construction.  
2. **Door Position Resolution:** `resolve_door_positions` must occur before `cut_openings` to ensure openings are correctly located.  
3. **Final Publication:** `publish` requires all intermediate outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) to be present.  

**Applicability:**  
This sequence applies when starting stock includes `assembled_plan`, `wall_solids`, `wall_network`, and `split_axes`, and when the target deliverable is a complete model with door openings.  

**Unresolved Cases:**  
- **Alternative Orders:** Could `build_floor_slabs` be performed after `cut_openings`? The evidence does not rule this out, but the trajectory’s success relies on the tested sequence.  
- **Missing Dependencies:** If `wall_solids` are absent, `extrude_walls` would be required, but this case assumes starting stock includes them.  

**Evidence Rules Out:**  
- Cutting openings without resolved door positions (`door_positions`) is invalid. The trajectory’s `cut_openings` step depends on prior `resolve_door_positions`.  

**Citation:** Trajectory `R16` (FP07) demonstrates this sequence’s validity, but generalization requires further testing.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Floor-Plan Completion Workflow  
**Supported Rules:**  
1. **Calibration and Assembly:** Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching sheets (`stitch_sheets`) are prerequisites for assembling the plan (`assembled_plan`).  
2. **Wall Network Construction:** Extracting axes (`extract_wall_axes`), splitting intersections (`split_intersections`), welding endpoints (`weld_endpoints`), and building wall footprints (`build_wall_footprints`) are required to form a valid wall network (`wall_network`).  
3. **Missing Components:** The trajectory lacks steps to generate floor slabs (`build_floor_slabs`) and wall solids (`extrude_walls`), which are critical for the `complete_model` deliverable.  

**Applicability:**  
- Valid for workflows requiring calibration, assembly, and wall network construction.  
- **Rules Out:** The absence of `build_floor_slabs` and `extrude_walls` directly explains the publication rejection (`process_score = 0.5`), as these steps are necessary for the `complete_model`.  
- **Unresolved Cases:** The order of operations (e.g., whether `resolve_door_positions` or `cut_openings` should precede wall extrusion) remains untested.  

**Observations from Trajectory R19:**  
- `assembled_plan` and `wall_network` were successfully generated but incomplete without floor/wall solids.  
- `publish` failed due to missing `floor_slabs` and `wall_solids`, which are not produced in this trajectory.  

**Alternative Explanations:**  
- The workflow might require additional steps (e.g., `trace_rooms` or `cut_openings`) not included here.  
- The rejection could stem from missing calibration (e.g., `calibrate_west_sheet` was not used, though `west_metric` was in starting stock).  

**Citation:** Trajectory R19 (FP07) demonstrates that calibration, assembly, and wall network construction are sufficient for partial progress but insufficient for final delivery without floor/wall solids.
</trajectory_skill>