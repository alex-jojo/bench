<trajectory_skill id="R03">


### Skill: Resolving Door Positions via `resolve_door_positions`  
**Supported Rule**: When the target output is `door_positions` and the inventory includes `wall_network`, `room_boundaries`, and `assembled_plan`, use `resolve_door_positions` to generate the required output.  
**Applicability**: Valid in trajectories where intermediate steps (e.g., `split_intersections`, `weld_endpoints`, `trace_rooms`, `build_wall_footprints`) have already produced `wall_network`, `room_boundaries`, and `assembled_plan`.  
**Unresolved Cases**:  
- **Alternative Path**: Could `door_positions` be derived without `wall_network` (e.g., via `wall_solids` or `cut_openings`)? The evidence does not rule this out, as the trajectory only demonstrates one valid path.  
- **Dependency Scope**: The necessity of `assembled_plan` for `resolve_door_positions` is inferred here but not explicitly stated in the tool descriptions.  

**Citation**: Trajectory `R03` (FP07) shows `resolve_door_positions` succeeds when `wall_network`, `room_boundaries`, and `assembled_plan` are present. No failures or conflicting paths are observed.  

**Note**: This skill is provisional and applies only to the recorded conditions. Other workflows may exist but are not tested here.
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

<trajectory_skill id="R12">


### Provisional Skill: Door Position Resolution via Wall Network and Room Boundaries

**Supported Rules:**  
1. **Dependency Chain:** `resolve_door_positions` can be executed **after** `weld_endpoints` (produces `wall_network`) and `trace_rooms` (produces `room_boundaries`). This sequence ensures wall connectivity and room enclosures are defined before locating openings.  
   - *Observation:* Trajectory R12 successfully used `resolve_door_positions` after `wall_network` and `room_boundaries` were available (steps 3–6).  

2. **Assembled Plan Calibration:** If `assembled_plan` (from `stitch_sheets`) is already in the inventory, calibrating individual sheets (`calibrate_east_sheet`, `calibrate_west_sheet`) is **unnecessary**.  
   - *Observation:* R12’s starting stock included `assembled_plan` (from `stitch_sheets`), bypassing the need for east/west calibration.  

**Unresolved Cases:**  
- **Alternative Path:** If `assembled_plan` is missing, calibrating fragments (`east_metric`, `west_metric`) might be required before `stitch_sheets`. This was not tested in R12.  
- **Tool Redundancy:** The `calibrate_mosaic` tool (for assembled drawing calibration) was not used in R12. Its necessity depends on whether `assembled_plan` requires further alignment.  

**Evidence Rules Out:**  
- Repeating `resolve_door_positions` (step 6) after `door_positions` was already produced would void the candidate (per "single-use" rule).  
- Skipping `trace_rooms` (step 5) would leave `room_boundaries` missing, making `resolve_door_positions` invalid.  

**Applicability:** Valid for workflows where `assembled_plan` is pre-calibrated. Not generalizable to cases requiring fragment-specific calibration.  

**Trajectory Reference:** R12 (steps 3–6).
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