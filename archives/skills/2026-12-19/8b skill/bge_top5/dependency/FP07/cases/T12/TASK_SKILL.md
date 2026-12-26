<trajectory_skill id="R01">


### Provisional Skill: Floor Slab Construction Workflow  
**Supported Rules:**  
1. **Sequence Dependency:** Building floor slabs (`build_floor_slabs`) requires prior completion of room boundary tracing (`trace_rooms`) and wall footprint construction (`build_wall_footprints`). This is evidenced by trajectory R01, where `trace_rooms` (step 6) and `build_wall_footprints` (step 5) precede `build_floor_slabs` (step 7).  
2. **Intermediate Steps:** The workflow necessitates assembling sheets (`stitch_sheets`), extracting wall axes (`extract_wall_axes`), splitting intersections (`split_intersections`), and welding endpoints (`weld_endpoints`) to form a coherent wall network (`wall_network`). These steps are validated in R01, where these tools are executed sequentially to enable subsequent operations.  
3. **Calibration Prerequisite:** The starting stock includes pre-calibrated fragments (`east_metric`, `west_metric`), suggesting that calibration (`calibrate_east_sheet`, `calibrate_west_sheet`) is not required in this instance. However, this does not rule out its necessity in other cases.  

**Unresolved Cases:**  
- **Extrusion Necessity:** The trajectory does not involve `extrude_walls` or `cut_openings`, yet floor slabs are completed. This implies that wall footprints alone may suffice in some scenarios, but alternative workflows involving extruded walls or openings might exist.  
- **Alternative Calibration Paths:** While pre-calibrated sheets are used here, other instances might require explicit calibration steps (e.g., `calibrate_mosaic`) to align fragments.  

**Observations:**  
- Trajectory R01 successfully completes the task without irreversible failures, confirming the validity of the sequence.  
- The `publish` tool is applied only after `floor_slabs` is generated, ensuring all required outputs are present.  

**Applicability:** This workflow applies to instances with pre-calibrated fragments and where wall footprints and room boundaries are directly derivable from the plan. It does not generalize to cases requiring extrusion or additional calibration.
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

<trajectory_skill id="R19">


### Skill: Completing the Floor-Plan Model  
**Supported Rules:**  
1. **Extrude walls** (`extrude_walls`) and **cut openings** (`cut_openings`) are required to generate `wall_solids` with scheduled door openings.  
2. **Build floor slabs** (`build_floor_slabs`) is necessary to fulfill the "room floors" requirement in the target deliverable.  
3. **Resolve door positions** (`resolve_door_positions`) must precede `cut_openings` to ensure openings are correctly placed in model coordinates.  

**Applicability:**  
These steps are critical for the `complete_model` deliverable, as evidenced by the rejection of the final publication in trajectory R19. The missing outputs `wall_solids`, `walls_with_openings`, and `floor_slabs` were not generated, and `door_positions` were absent from the inventory before submission.  

**Unresolved Cases:**  
- The trajectory did not use `calibrate_mosaic` or `trace_rooms`, which might be alternative paths to achieve the target, but their necessity is undetermined.  
- The order of `extrude_walls` and `build_floor_slabs` could vary without affecting the outcome, as no feedback rules out such flexibility.  

**Citations:**  
- Trajectory R19's publication rejection (step 7) confirms the absence of required artifacts (`wall_solids`, `walls_with_openings`, `floor_slabs`).  
- The starting stock lacked `east_metric` initially, but it was added via `calibrate_east_sheet` (step 1), highlighting the need for calibration steps before assembling the plan.  

**Alternative Explanations:**  
- The absence of `resolve_door_positions` might not always invalidate the model, but in this case, the lack of door positions directly correlates with the incomplete state of `walls_with_openings`.  
- The use of `build_wall_footprints` instead of `extrude_walls` suggests a potential deviation from the standard workflow, but no evidence rules out its validity in other contexts.
</trajectory_skill>