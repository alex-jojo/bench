<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution via Sequential Calibration and Wall Network Formation  
**Supported Rules**:  
1. **Calibration First**: `calibrate_mosaic` must precede `extract_wall_axes` and `split_intersections` to establish a metric reference frame.  
2. **Wall Network Dependency**: `resolve_door_positions` requires `wall_network` as input, which depends on `weld_endpoints` (joining endpoints) and `split_intersections` (splitting axes at junctions).  
3. **Publishing Condition**: `publish` is valid only when `door_positions` is in the inventory, confirmed by the `resolve_door_positions` step.  

**Applicability**:  
- This sequence applies to work orders requiring `door_positions` as the target output, starting with `assembled_plan` and `source_sheets` in the inventory.  
- The steps are ordered to ensure metric alignment (`calibrate_mosaic`) before wall geometry processing.  

**Unresolved Cases**:  
- **Alternative Order**: Could `extract_wall_axes` or `split_intersections` be reordered without `calibrate_mosaic`? The evidence rules this out in this instance, as `metric_mosaic` is a prerequisite for `split_intersections`.  
- **Missing Inputs**: If `assembled_plan` were absent, the calibration steps would fail, but this is not tested here.  

**Cited Trajectory**:  
- **R01**: The successful sequence (steps 1–6) confirms the dependency chain and validates the skill.  

**Note**: This skill is provisional; other sequences might work if dependencies are met, but this path is empirically validated.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill:  
**Rule**: To complete a floor-plan model with scheduled door openings, the sequence `extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions → trace_rooms → build_floor_slabs` is necessary, but **cut_openings** must precede `build_floor_slabs` to generate `walls_with_openings`.  
**Applicability**: This rule applies when the starting stock includes `assembled_plan`, `metric_mosaic`, and `source_sheets`, and the target requires `complete_model` with door openings.  
**Unresolved Cases**: The trajectory failed at `publish`, likely due to missing `walls_with_openings` (required for `complete_model`). While `resolve_door_positions` produces `door_positions`, it does not directly create openings in walls.  
**Alternative Explanations**:  
1. The absence of `cut_openings` voids the need for `walls_with_openings`, which is critical for the final model.  
2. The order of operations might require `cut_openings` after `resolve_door_positions` to align openings with wall solids.  
**Cited Evidence**: Trajectory R09’s rejection at `publish` (process_score 0.6) confirms that `walls_with_openings` was absent, ruling out the possibility of completing the model without this step.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: Wall Openings Workflow  
**Supported Rule**: To deliver walls with scheduled openings, execute `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish` in sequence.  
**Applicability**: Valid when starting_stock includes `assembled_plan`, `metric_mosaic`, `room_boundaries`, `split_axes`, `wall_axes`, and `wall_network`. Requires `work_units` ≥ 8 and `remaining_calls` ≥ 5 for this trajectory.  
**Unresolved Case**: The sequence assumes door positions are derived from `resolve_door_positions` after wall solids are extruded. Alternative workflows might prioritize calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) first, but this instance’s success rules out such deviations.  
**Evidence**: Trajectory R18’s process_score (1.0) confirms the workflow’s validity here. Repeating steps or omitting `resolve_door_positions` would void the candidate, as observed in step 4’s output.  
**Caveat**: This sequence is provisional; other instances may require adjustments (e.g., calibrating sheets before extrusion).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Sequential Construction of Floor and Wall Components with Door Openings

**Supported Rules:**  
1. **Dependent Processing Order:**  
   - `build_floor_slabs` and `build_wall_footprints` must precede `extrude_walls` (wall_solids) to establish foundational geometry.  
   - `resolve_door_positions` must occur before `cut_openings` to ensure openings align with modeled door locations.  
   - All intermediate outputs (e.g., `wall_solids`, `door_positions`) are prerequisites for `cut_openings` and final publication.  

2. **Publication Trigger:**  
   - Use `publish` only when `walls_with_openings` and `floor_slabs` are confirmed in the inventory, as these are explicitly required by the work order's `complete_model` target.  

**Observations Establish:**  
- The trajectory validates that the sequence of operations (floor slabs → wall footprints → extruded walls → door positioning → openings) is functionally valid for this instance.  
- The `metric_mosaic` and `assembled_plan` from starting_stock are reused without additional processing, confirming they are not critical to the missing operations in this case.  

**Untested Possibilities:**  
- Alternative workflows might prioritize `stitch_sheets` or `calibrate_east_sheet` earlier, but the evidence here rules out such deviations since the required outputs (`wall_solids`, `door_positions`) were achieved without them.  
- A "never" rule cannot be asserted for `split_intersections` or `weld_endpoints`, as their absence does not invalidate the current sequence.  

**Reservations:**  
- This trajectory does not address scenarios requiring fragmented sheet calibration (`calibrate_east_sheet`, `calibrate_west_sheet`) or room boundary tracing (`trace_rooms`).  
- The reliance on `resolve_door_positions` assumes pre-existing door schedules, which may not generalize to all instances.  

**Applicability:**  
Valid for work orders requiring floor slabs, extruded walls, and door-opening cuts, provided starting_stock includes `assembled_plan`, `metric_mosaic`, and `wall_network`.  

**Citation:**  
Trajectory R19 (FP10) demonstrates the skill's efficacy, with `process_score` reaching 1.0 upon successful publication.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rule:** To deliver a complete floor-plan model, perform operations in the following order:  
1. **Build floor slabs** (`build_floor_slabs`) to generate `floor_slabs`.  
2. **Build wall footprints** (`build_wall_footprints`) to produce `wall_footprints`.  
3. **Extrude walls** (`extrude_walls`) to create `wall_solids` from footprints.  
4. **Cut openings** (`cut_openings`) using `door_positions` to form `walls_with_openings`.  
5. **Publish** (`publish`) only after all artifacts (`assembled_plan`, `metric_mosaic`, `room_boundaries`, `walls_with_openings`, `floor_slabs`) are confirmed.  

**Applicability:** This sequence works when starting_stock includes `assembled_plan`, `door_positions`, `metric_mosaic`, `room_boundaries`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network`.  

**Unresolved Cases:**  
- **Alternative Order:** If `extrude_walls` is skipped, `wall_solids` (required for `cut_openings`) would be missing, invalidating the model.  
- **Untested Possibility:** Could `cut_openings` be performed before `extrude_walls`? The evidence rules this out, as `wall_solids` is a prerequisite for openings.  

**Observation Cite:** Trajectory R20 (FP10) shows all steps succeed in sequence, with `publish` accepted as the final action. This does not establish an "always" rule but confirms the sequence works in this context.
</trajectory_skill>