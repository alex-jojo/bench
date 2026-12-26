<trajectory_skill id="R03">


### Skill: Floor Slab Construction Sequence  
**Applicability**: When starting with `assembled_plan`, `metric_mosaic`, `source_sheets`, and `wall_axes`, the sequence `split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` is required to produce `floor_slabs` for publication.  
**Observations**:  
- Trajectory R03 confirms this sequence works:  
  - `split_intersections` (step 1) and `weld_endpoints` (step 2) create `split_axes` and `wall_network`, enabling `trace_rooms` (step 3) to generate `room_boundaries`.  
  - `build_floor_slabs` (step 4) directly produces the required output `floor_slabs`, which is then published (step 5).  
- **Untested Possibility**: Alternative paths (e.g., skipping `split_intersections` or `trace_rooms`) might exist but are not validated here.  
- **Ruled Out**: Missing steps like `split_intersections` or `trace_rooms` would prevent `floor_slabs` generation, as shown by the trajectory’s dependency chain.  
**Note**: This sequence is confirmed for the given context but does not establish a universal rule. Other workflows may vary based on starting stock or deliverable requirements.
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

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rules:**  
1. **Door Position Resolution → Room Tracing → Floor Slabs → Wall Footprints → Wall Extrusion → Openings Cut → Publication**  
   - Resolving door positions (`resolve_door_positions`) and tracing rooms (`trace_rooms`) must precede building floor slabs (`build_floor_slabs`) and wall footprints (`build_wall_footprints`).  
   - Extruding walls (`extrude_walls`) requires wall footprints and room boundaries.  
   - Cutting openings (`cut_openings`) depends on wall solids and door positions.  
   - Publication (`publish`) requires all prior steps to complete the `complete_model`.  

**Applicability:**  
Valid for trajectories where starting_stock includes `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, and `wall_network`.  

**Unresolved Cases:**  
- Alternative sequences (e.g., extruding walls before resolving door positions) may exist but are not tested here.  
- The dependency between `stitch_sheets`/`calibrate_east_west` and other steps is unexplored in this instance.  

**Observations:**  
- Trajectory R10 confirms this sequence works for the target deliverable.  
- No irreversible failures occurred, and publication was accepted.  

**Caveats:**  
- This rule is provisional; other workflows might succeed under different conditions.  
- Missing inputs (e.g., `source_sheets`) do not invalidate the sequence but may affect broader tasks.  

**Cited Evidence:**  
- Trajectory R10 (steps 1–7) demonstrates the sequence’s validity.  
- All outputs are available for publication, aligning with the required `complete_model`.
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