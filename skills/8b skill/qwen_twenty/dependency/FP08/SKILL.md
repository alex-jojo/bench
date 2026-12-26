<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution Dependency  
**Supported Rule**: To deliver door positions (`door_positions`), the sequence must include calibrating the assembled mosaic (`calibrate_mosaic`), extracting wall axes (`extract_wall_axes`), splitting intersections (`split_intersections`), welding endpoints into a network (`weld_endpoints`), building wall footprints (`build_wall_footprints`), and tracing rooms (`trace_rooms`) before resolving door positions via `resolve_door_positions`.  

**Applicability**: This order is validated in trajectory `R01` (FP08), where these steps incrementally build prerequisites for door position calculation. The final `publish` step succeeds only after `door_positions` is generated, confirming its necessity.  

**Unresolved Cases**:  
- **Alternative Paths**: Could `resolve_door_positions` be executed earlier if wall network data (`wall_network`) is precomputed? The evidence does not test this, so it remains untested.  
- **Tool Redundancy**: Steps like `stitch_sheets` (producing `assembled_plan`) are included in starting_stock, but their role in this task is indirect. Their inclusion may depend on instance-specific requirements.  

**Observations**:  
- **Confirmed**: `door_positions` requires wall network and room boundaries as inputs (steps 4–6).  
- **Rules Out**: Skipping `weld_endpoints` or `trace_rooms` would void the dependency chain, as seen in the irreversible failure of repeated operations.  
- **Single-Example Limitation**: This trajectory does not establish universal rules; other instances may vary.  

**Citation**: Trajectory `R01` (FP08) demonstrates this sequence as successful, with `process_score` reaching 1.0 upon publication.
</trajectory_skill>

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

<trajectory_skill id="R03">


### Skill: Floor Slab Construction as a Required Step  
**Applicability**: When the required deliverable includes "complete_model" and the trajectory lacks `floor_slabs` in the final inventory.  
**Established Observations**:  
- The trajectory successfully completed steps up to `cut_openings`, producing `walls_with_openings`, but the final `publish` failed.  
- The starting_stock did not include `floor_slabs`, and no step in the trajectory invoked `build_floor_slabs`.  
- The rejected publication suggests the `complete_model` was incomplete, possibly due to missing floor slabs.  

**Unresolved Cases**:  
- The evidence does not confirm whether `floor_slabs` are strictly required for `complete_model`, as the trajectory omitted this step.  
- Alternative explanations for the rejection include missing outputs (e.g., `room_boundaries` or `metric_mosaic`), but these were present in the inventory.  

**Distinguished Possibilities**:  
- **Untested**: `build_floor_slabs` may be necessary but was not executed in this case.  
- **Ruled Out**: Steps like `trace_rooms` and `resolve_door_positions` were completed, so their absence is not the cause of failure.  

**Note**: A single trajectory cannot confirm or deny the necessity of `floor_slabs` for `complete_model`. This skill highlights a potential gap in the process but does not establish a universal rule.
</trajectory_skill>

<trajectory_skill id="R04">


### Skill: Sequential Processing for Wall Openings  
**Supported Rule**: After resolving door positions (`resolve_door_positions`), the next required step is to cut openings using `cut_openings` with `door_positions` as input. This must occur before publication.  
**Applicability**: Valid when `door_positions` is available and the target output `walls_with_openings` is required.  
**Unresolved Case**: If `door_positions` is absent, `cut_openings` cannot proceed, but this scenario is not tested here.  
**Evidence**: Trajectory R04 failed publication because `walls_with_openings` was never generated. The steps `resolve_door_positions` (step 3) was completed, but `cut_openings` was omitted, leaving the required output missing.  
**Alternative Explanation**: The absence of `walls_with_openings` could also stem from missing prerequisites like `wall_solids`, but the starting stock includes `wall_network` and `split_axes`, which are upstream of wall solids. However, the trajectory did not attempt `extrude_walls` or `cut_openings`, making the missing step explicit.  

**Citation**: Trajectory R04 (step 4 publication rejection) confirms that `walls_with_openings` is mandatory for acceptance.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Openings Workflow  
**Supported Rules**:  
1. **Sequential Dependency**: To produce `walls_with_openings`, the following steps must be executed in order:  
   - Split wall axes at intersections (`split_intersections`).  
   - Weld coincident endpoints into a wall network (`weld_endpoints`).  
   - Build wall footprints from the plan (`build_wall_footprints`).  
   - Extrude footprints into full-height wall solids (`extrude_walls`).  
   - Trace room boundaries to define spatial context (`trace_rooms`).  
   - Resolve door positions using openings data (`resolve_door_positions`).  
   - Cut openings in wall solids using resolved positions (`cut_openings`).  
   - Publish the final deliverable (`publish`).  

**Applicability**:  
This sequence is validated by trajectory **R05**, where each step incrementally builds toward the required output `walls_with_openings`. The process_score (1.0) and `task_success` confirm the workflow’s efficacy under the recorded conditions.  

**Unresolved Cases**:  
- **Alternative Path**: Could `trace_rooms` or `resolve_door_positions` be omitted? The evidence rules this out, as `walls_with_openings` depends on both spatial context (rooms) and precise door positions.  
- **Reordering**: Steps like `split_intersections` and `weld_endpoints` must precede wall construction, as their outputs (`split_axes`, `wall_network`) are prerequisites for `build_wall_footprints`.  

**Caveats**:  
A single successful trajectory does not confirm this workflow is universally optimal. For example, if `assembled_plan` already includes door positions, `resolve_door_positions` might be redundant. However, the observed success in R05 establishes this sequence as a valid, tested path.
</trajectory_skill>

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

<trajectory_skill id="R07">


### Skill: **Door Position Resolution Dependency**
**Rule:** To successfully publish door positions, the `resolve_door_positions` tool must be executed before the `publish` tool.  
**Applicability:** This rule applies when the required output is `door_positions` and the trajectory includes a `publish` step without prior execution of `resolve_door_positions`.  
**Unresolved Cases:** Missing intermediate steps (e.g., `cut_openings`) might also affect success, but this trajectory rules out `resolve_door_positions` as the critical missing step.  
**Evidence:** In trajectory R07, `resolve_door_positions` was never called, and `door_positions` was absent from the inventory at publication. The rejected publication confirms the absence of the required output. This does not establish a universal rule but highlights a necessary condition in this instance.  
**Alternative Explanations:** Other steps (e.g., `cut_openings`, `extract_wall_axes`) might indirectly influence door positioning, but the direct dependency on `resolve_door_positions` is explicitly unmet here.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: **Floor Slab Construction Dependency**  
**Applicability:** When the target deliverable is `floor_slabs`, the required processing steps must include `build_floor_slabs` after establishing wall boundaries and spatial relationships.  

**Observations Established:**  
- The trajectory (R08) executed `split_intersections`, `weld_endpoints`, and `build_wall_footprints`, producing `split_axes`, `wall_network`, and `wall_footprints`. These steps address wall geometry but do not generate `floor_slabs`.  
- The final `publish` action failed because `floor_slabs` was not in the inventory, confirming that the required output was missing.  

**Ruled-Out Possibility:**  
- The sequence of wall-related operations (splitting axes, welding endpoints, building footprints) alone is insufficient to satisfy the deliverable requirement. This trajectory’s steps do not include `build_floor_slabs`, which is explicitly needed for the target.  

**Untested Possibility:**  
- `build_floor_slabs` might require prior steps not executed in this trajectory, such as `trace_rooms` (to define room boundaries) or `calibrate_mosaic` (to align spatial data). However, the absence of these steps in the trajectory does not definitively rule them out for other instances.  

**Alternative Explanation:**  
- The failure could stem from an untested dependency where `floor_slabs` requires calibration of the assembled plan (`metric_mosaic` or `assembled_plan`) before construction. This remains unverified but is plausible given the missing calibration steps in the trajectory.  

**Note:** This skill does not establish an "always" rule, as other workflows might involve different dependencies. The evidence here only confirms that the trajectory’s steps were incomplete for the target deliverable.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: **Wall Openings Require Extrusion and Cutting**

**Supported Rules:**  
1. **Extrude walls** (`extrude_walls`) must precede **cutting openings** (`cut_openings`) to produce `walls_with_openings`, a required component for the `complete_model`.  
2. **Resolve door positions** (`resolve_door_positions`) alone is insufficient; it must be paired with `cut_openings` to finalize openings.  

**Applicability:**  
This rule applies when the target deliverable includes "scheduled door openings" (e.g., `walls_with_openings`). The trajectory (R09) failed to include `extrude_walls` and `cut_openings`, leading to publication rejection.  

**Unresolved Cases:**  
- **Alternative pathway:** Could `cut_openings` be applied directly to `wall_footprints` (from `build_wall_footprints`) without extrusion? The evidence does not rule this out, as `wall_solids` (required for openings) were not generated in this trajectory.  
- **Tool dependency:** If `wall_solids` is a prerequisite for `cut_openings`, then `extrude_walls` is mandatory. However, the absence of `wall_solids` in the trajectory’s outputs (e.g., `available_outputs` never included it) confirms this step was omitted.  

**Observations:**  
- Trajectory R09’s `publish` step failed due to missing `walls_with_openings`, which requires both `extrude_walls` and `cut_openings`.  
- The sequence `resolve_door_positions` → `cut_openings` was incomplete without first creating `wall_solids` via `extrude_walls`.  

**Caveats:**  
A single trajectory cannot confirm an "always" rule. Other workflows might bypass `extrude_walls` if `wall_solids` is pre-existing, but this case explicitly lacks it.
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

<trajectory_skill id="R11">


### Skill: Resolving Door Positions Requires Cut Openings  
**Supported Rule**: To generate `door_positions`, the intermediate output `walls_with_openings` must first be created via `cut_openings`. This step is critical in this instance, as the trajectory demonstrates failure when `cut_openings` is omitted.  

**Applicability**:  
- **Required in this case**: The `resolve_door_positions` tool failed in trajectory R11 because `walls_with_openings` was absent from the inventory. The starting stock and prior steps (e.g., `extrude_walls`) did not include this dependency.  
- **Untested possibility**: Could `resolve_door_positions` theoretically work without `walls_with_openings`? The evidence rules this out here, as the tool’s failure confirms the necessity of the intermediate output.  

**Unresolved Cases**:  
- **Alternative explanation**: If `walls_with_openings` were implicitly derived from other steps (e.g., `split_intersections` or `stitch_sheets`), this might bypass `cut_openings`. However, the trajectory’s failure and the tool’s explicit dependency on openings (as per its description) invalidate this.  
- **Generalization caution**: This rule applies to this instance but does not establish an absolute "always" rule. Other workflows might have different dependencies.  

**Citation**: Trajectory R11’s failure (step 4) confirms the necessity of `cut_openings` for `resolve_door_positions`. The absence of `walls_with_openings` in the inventory directly caused the voided candidate.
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

<trajectory_skill id="R14">


### Skill: Sequential Processing for Walls with Openings  
**Rule:** To produce `walls_with_openings`, first trace rooms (`trace_rooms`), then resolve door positions (`resolve_door_positions`), and finally cut openings (`cut_openings`). This sequence ensures wall solids (`wall_solids`) are prepared and door positions are determined before openings are cut.  

**Applicability:**  
- **Tested:** The trajectory (R14) confirms this sequence works under the given starting stock (including `wall_solids`).  
- **Unresolved:** Alternative paths (e.g., skipping `trace_rooms` if door positions are resolved independently) are not ruled out, as this example does not cover all scenarios.  

**Observations:**  
- `trace_rooms` generates `room_boundaries`, which may indirectly inform door placement but is not strictly required for `cut_openings` (which depends on `wall_solids` and `door_positions`).  
- `resolve_door_positions` produces `door_positions`, a prerequisite for `cut_openings`.  
- `cut_openings` succeeds when `wall_solids` and `door_positions` are available, as seen in the trajectory.  

**Ruled Out:**  
- Reordering steps (e.g., cutting openings before resolving door positions) would fail due to missing inputs.  
- Reusing incomplete outputs (e.g., `wall_network` without `wall_solids`) is invalid.  

**Note:** This skill applies to cases where `wall_solids` and `door_positions` are available. Single examples cannot confirm universal rules, but the observed sequence is valid for the given context.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Floor Slab Construction Dependency  
**Rule:** If `wall_solids` is present in the inventory, `build_floor_slabs` must be executed before `publish` to satisfy the required output `floor_slabs`.  

**Applicability:**  
- **Established by Observations:** In trajectory R15, `wall_solids` was generated via `extrude_walls` (Step 1), but `build_floor_slabs` was omitted. The subsequent `publish` failed (task_success: false), confirming that `floor_slabs` is a mandatory artifact for acceptance.  
- **Untested Possibility:** Could `floor_slabs` be derived indirectly (e.g., via `metric_mosaic` or `assembled_plan`)? The tools list explicitly ties `floor_slabs` to `build_floor_slabs`, ruling out alternative pathways in this context.  

**Unresolved Case:**  
- **Alternative Explanation:** If `floor_slabs` were already in `starting_stock`, this rule would not apply. However, the starting stock explicitly excludes `floor_slabs`, making this scenario invalid for the given instance.  

**Citation:** Trajectory R15 (Step 5: `publish` rejection) confirms that missing `build_floor_slabs` invalidates the deliverable.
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

<trajectory_skill id="R17">


### Provisional Skill: **Cut Openings After Extruding Walls**  
**Applicability**: When the target deliverable requires `walls_with_openings`, ensure `cut_openings` is executed after `extrude_walls` to produce the required output.  

**Observations**:  
- In trajectory **R17**, the sequence reached `wall_solids` (via `extrude_walls`) but omitted `cut_openings`, leaving the required `walls_with_openings` unproduced.  
- The final `publish` step failed due to missing `walls_with_openings`, confirming that this step is critical for the deliverable.  

**Untested Possibility**:  
- Could alternative steps (e.g., `resolve_door_positions` or `trace_rooms`) indirectly enable openings?  
- **Evidence Rules Out**: No tool besides `cut_openings` produces `walls_with_openings`, and the deliverable explicitly requires it.  

**Alternative Explanations**:  
- If `cut_openings` is unavailable or invalid, other workflows might be needed, but this trajectory does not test such cases.  
- The sequence up to `extrude_walls` is valid but incomplete without the final cutting step.  

**Rule**:  
If `wall_solids` is present and `walls_with_openings` is required, execute `cut_openings` next. This step is necessary but not sufficient on its own; ensure all prior dependencies (e.g., `wall_axes`, `wall_network`) are already fulfilled.  

**Caveat**: This skill applies to this instance but does not generalize to all scenarios where `walls_with_openings` might be derived differently.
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

<trajectory_skill id="R19">


### Provisional Skill: Wall Openings Workflow  
**Rule:** To produce `walls_with_openings`, first extrude walls to create `wall_solids`, then resolve door positions to determine opening locations, and finally cut openings using the resolved positions.  
**Applicability:** Valid for tasks requiring scheduled openings in wall solids, given `wall_footprints` and `door_positions` as prerequisites.  
**Observations:**  
- Trajectory **R19** confirms this sequence works: `extrude_walls` → `resolve_door_positions` → `cut_openings` successfully generates `walls_with_openings` (process_score 1.0).  
- **Untested Possibility:** Could `cut_openings` operate without `door_positions` in alternative configurations?  
- **Evidence Rules Out:** The trajectory’s success depends on `resolve_door_positions` preceding `cut_openings`; omitting it would void the workflow (as seen in failed episodes).  
**Alternative Explanations:** Other workflows might exist for different input sets (e.g., pre-defined openings), but this sequence is valid for the given conditions.  
**Caveat:** A single example cannot confirm this is the only valid pathway.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Floor Slabs First**: `build_floor_slabs` must precede wall extrusion to establish foundational elements.  
2. **Wall Extrusion Before Openings**: `extrude_walls` generates `wall_solids`, which are prerequisites for `cut_openings`.  
3. **Door Position Resolution**: `resolve_door_positions` must occur before `cut_openings` to define opening locations.  
4. **Publication Dependency**: `publish` requires all artifacts (`floor_slabs`, `wall_solids`, `walls_with_openings`, `assembled_plan`, etc.) to be present.  

**Observations Establish**:  
- The trajectory successfully completes all required operations in the order: `build_floor_slabs` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
- The process score increments linearly (0.2 → 1.0), confirming each step was valid and contributed to the final deliverable.  
- The final `publish` action was accepted (`task_success`: `true`), validating the sequence as sufficient for the target output.  

**Untested Possibilities**:  
- **Calibration Steps**: The trajectory omitted `calibrate_east_sheet`, `calibrate_west_sheet`, and `stitch_sheets`, which were not required since `assembled_plan` and `metric_mosaic` were already in the starting stock. This suggests calibration may be context-dependent.  
- **Alternative Ordering**: Could `resolve_door_positions` be performed after `cut_openings`? The evidence rules this out here, as `cut_openings` depends on door positions.  

**Unresolved Cases**:  
- The role of `split_intersections` or `extract_wall_axes` is untested in this instance, as they were not used. Their necessity depends on whether wall networks or axes require splitting/extracting.  
- The absence of `calibrate_mosaic` implies that metric calibration might not be mandatory if `metric_mosaic` is already available.  

**Applicability**: This skill applies to workflows where the starting stock includes `assembled_plan`, `metric_mosaic`, and `wall_network`, and where door openings are defined via resolved positions. It does not establish universal rules, as other trajectories may require calibration or different step orders.
</trajectory_skill>