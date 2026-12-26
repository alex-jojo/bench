<trajectory_skill id="R06">


### Provisional Skill: Wall Openings Workflow  
**Supported Rules**:  
1. **Calibration and Assembly First**: Assemble the plan (`stitch_sheets`) and calibrate fragments (`calibrate_mosaic`) to establish a unified metric framework. This ensures alignment for subsequent operations.  
2. **Axis Processing**: Extract and split wall axes (`extract_wall_axes`, `split_intersections`) to define structural relationships, then weld endpoints (`weld_endpoints`) to form a coherent wall network.  
3. **Extrusion Before Openings**: Generate full-height wall solids (`extrude_walls`) before cutting openings (`cut_openings`). This sequence ensures openings are correctly positioned within solid walls.  
4. **Avoid Unnecessary Steps**: Tracing rooms (`trace_rooms`) is not required for delivering walls with openings. Its failure in trajectory R06 rules out its necessity for this task.  

**Applicability**:  
- **Calibration and Assembly**: Mandatory for aligning fragments (e.g., `stitch_sheets`, `calibrate_mosaic`).  
- **Axis Processing**: Required to define wall geometry before extrusion.  
- **Extrusion and Openings**: Directly tied to the target output (`walls_with_openings`).  
- **Trace Rooms**: Untested in this context; evidence (failure in R06) suggests it is irrelevant here.  

**Unresolved Cases**:  
- **Trace Rooms**: May be valid for other tasks (e.g., room boundary identification), but not required for this specific deliverable.  
- **Alternative Path**: Could `cut_openings` be applied to pre-extruded walls? The trajectory’s failure suggests this step was omitted, but the tool’s existence implies it is a valid alternative if wall solids are available.  

**Citations**:  
- Trajectory R06: The failure of `trace_rooms` (step 6) confirms it is not needed for this task.  
- Observations: The missing `extrude_walls` and `cut_openings` steps indicate the correct workflow requires these operations to achieve the target output.  

**Note**: This skill applies to instances requiring walls with openings but does not generalize to tasks involving room boundaries or other deliverables.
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

<trajectory_skill id="R13">


### Provisional Skill: Sequential Wall and Floor Construction with Door Integration

**Supported Rules:**  
1. **Wall Network Foundation:** `weld_endpoints` must precede wall construction to form a continuous network (`wall_network`).  
2. **Wall Extrusion Dependency:** `extrude_walls` requires `wall_footprints` (built via `build_wall_footprints`) and `wall_network` to generate `wall_solids`.  
3. **Room Boundaries:** `trace_rooms` depends on existing walls (`wall_solids`) to define `room_boundaries`.  
4. **Floor Integration:** `build_floor_slabs` is executed after walls and rooms are defined to avoid conflicts.  
5. **Door Workflow:** `resolve_door_positions` and `cut_openings` must occur after `wall_solids` are created to ensure openings align with structural walls.  

**Observations Establish:**  
- The trajectory confirms that `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` is a valid sequence.  
- `publish` succeeds only when all outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) are present.  

**Untested Possibilities:**  
- **Alternative Order:** Building floors (`build_floor_slabs`) before walls might conflict with wall extrusion, but the evidence here rules this out as walls are prerequisite for floors.  
- **Skipping Door Steps:** Omitting `resolve_door_positions` would prevent `cut_openings`, but the trajectory shows both are required for the final model.  

**Unresolved Cases:**  
- The role of `split_intersections` or `calibrate_*` tools is not tested here, as they were not used in the successful trajectory.  
- Whether `metric_mosaic` or `assembled_plan` influence wall/floor alignment remains unverified.  

**Applicability:**  
This skill applies to work orders requiring integrated wall/floor models with door openings, provided starting stock includes `assembled_plan`, `split_axes`, and `wall_axes`.  

**Citation:** Trajectory R13 (FP08) validates the sequence, with `process_score` reaching 1.0 upon publication.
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