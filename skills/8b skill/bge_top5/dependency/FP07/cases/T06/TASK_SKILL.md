<trajectory_skill id="R03">


### Provisional Skill: Door Position Resolution via Wall Network and Axes  
**Supported Rules**:  
1. **Dependency Chain**: To resolve door positions (`door_positions`), the following must be completed in sequence:  
   - `split_intersections` (to create `split_axes`)  
   - `weld_endpoints` (to form `wall_network`)  
   - `build_wall_footprints` (to generate `wall_footprints`)  
   - `trace_rooms` (to derive `room_boundaries`)  
   - `resolve_door_positions` (final step producing output).  
   *This sequence aligns with the observed trajectory (R03) where each step’s output was a prerequisite for the next.*  

2. **Calibration Independence**: Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or stitching sheets (`stitch_sheets`) is **not required** for this task, as the starting stock already includes `assembled_plan` and `wall_axes`.  

**Unresolved Cases**:  
- **Alternative Order**: Could `trace_rooms` or `build_wall_footprints` be reordered without compromising the final output? The evidence does not test this, so the current sequence remains provisional.  
- **Tool Redundancy**: The `stitch_sheets` tool is unused here, but its absence does not invalidate the workflow since `assembled_plan` was already available.  

**Observations**:  
- The trajectory (R03) achieved success by strictly following the dependency chain, with each step incrementing the `process_score` by 1/5 (5 required operations).  
- The `resolve_door_positions` tool was validly applied after `wall_network` and `room_boundaries` were produced, confirming their necessity for locating openings.  

**Applicability**: This skill applies to tasks requiring door position tables where `assembled_plan`, `wall_axes`, and `source_sheets` are preexisting. It does not generalize to cases missing these inputs or requiring calibration steps.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: **Door Position Resolution Dependency**  
**Applicability:** When the target deliverable requires `door_positions` and the inventory includes `assembled_plan`, `split_axes`, or `wall_axes`, the missing step is resolving door positions via `resolve_door_positions` before publication.  

**Observations:**  
- Trajectory R07 failed to produce `door_positions`, which was the required output for the task.  
- Steps completed included `stitch_sheets`, `extract_wall_axes`, and `split_intersections`, but none generated `door_positions`.  
- The final `publish` action was rejected due to missing `door_positions`.  

**Untested Possibility:**  
The untested possibility is that `resolve_door_positions` must be executed after `split_intersections` to locate openings in model coordinates. This step was omitted in the trajectory.  

**Evidence Rules Out:**  
The evidence rules out the possibility that `door_positions` could be derived from earlier steps (e.g., `assembled_plan` or `split_axes`), as these tools do not produce the required output.  

**Alternative Explanations:**  
- If `resolve_door_positions` were executed, it might have generated `door_positions`, but this was not tested in the trajectory.  
- The failure could also stem from missing prior steps (e.g., `trace_rooms` or `extrude_walls`), but the trajectory does not include such steps.  

**Note:** This skill is provisional and applies only to cases where `door_positions` is explicitly required. A single example cannot establish a universal rule.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Door Position Resolution Dependency  
**Supported Rule**: To generate `door_positions`, the sequence `extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → trace_rooms → resolve_door_positions` must be executed in order. This chain ensures wall network integrity and room boundaries are defined before door placement.  
**Applicability**: Valid for trajectories where `assembled_plan`, `east_metric`, and `west_metric` are present in starting_stock.  
**Observations**:  
- Trajectory R12 successfully achieved `door_positions` via this sequence, with all intermediate steps producing required outputs (`wall_axes`, `split_axes`, `wall_network`, `wall_footprints`, `room_boundaries`).  
- The final `publish` action was accepted, confirming the deliverable met requirements.  
**Unresolved Cases**:  
- Alternative orderings (e.g., `trace_rooms` before `build_wall_footprints`) may or may not work; this trajectory does not test such possibilities.  
- No evidence rules out other dependencies (e.g., `calibrate_mosaic` or `extrude_walls`) for door position resolution.  
**Caveat**: This sequence is provisional; further testing is required to confirm universal validity.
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

<trajectory_skill id="R20">


### Provisional Skill: Door Position Resolution Dependency  
**Rule:** To deliver `door_positions`, the workflow requires first creating a `wall_network` via `weld_endpoints`, then constructing `wall_footprints`, tracing `room_boundaries`, and finally resolving door positions with `resolve_door_positions`. This sequence ensures spatial alignment between walls and openings.  

**Observations Establish:**  
- In trajectory **R20**, the successful completion of `weld_endpoints` (step 1) produced `wall_network`, a prerequisite for `resolve_door_positions` (step 4).  
- The dependency chain `weld_endpoints → build_wall_footprints → trace_rooms → resolve_door_positions` was valid, as evidenced by the availability of intermediate outputs (`wall_network`, `wall_footprints`, `room_boundaries`) before step 4.  
- The final `publish` action accepted `door_positions` as the required deliverable, confirming the workflow’s correctness for this instance.  

**Untested Possibility:**  
An alternative sequence might skip `trace_rooms` or reorder `build_wall_footprints` before `weld_endpoints`, but the evidence here rules out such deviations. This instance does not test whether `wall_footprints` alone could suffice for door positioning.  

**Unresolved Case:**  
If `wall_network` were missing, `resolve_door_positions` would fail. However, this trajectory confirms that `wall_network` is sufficient when combined with `wall_footprints` and `room_boundaries`. Other configurations (e.g., using only `wall_solids` or `split_axes`) remain untested.
</trajectory_skill>