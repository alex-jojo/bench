<trajectory_skill id="R05">


### Provisional Skill: Wall Openings Workflow  
**Rule**: To produce `walls_with_openings`, the sequence `build_wall_footprints → extrude_walls → cut_openings` is required, assuming `door_positions` and `wall_network` are already available in the starting inventory.  

**Applicability**:  
- **Tested**: The trajectory confirms this sequence works when starting stock includes `door_positions`, `assembled_plan`, `metric_mosaic`, and `wall_network`.  
- **Unresolved**: If `wall_network` is absent, alternative steps (e.g., `weld_endpoints`) might be needed, but this case does not test such scenarios.  

**Observations**:  
- `build_wall_footprints` (step 1) and `extrude_walls` (step 2) generate intermediate outputs (`wall_footprints`, `wall_solids`) critical for `cut_openings` (step 3).  
- `door_positions` (from starting stock) directly feeds into `cut_openings`, validating its pre-existence.  
- The final `publish` action succeeds, confirming the workflow meets the target output `walls_with_openings`.  

**Alternative Explanations**:  
- If `wall_network` were missing, `build_wall_footprints` might not be strictly necessary, but this case relies on its presence.  
- Skipping `extrude_walls` would fail, as `cut_openings` requires `wall_solids` (not `wall_network` or `wall_footprints`).  

**Citation**: Trajectory `R05` (FP10) demonstrates this workflow’s validity under the given conditions.
</trajectory_skill>

<trajectory_skill id="R12">


### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `trace_rooms → build_wall_footprints → extrude_walls → cut_openings` is required. This chain ensures wall solids are generated from footprints and room boundaries before openings are cut.  
**Applicability**: Valid when starting_stock includes `assembled_plan`, `door_positions`, `split_axes`, `wall_axes`, and `wall_network` (as in this case). The `cut_openings` tool depends on `wall_solids` (produced by `extrude_walls`), which in turn requires `wall_footprints` (from `build_wall_footprints`).  
**Unresolved Case**: The role of `door_positions` and `assembled_plan` in this workflow is unspecified; they may influence `cut_openings` but are not directly tested here.  
**Evidence**: Trajectory R12 confirms this sequence works (process_score 1.0, task_success: true). Alternative paths (e.g., skipping `extrude_walls`) are ruled out by the dependency on `wall_solids`.  
**Caveat**: This rule applies to this instance; other workflows may vary.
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