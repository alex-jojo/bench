<trajectory_skill id="R05">


### Provisional Skill: Wall Openings Require Extrusion Before Cutting  

**Supported Rules:**  
1. **Extrude Walls First:** To produce `walls_with_openings`, the wall solids (`wall_solids`) must be generated via `extrude_walls` before applying `cut_openings`.  
   - **Applicability:** This is inferred from the absence of `wall_solids` in the trajectory's available outputs (steps 1–6 only include `wall_network`, not `wall_solids`). The `cut_openings` tool requires wall solids as input, which were never created in this instance.  
   - **Unresolved Case:** The trajectory skipped `extrude_walls`, suggesting an untested possibility that `wall_network` could directly enable `cut_openings`. However, the failure at `trace_rooms` (step 7) rules out this alternative, as the candidate was voided, indicating dependency on prior steps.  

2. **Trace Rooms is Irrelevant to Openings:** The `trace_rooms` step (step 7) was unnecessary for the target output `walls_with_openings`.  
   - **Evidence:** The task failed after this step, and the required output `walls_with_openings` was never produced. This confirms that `trace_rooms` is unrelated to the deliverable and does not contribute to the workflow.  

**Alternative Explanations:**  
- **Missing Step:** The trajectory omitted `extrude_walls`, which could have generated `wall_solids` to enable `cut_openings`. This remains untested in this instance but is a logical prerequisite for the target output.  
- **Invalid Path:** Using `trace_rooms` instead of `cut_openings` led to failure, confirming that `trace_rooms` is not part of the correct sequence for this task.  

**Citation:**  
- Trajectory R05: The failure at step 7 (voided candidate) and absence of `wall_solids` in available outputs (steps 1–6) establish that `extrude_walls` was missing. The use of `trace_rooms` instead of `cut_openings` is explicitly ruled out by the task failure.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Wall Openings Workflow  
**Supported Rule**: To deliver walls with scheduled openings, the sequence **split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → trace_rooms → resolve_door_positions → cut_openings** is required. This chain ensures wall networks are formed, solids are generated, and openings are precisely located before cutting.  

**Observations**:  
- The trajectory successfully produced `walls_with_openings` by following this sequence, confirming the interdependency of steps (e.g., `split_intersections` and `weld_endpoints` form the `wall_network`, which is prerequisite for `build_wall_footprints`).  
- The starting stock included `assembled_plan` and calibration outputs (`east_metric`, `west_metric`), which were used to align fragments before processing.  

**Untested Possibility**:  
- Alternative ordering of `trace_rooms` and `resolve_door_positions` might be viable in other cases, but this instance adheres to the shown sequence.  

**Evidence Rules Out**:  
- Skipping `resolve_door_positions` would prevent accurate opening placement, as seen in the trajectory’s success relying on this step.  
- Reusing unprocessed outputs (e.g., `wall_axes` without `split_intersections`) is invalid, as the trajectory’s failure to include such steps would void the candidate.  

**Preserved Alternative**:  
- If `room_boundaries` or `door_positions` are absent, `cut_openings` might fail, but this instance’s success confirms their necessity.  

**Applicability**: Valid for workflows requiring calibrated fragments, wall networks, and precise opening placement. Not universally applicable without calibration or network formation steps.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
1. **Extrude walls first** to generate `wall_solids` (required for subsequent operations like `cut_openings`).  
2. **Trace rooms** after extruding walls to define `room_boundaries` (ensures rooms are identified based on solid wall structures).  
3. **Build floor slabs** after tracing rooms to align `floor_slabs` with room boundaries.  
4. **Resolve door positions** before cutting openings to determine precise locations for `walls_with_openings`.  
5. **Cut openings** using resolved door positions and wall solids to create final wall structures.  
6. **Publish** only after all components (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) are available.  

**Applicability:**  
This sequence is valid for cases where the starting stock includes `assembled_plan`, `wall_network`, and fragmented metrics (`east_metric`, `west_metric`). It assumes the need to extrude walls before modifying them (e.g., cutting openings) and that room tracing depends on solid wall geometry.  

**Unresolved Cases:**  
- **Alternative order:** Could `trace_rooms` be performed before `extrude_walls`? The evidence does not test this, so it remains unverified.  
- **Dependency gaps:** If `wall_solids` were missing, `cut_openings` would fail, but this case confirms the sequence works.  

**Cited Observations:**  
- Trajectory R10 successfully completes the task without irreversible failures, confirming the validity of the sequence.  
- All intermediate outputs (e.g., `wall_solids`, `room_boundaries`, `walls_with_openings`) are produced in the correct order.  

**Note:** This skill is context-specific to the given instance and does not generalize to all possible workflows.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Sequential Processing for Complete Model Assembly**  
**Supported Rules:**  
1. **Room Boundaries Must Precede Floor Slabs:** `trace_rooms` (produces `room_boundaries`) is required before `build_floor_slabs` (produces `floor_slabs`), as `room_boundaries` are a prerequisite for defining floor slab geometry.  
2. **Door Positions Enable Openings:** `resolve_door_positions` (produces `door_positions`) must precede `cut_openings` (produces `walls_with_openings`), as door positions determine where openings are cut in wall solids.  
3. **Integrated Calibration and Assembly:** `stitch_sheets` (produces `assembled_plan`) and calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`) are implicitly required to align fragments, as `assembled_plan` is in the starting stock.  

**Applicability:**  
This sequence applies when the starting inventory includes `assembled_plan`, `wall_axes`, `split_axes`, and wall solids, and the target requires finalizing door openings and floors.  

**Unresolved Cases:**  
- **Alternative Order for Wall Processing:** Could `extrude_walls` (produces `wall_solids`) precede `trace_rooms`? The evidence does not rule this out, as `wall_solids` is in the starting stock.  
- **Dependency on Calibration:** While `assembled_plan` is present, the role of `calibrate_mosaic` (produces `metric_mosaic`) remains untested in this trajectory.  

**Citations:**  
- Trajectory `R16` confirms `trace_rooms → build_floor_slabs → resolve_door_positions → cut_openings → publish` as a valid path.  
- Observations in steps 1–5 validate the necessity of intermediate outputs for subsequent tools.  

**Note:** This skill is instance-specific; other workflows may exist depending on starting stock or tool availability.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill:  
**Sequence for Walls with Openings**  
To produce `walls_with_openings`, the following steps must be executed in sequence:  
1. **Extrude walls** to generate `wall_solids` (via `extrude_walls`).  
2. **Resolve door positions** to determine opening locations (via `resolve_door_positions`).  
3. **Cut openings** in wall solids using resolved positions (via `cut_openings`).  

**Applicability**:  
This sequence is necessary when the target deliverable requires walls with scheduled openings. It assumes the availability of wall footprints (`wall_footprints`) or an assembled plan (`assembled_plan`) to derive wall solids.  

**Unresolved Cases**:  
- The trajectory **R17** failed to execute `extrude_walls` or `resolve_door_positions`, leaving `walls_with_openings` unproduced. This rules out premature publication (as in step 4 of R17).  
- Alternative explanations (e.g., `door_positions` already existing in starting_stock) are **invalidated** by the absence of `door_positions` in `available_outputs` after step 4.  
- The skill does **not** apply if openings are pre-defined in `wall_footprints` (e.g., via `build_wall_footprints`), but this scenario is untested.  

**Citation**:  
Trajectory R17’s failed publication (step 4) confirms that `walls_with_openings` is a prerequisite for submission, and its absence invalidates the deliverable.
</trajectory_skill>