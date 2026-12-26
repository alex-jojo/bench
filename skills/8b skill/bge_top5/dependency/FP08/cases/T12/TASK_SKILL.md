<trajectory_skill id="R02">


### Provisional Skill: Floor Slab Construction Workflow  
**Supported Rules:**  
1. **Sequential Dependency:** To produce `floor_slabs`, the following steps must be completed in order:  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs`.  
   - This sequence ensures wall networks, room boundaries, and footprints are resolved before slab generation.  
2. **Publication Trigger:** Once `floor_slabs` is generated, `publish` can be used to finalize the deliverable, provided all required outputs (e.g., `assembled_plan`, `metric_mosaic`) are already in the inventory.  

**Applicability:**  
- Valid for work orders requiring `floor_slabs` as the target output, given starting stock includes `assembled_plan`, `metric_mosaic`, and `source_sheets`.  
- Assumes the presence of pre-existing fragments (e.g., `source_sheets`) to enable calibration and assembly.  

**Unresolved Cases:**  
- **Alternative Paths:** Could `trace_rooms` or `build_wall_footprints` be omitted in other scenarios? The evidence rules out this possibility in this instance, as omitting `trace_rooms` would leave room boundaries unresolved, preventing slab construction.  
- **Parallel Operations:** Are steps like `calibrate_east_sheet` or `stitch_sheets` ever required? This trajectory does not involve them, but their absence is not explicitly ruled out for other contexts.  

**Caveats:**  
- This workflow is provisional and derived from a single successful trajectory. It does not establish universal rules (e.g., "always" require `trace_rooms`).  
- The sequence assumes no missing inputs (e.g., `wall_solids` or `door_positions`), which are not part of the required output list here.  

**Trajectory Reference:**  
- **ID:** R02 (FP08)  
- **Observations:** All steps completed without irreversible failures, with `floor_slabs` and `publish` accepted as final outputs.
</trajectory_skill>

<trajectory_skill id="R10">


### Skill: Floor and Wall Assembly with Door Openings  
**Supported Rules**:  
1. **Trace rooms first** to establish room boundaries (`trace_rooms → room_boundaries`), which is a prerequisite for building floor slabs (`build_floor_slabs`).  
2. **Build floor slabs** (`build_floor_slabs`) after tracing rooms to ensure floors align with room boundaries.  
3. **Resolve door positions** (`resolve_door_positions`) using wall solids or network (`wall_solids`/`wall_network`) from starting stock, then **cut openings** (`cut_openings`) to apply door positions to walls.  
4. **Publish** only when all components (`floor_slabs`, `walls_with_openings`, `assembled_plan`, `metric_mosaic`) are present.  

**Applicability**:  
- Valid for workflows where `wall_solids`/`wall_network` and `assembled_plan` are pre-existing (as in this instance).  
- Requires `room_boundaries` for floor slab construction and `door_positions` to guide openings.  

**Unresolved Cases**:  
- **Alternative order**: Could `resolve_door_positions` precede `trace_rooms`? Evidence rules this out here, as `room_boundaries` was needed for floor slabs, which were built before door positions.  
- **Missing calibration**: The `metric_mosaic` from starting stock bypasses needing `calibrate_east_sheet`/`calibrate_west_sheet`, but this may not apply to all instances.  

**Citation**: Trajectory `R10` (FP08) demonstrates this sequence achieving a successful publication (`task_success: true`).
</trajectory_skill>

<trajectory_skill id="R12">


### Skill: Floor Slab Construction Workflow  
**Supported Rules**:  
1. **Dependence Chain**: To produce `floor_slabs`, the following steps must be completed in sequence:  
   - `weld_endpoints` → `wall_network`  
   - `build_wall_footprints` → `wall_footprints`  
   - `trace_rooms` → `room_boundaries`  
   - `build_floor_slabs` → `floor_slabs`  
   **Applicability**: Valid for trajectories where `assembled_plan`, `metric_mosaic`, `split_axes`, and `wall_axes` are in the starting stock.  

2. **Publication Requirement**: `publish` requires all intermediate outputs (`floor_slabs`, `room_boundaries`, `wall_network`, `wall_footprints`, etc.) to be present in the inventory.  

**Unresolved Cases**:  
- **Alternative Path**: Could `calibrate_east_sheet`/`calibrate_west_sheet` or `stitch_sheets` be prerequisites? The evidence rules these out here, as `metric_mosaic` and `assembled_plan` were already in the starting stock.  
- **Reordering**: Steps like `extract_wall_axes` or `split_intersections` are not explicitly used in this trajectory, but their absence does not invalidate the workflow.  

**Observations**:  
- Trajectory `R12` achieved success by following the above chain, with `process_score` increasing incrementally.  
- The final `publish` action was accepted (`task_success`: true), confirming the workflow’s validity for this instance.  

**Limitation**: This sequence does not generalize to all cases (e.g., workflows requiring sheet calibration or door position resolution).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Constructing a Complete Floor-Plan Model  
**Supported Rules:**  
1. **Sequential Dependency:** To achieve the `complete_model` deliverable, the following operations must be executed in this order:  
   - `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish`.  
   - This sequence ensures wall solids (`wall_solids`) are available for room boundary tracing (`room_boundaries`), floor slabs (`floor_slabs`) are built, door positions (`door_positions`) are resolved, and openings are cut (`walls_with_openings`) before final publication.  

2. **Intermediate Outputs as Prerequisites:**  
   - `wall_solids` (from `extrude_walls`) is required for `trace_rooms` and subsequent steps.  
   - `room_boundaries` (from `trace_rooms`) and `floor_slabs` (from `build_floor_slabs`) are critical for validating the completeness of the model.  
   - `door_positions` (from `resolve_door_positions`) and `walls_with_openings` (from `cut_openings`) are necessary for the final `complete_model`.  

**Applicability:**  
This workflow applies to instances where the starting stock includes `assembled_plan`, `metric_mosaic`, `wall_axes`, `wall_network`, and `wall_footprints` (as in trajectory R16). It assumes the target deliverable requires full-height walls, room boundaries, floor slabs, and door openings.  

**Unresolved Cases:**  
- **Alternative Sequences:** A different order (e.g., building floors before extruding walls) might fail due to missing dependencies (e.g., `wall_solids` required for `trace_rooms`). However, this trajectory does not test such alternatives.  
- **Variability in Inputs:** If starting stock lacks `wall_network` or `split_axes`, the workflow might require additional steps (e.g., `weld_endpoints` or `split_intersections`), which are not tested here.  

**Citations:**  
- Trajectory R16 shows all steps succeed with the stated order, achieving a `process_score` of 1.0 and `task_success`: `true`.  
- Observations confirm each step’s output is critical for the next (e.g., `wall_solids` enables `trace_rooms`, and `door_positions` enables `cut_openings`).  

**Note:** This skill is provisional and applies only to the conditions observed in R16. Other workflows may require adjustments based on differing starting stocks or deliverable requirements.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: Wall and Floor Completion Requires Door Openings and Floor Slabs  
**Applicability**: When extruding walls to produce `wall_solids`, subsequent steps must include resolving door positions (`resolve_door_positions`) and cutting openings (`cut_openings`) to fulfill the `complete_model` requirement. Building floor slabs (`build_floor_slabs`) is also mandatory.  

**Observations**:  
- Trajectory R18 achieved `wall_solids` but failed to publish due to missing `floor_slabs` and `walls_with_openings`.  
- The `publish` step was rejected, confirming that `complete_model` requires all scheduled door openings and floor slabs.  
- The sequence `extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → extrude_walls` is valid but incomplete without door/opening steps.  

**Untested Possibility**:  
- Could `resolve_door_positions` and `cut_openings` be optional if door placements are inferred from `assembled_plan`?  
- Could `build_floor_slabs` be omitted if floors are implied by `metric_mosaic`?  

**Evidence Rules Out**:  
- The rejection of `publish` in R18 confirms that `floor_slabs` and `walls_with_openings` are explicitly required for `complete_model`.  
- Missing `door_positions` (a prerequisite for `cut_openings`) invalidates the workflow, as no tool in the trajectory addressed door scheduling.  

**Alternative Explanations**:  
- The absence of `resolve_door_positions` might stem from unrecorded prior steps (e.g., pre-existing door data).  
- `build_floor_slabs` could be redundant if floors are derived from `metric_mosaic`, but this is unverified.  

**Provisional Rule**:  
After extruding walls (`wall_solids`), always execute `resolve_door_positions → cut_openings → build_floor_slabs` before publishing. This pattern aligns with R18’s failure and ensures compliance with the `complete_model` requirement.
</trajectory_skill>