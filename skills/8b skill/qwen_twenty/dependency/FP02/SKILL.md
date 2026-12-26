<trajectory_skill id="R01">


### Skill: Sequential Calibration and Wall Network Preparation for Door Positioning  
**Applicability**: This skill applies when the target deliverable is `door_positions`, and the starting inventory includes `assembled_plan` and `source_sheets`. The sequence of operations ensures the necessary geometric and metric alignment for resolving door positions.  

**Supported Rules**:  
1. **Calibration First**: `calibrate_mosaic` must precede `extract_wall_axes` to establish a unified metric framework (`metric_mosaic`).  
2. **Axis Preparation**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` is required to create a coherent `wall_network` for door positioning.  
3. **Final Resolution**: `resolve_door_positions` depends on `assembled_plan` and the fully resolved `wall_network`.  

**Observations**:  
- In trajectory R01, the sequence successfully produced `door_positions` without conflicts.  
- The workflow rules out skipping `calibrate_mosaic` or `split_intersections`, as their outputs are prerequisites for subsequent steps.  

**Unresolved Cases**:  
- Alternative paths (e.g., using `calibrate_east_sheet`/`calibrate_west_sheet` instead of `calibrate_mosaic`) may exist but are not tested here.  
- If `wall_network` is pre-existing, `split_intersections` and `weld_endpoints` could be omitted, but this is unverified.  

**Caveat**: This sequence works under the recorded conditions (starting stock and tool availability). Generalization requires validation in other contexts.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: **Floor Slabs Construction as a Required Final Step**

**Supported Rules:**  
1. **Mandatory Step:** The `build_floor_slabs` tool is required to produce the deliverable `floor_slabs`, which is explicitly listed as the target output in the work order.  
2. **Dependency Order:** `build_floor_slabs` must be executed **after** `trace_rooms` (which produces `room_boundaries`) to ensure room boundaries are defined before slab construction.  
3. **Publication Condition:** The `publish` tool can only be used when `floor_slabs` is present in the inventory.  

**Applicability:**  
This rule applies to work orders requiring `floor_slabs` as the final deliverable, where the starting stock includes `assembled_plan`, `metric_mosaic`, and `source_sheets` (as in this instance).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `floor_slabs` be generated implicitly via another tool (e.g., `extrude_walls`)? The evidence rules this out, as `extrude_walls` produces `wall_solids`, not slabs.  
- **Alternative Explanation:** If `room_boundaries` are already defined (via `trace_rooms`), could `floor_slabs` be inferred without explicit construction? The rejection of the final `publish` action in this case confirms that explicit `build_floor_slabs` is necessary.  

**Observations from Trajectory R02:**  
- The trajectory omitted `build_floor_slabs`, resulting in its absence from the final inventory.  
- The `publish` step failed due to missing `floor_slabs`, confirming its critical role.  
- Earlier steps (e.g., `trace_rooms`, `cut_openings`) were completed but did not substitute for slab construction.  

**Caveats:**  
This rule is derived from a single failed episode and cannot establish an "always" requirement. Other workflows might prioritize alternative paths (e.g., using `wall_solids` for slabs), but the evidence here invalidates such possibilities.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: **Cut Openings After Door Position Resolution**

**Supported Rules:**  
1. **Dependency Chain:** `resolve_door_positions` → `cut_openings` → `walls_with_openings`  
   - Resolving door positions (`door_positions`) provides the necessary coordinates for openings.  
   - Cutting openings (`cut_openings`) requires `door_positions` as input to generate `walls_with_openings`.  
   - This sequence is critical for fulfilling the work order's target deliverable.  

**Applicability:**  
- **Required for Task Success:** The trajectory failed to execute `cut_openings`, resulting in the absence of `walls_with_openings` at publication.  
- **Observed Gap:** Steps 1–7 in the trajectory included `resolve_door_positions` (step 4) but skipped `cut_openings`, which directly produces the required output.  

**Unresolved Cases:**  
- **Alternative Path:** Could `walls_with_openings` be derived without `cut_openings`? The evidence rules this out, as `cut_openings` is the only tool producing this output.  
- **Untested Possibility:** If `door_positions` were insufficient, could `trace_rooms` or `weld_endpoints` indirectly enable openings? The trajectory’s rejection suggests this is not viable.  

**Citations:**  
- Trajectory **R03** (instance FP02) demonstrates that omitting `cut_openings` leads to publication rejection, confirming its necessity.  
- Observations after step 4 show `door_positions` exists but `walls_with_openings` is missing, validating the dependency.  

**Note:** This skill applies to workflows requiring openings in walls, but cannot confirm universal applicability.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: **Wall Extrusion and Opening Cuts are Required for Complete Model Publication**

**Supported Rules:**  
1. **Sequence Dependency**: After welding wall endpoints (`weld_endpoints`), resolving door positions (`resolve_door_positions`), tracing rooms (`trace_rooms`), and building floor slabs (`build_floor_slabs`), **extruding walls** (`extrude_walls`) and **cutting openings** (`cut_openings`) are mandatory to satisfy the `complete_model` requirement.  
   - *Applicability*: This rule applies when `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes` are in the inventory, and the target deliverable includes walls with scheduled door openings.  
   - *Evidence*: In trajectory R04, the `publish` step failed despite completing the listed steps, indicating missing wall solids (`wall_solids`) and unapplied door openings (`walls_with_openings`).  

2. **Publication Validation**: The `publish` tool requires **all artifacts** listed in the `required_output` (e.g., `complete_model`) to be present.  
   - *Applicability*: This rule applies universally, as the terminal outcome (`task_success: false`) in R04 confirms rejection due to incomplete artifacts.  

**Unresolved Cases:**  
- **Alternative Explanation**: The failure in R04 might stem from missing intermediate steps (e.g., `build_wall_footprints` or `stitch_sheets`) rather than just `extrude_walls` and `cut_openings`. However, the trajectory does not include these steps, so their absence cannot be ruled out.  
- **Untested Possibility**: If `wall_solids` and `walls_with_openings` are already present, could `publish` succeed without explicitly calling `extrude_walls` or `cut_openings`? The evidence does not confirm this, as R04’s failure suggests these steps were unexecuted.  

**Caveat**: This skill is derived from a single trajectory and does not establish an "always" rule. Additional evidence is needed to confirm whether `extrude_walls` and `cut_openings` are universally required or context-dependent.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill:  
**"After tracing rooms and welding wall endpoints, build floor slabs."**  

#### **Observations Establish:**  
1. **Dependency Chain:** The trajectory shows that `trace_rooms` (producing `room_boundaries`) and `weld_endpoints` (producing `wall_network`) are prerequisites for `build_floor_slabs`. These steps were executed sequentially, and the `floor_slabs` output was successfully generated after both.  
2. **Inventory Readiness:** The starting stock included `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`, which may have provided foundational data for the workflow. However, the critical steps (`trace_rooms` and `weld_endpoints`) were explicitly used to enable `build_floor_slabs`.  
3. **Task Success:** The final `publish` step was accepted, confirming that `floor_slabs` met the deliverable requirements.  

#### **Untested Possibility vs. Rules Out:**  
- **Untested Possibility:** Could `build_floor_slabs` be executed without `trace_rooms` or `weld_endpoints`?  
  - **Evidence Rules Out:** The trajectory’s process score (0.75) only increased after `trace_rooms` and `weld_endpoints` were completed, and the final `build_floor_slabs` step was required to reach the task success. Repeating or omitting these steps would void the candidate (per the rules).  
- **Alternative Explanation:** The presence of `metric_mosaic` in the starting stock might imply calibration is already handled, but the trajectory does not explicitly use `calibrate_mosaic` or other calibration tools. This leaves room for variation in future instances.  

#### **Applicability and Limitations:**  
- **Applicable Here:** The skill works for this instance, where `trace_rooms` and `weld_endpoints` directly enabled `build_floor_slabs`.  
- **Not Universal:** A single example cannot establish an "always" rule. Other workflows might require additional steps (e.g., calibration, door positioning) depending on the starting stock or deliverable requirements.  

#### **Citation:**  
Trajectory **R05** (FP02) demonstrates this workflow, with `build_floor_slabs` succeeding after `trace_rooms` and `weld_endpoints`. The terminal `publish` acceptance validates the skill’s efficacy in this context.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Wall Openings Preparation Sequence  
**Supported Rules:**  
1. **Dependency Chain for `walls_with_openings`:**  
   - `cut_openings` requires `wall_solids` and `door_positions` as inputs.  
   - `door_positions` is generated by `resolve_door_positions`, which depends on prior wall axis and footprint processing.  
   - `wall_solids` is produced by `extrude_walls`, which relies on `wall_footprints` and a validated wall network.  

2. **Wall Network Formation:**  
   - `split_intersections` and `weld_endpoints` must precede `extrude_walls` to ensure coherent wall geometry.  

**Applicability:**  
This sequence is valid for cases where the starting stock includes `assembled_plan`, `metric_mosaic`, and `wall_axes`. The trajectory confirms that these steps produce `walls_with_openings` without conflicts, as evidenced by the terminal `publication_accepted` outcome.  

**Unresolved Cases:**  
- **Alternative Input Sources:** If `door_positions` were pre-existing or derived from a different tool (e.g., `trace_rooms`), the dependency on `resolve_door_positions` might be bypassed.  
- **Parallel Processing:** The order of `split_intersections` and `weld_endpoints` could potentially be reordered without failure, but this requires further testing.  

**Cited Evidence:**  
- Trajectory `R06` (FP02 instance) demonstrates successful execution of the chain: `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
- All intermediate outputs (e.g., `wall_network`, `wall_solids`, `door_positions`) are explicitly listed in `available_outputs` post-processing, confirming dependency fulfillment.  

**Limitation:**  
This skill is provisional and applies only to the specific conditions of the `FP02` instance. Other workflows with different starting stocks or tool availability may require adjustments.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Door Position Resolution Dependency**

**Supported Rule**:  
To deliver the required output `door_positions`, the step `resolve_door_positions` must be executed **before** the `publish` action. This step is critical for locating openings in model coordinates and is not derivable from other operations.

**Applicability**:  
This rule applies when the target deliverable explicitly requires `door_positions` (e.g., a "Door-position table" work order) and the starting inventory lacks this output. The trajectory demonstrates that omitting `resolve_door_positions` leads to publication rejection, as the required artifact is absent.

**Observations**:  
- **Trajectory R07** failed because `door_positions` was never generated. The steps executed (`split_intersections`, `weld_endpoints`, `build_wall_footprints`) do not produce this output.  
- The `publish` action in step 4 was invalid due to missing `door_positions`, confirmed by the `publication_rejected` status.  
- The starting inventory included `wall_axes` but not `door_positions`, and no tool in the chain generates it except `resolve_door_positions`.

**Unresolved Cases**:  
- **Alternative Paths**: Could `door_positions` be inferred from other outputs (e.g., `walls_with_openings`)? The tools list explicitly ties `door_positions` to `resolve_door_positions`, ruling out this possibility.  
- **Missing Dependencies**: If `resolve_door_positions` requires inputs not present in the starting stock (e.g., `wall_solids` or `room_boundaries`), this step might be blocked. However, the trajectory does not indicate such a failure.  

**Caveat**:  
A single failure (R07) does not establish a universal rule. For example, if `resolve_door_positions` were already satisfied by prior steps in another trajectory, this rule might not apply. Always verify input availability for `resolve_door_positions` before execution.  

**Citation**:  
- Trajectory ID: `R07` (failed publication due to missing `door_positions`).  
- Observations: `available_outputs` never included `door_positions`; `publish` was attempted without it.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: **Floor Slabs Construction as a Required Precondition for Publication**  
**Applicability**: When the target deliverable includes "room floors and walls with all scheduled door openings," and the starting_stock lacks explicit floor slab artifacts, **`build_floor_slabs` must be executed before `publish`**.  

**Observations**:  
- The trajectory (R08) completed all wall-related steps (axes extraction, intersections splitting, wall extrusion, door positioning, and openings cutting) but omitted `build_floor_slabs`.  
- The final `publish` action was rejected, implying the `complete_model` required floor slabs (missing from the inventory).  
- The starting_stock included `source_sheets`, `assembled_plan`, and `metric_mosaic` but not `floor_slabs`, which are explicitly produced by `build_floor_slabs`.  

**Untested Possibility**:  
- The `complete_model` might require additional steps (e.g., calibrating fragments or tracing rooms) not addressed in this trajectory.  

**Evidence Rules Out**:  
- Omitting `build_floor_slabs` directly caused the publication rejection, confirming floor slabs are a mandatory component of the deliverable.  

**Alternative Explanations**:  
- The `complete_model` might depend on other untried steps (e.g., `trace_rooms` or `calibrate_mosaic`), but this trajectory’s failure isolates `build_floor_slabs` as the critical missing link.  

**Citation**: Trajectory R08 (FP02) demonstrates that without `build_floor_slabs`, the `complete_model` cannot be fulfilled, even if all wall and door steps are completed.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Extrude Walls First:** `extrude_walls` must precede `cut_openings` to generate `wall_solids`, which are required for scheduling openings.  
2. **Door Position Resolution:** `resolve_door_positions` depends on `wall_network` (from `weld_endpoints`) and `split_axes` to determine openings' coordinates.  
3. **Openings Integration:** `cut_openings` requires both `walls_with_openings` (from `cut_openings`) and `door_positions` to produce finalized walls.  
4. **Floor Slabs Finalization:** `build_floor_slabs` depends on `room_boundaries` (from `trace_rooms`) and `wall_solids` to complete the model.  
5. **Publication Dependency:** `publish` is only valid when `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `metric_mosaic` are all present.  

**Applicability:**  
This sequence applies to work orders requiring a complete model with doors, rooms, and calibrated metrics. It assumes starting_stock includes `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, `wall_footprints`, and `wall_network`.  

**Unresolved Cases:**  
- Alternative sequences (e.g., calibrating sheets before extruding walls) may exist but are untested.  
- The role of `calibrate_east_sheet`/`calibrate_west_sheet` in metric alignment is not explicitly validated here.  

**Citation:**  
Trajectory `R09` (FP02) demonstrates this workflow’s success, with all steps contributing to the `complete_model` target. The terminal `publish` action was accepted, confirming the dependency chain.  

**Note:** This skill is provisional and applies only to the observed conditions. Other workflows may require adjustments based on starting_stock or target deliverables.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Wall Openings Require Extrusion and Calibration

**Supported Rules:**  
1. **Extrusion Precedes Openings:** To produce `walls_with_openings`, the intermediate output `wall_solids` must first be generated via `extrude_walls`.  
2. **Calibration Dependency:** The `calibrate_mosaic` tool (used in the trajectory) is not directly required for `walls_with_openings` but is part of a parallel path for plan alignment.  
3. **Publication Requirements:** The deliverable `walls_with_openings` must be explicitly generated; missing steps (e.g., `cut_openings`) result in publication rejection.  

**Applicability:**  
This skill applies to work orders requiring `walls_with_openings` as the final output. The trajectory **R10** demonstrates that omitting `extrude_walls` and `cut_openings` leads to failure, while the presence of `wall_solids` is critical for subsequent opening operations.  

**Unresolved Cases:**  
- **Alternative Path:** Could `cut_openings` be applied to non-solid wall representations (e.g., `wall_footprints`)? The evidence rules this out, as `wall_solids` is explicitly required.  
- **Parallel Operations:** The trajectory’s use of `calibrate_mosaic` and `stitch_sheets` may coexist with `extrude_walls` but does not replace the necessity of extrusion for openings.  

**Citations:**  
- Trajectory **R10** shows publication rejection due to absence of `walls_with_openings`, confirming the necessity of `cut_openings`.  
- The absence of `wall_solids` in available outputs (step 5) validates that `extrude_walls` must precede `cut_openings`.  

**Note:** This skill does not establish an "always" rule, as other workflows might involve different dependencies.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Building Floor Slabs Requires Sequential Wall and Room Preparation  

**Supported Rules**:  
1. **Dependency Chain**: To produce `floor_slabs`, the following steps must be completed in sequence:  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`.  
   - This chain ensures wall structures are defined, intersections resolved, endpoints joined, rooms identified, and finally floor slabs generated.  

2. **Inventory Requirements**: The starting stock (`assembled_plan`, `metric_mosaic`, `source_sheets`) must be present to initiate the workflow.  

**Applicability**:  
- Valid for tasks requiring `floor_slabs` as the deliverable, provided the initial inventory includes `assembled_plan` and `metric_mosaic`.  

**Unresolved Cases**:  
- **Alternative Order**: Could `trace_rooms` be performed before `split_intersections`? The trajectory rules this out, as `split_intersections` (step 2) depends on `wall_axes` (step 1), and `trace_rooms` (step 4) requires `wall_network` (step 3).  
- **Missing Inputs**: If `assembled_plan` or `metric_mosaic` is absent, `build_floor_slabs` cannot proceed, but this is not tested in the provided trajectory.  

**Cited Evidence**:  
- Trajectory R11 (instance FP02) demonstrates the sequence and confirms success via `process_score` reaching 1.0.  
- Observations show each step’s output is critical for the next (e.g., `split_axes` → `wall_network`, `room_boundaries` → `floor_slabs`).  

**Note**: This skill applies to the specific instance and conditions described. Generalization requires further validation.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Sequential Processing for Complete Floor-Plan Model  
**Supported Rules**:  
1. **Wall Construction Hierarchy**:  
   - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` must occur in sequence to generate `wall_solids`, `door_positions`, and `walls_with_openings`.  
   - **Observation**: Trajectory R12 confirms this chain (steps 1–4) produces required wall components with no irreparable failures.  

2. **Room and Floor Integration**:  
   - `trace_rooms` (step 5) and `build_floor_slabs` (step 6) must follow wall processing to ensure room boundaries and floor slabs align with structural elements.  
   - **Observation**: These steps add `room_boundaries` and `floor_slabs` to the inventory, critical for the final `complete_model`.  

3. **Publication Dependency**:  
   - `publish` requires all artifacts (`assembled_plan`, `walls_with_openings`, `floor_slabs`, `room_boundaries`, etc.) from prior steps.  
   - **Observation**: Trajectory R12’s final step (step 7) succeeds only after all required outputs are available.  

**Unresolved Cases**:  
- **Alternative Orderings**: Could `trace_rooms` or `build_floor_slabs` be performed earlier? The evidence does not test this, but the current sequence avoids conflicts (e.g., floor slabs depend on room boundaries).  
- **Calibration Role**: `calibrate_east_sheet`/`calibrate_west_sheet` are in the initial stock but unused. Their absence does not invalidate the trajectory, but their potential role in `metric_mosaic` remains unexplored.  

**Applicability**: Valid for workflows where wall structures, door openings, and room boundaries are foundational to the final model.  

**Cited Trajectory**: R12 (successful publication with no irreversible failures).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Door Position Resolution Dependency  
**Supported Rule**: If `wall_solids` is present in the inventory, the next required step to achieve the target output `door_positions` is to invoke `resolve_door_positions`.  
**Applicability**: This rule applies when the work order requires `door_positions` and the inventory includes `wall_solids` but not `door_positions`.  
**Unresolved Case**: The trajectory failed to invoke `resolve_door_positions`, leading to a publication rejection. This does not confirm an "always" rule but highlights a critical missing step in this instance.  
**Evidence**:  
- **Rules Out**: No other tool in the inventory produces `door_positions` except `resolve_door_positions`.  
- **Observation**: After `extrude_walls` (step 3), `wall_solids` was available, but `door_positions` was absent. The final `publish` step failed due to missing `door_positions`.  
- **Alternative Explanation**: If `resolve_door_positions` had been called after `extrude_walls`, the target output might have been achieved.  

**Trajectory ID**: R13 (FP02)  
**Key Insight**: The failure in this instance demonstrates that `resolve_door_positions` is a necessary step when `wall_solids` exists but `door_positions` is not yet generated. This does not establish a universal rule but identifies a critical dependency in this context.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Wall Openings Workflow  
**Rule:** To produce `walls_with_openings`, the sequence `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` is required.  
**Applicability:** This sequence is valid when the starting inventory includes `assembled_plan`, `metric_mosaic`, `room_boundaries`, `split_axes`, `wall_axes`, and `wall_network` (as in trajectory R14).  
**Observations:**  
- Trajectory R14 successfully generates `walls_with_openings` by following this sequence, with each step's output enabling the next (e.g., `wall_solids` from `extrude_walls` is prerequisite for `cut_openings`).  
- The terminal `publish` action confirms the deliverable is accepted when all required outputs are present.  
**Unresolved Cases:**  
- Alternative orders (e.g., resolving door positions before extruding walls) may be invalid if `wall_solids` is required for door positioning.  
- Missing steps (e.g., omitting `resolve_door_positions`) would void the workflow, as evidenced by the irreversible failure of repeated processing in the context.  
**Citation:** Trajectory R14 (FP02) demonstrates this sequence as a valid path to task success.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: **Floor Slab Construction Dependency**

**Supported Rule:**  
To deliver the required output `floor_slabs`, the tool `build_floor_slabs` must be explicitly called. This step is independent of other operations like wall extrusion or door positioning, which do not inherently produce floor slabs.

**Applicability:**  
This rule applies when the target deliverable is `floor_slabs` and the starting inventory lacks this output. The trajectory demonstrates that omitting `build_floor_slabs` results in a publication rejection, as the required artifact is absent.

**Unresolved Case:**  
The evidence does not confirm whether `build_floor_slabs` could be derived from alternative workflows (e.g., combining `wall_solids` with other tools). However, the trajectory explicitly rules out such possibilities, as no intermediate outputs in the inventory (e.g., `wall_solids`, `walls_with_openings`) are linked to floor slab generation.

**Citation:**  
Trajectory `R15` (FP02) shows that `floor_slabs` was never produced, leading to a rejected publication. The missing `build_floor_slabs` step is the sole untested possibility, while all other operations are confirmed to be irrelevant to the target output.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Floor-Plan Completion Workflow  
**Supported Rules:**  
1. **Sequential Dependencies:**  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` are required to construct walls with openings and room boundaries.  
   - These steps form a critical path for generating `walls_with_openings` and `room_boundaries`, which are prerequisites for the final deliverable.  

2. **Publication Requirements:**  
   - The `publish` tool requires all outputs from the above steps (e.g., `walls_with_openings`, `room_boundaries`, `assembled_plan`, `metric_mosaic`) to be present in the inventory.  
   - However, the terminal outcome (`publication_rejected`) suggests missing components (e.g., `floor_slabs`) or untested dependencies (e.g., calibration steps like `calibrate_east_sheet`/`calibrate_west_sheet`).  

**Unresolved Cases:**  
- **Floor Slabs Missing:** The trajectory does not include `build_floor_slabs`, which is in the starting stock. This could be an untested possibility (floor slabs may or may not be required for the final deliverable).  
- **Calibration Gap:** The `metric_mosaic` is present but derived from `assembled_plan` and `source_sheets`, not from calibrating individual sheets (`calibrate_east_sheet`, `calibrate_west_sheet`). This could be an alternative explanation for the rejection.  

**Applicability:**  
This workflow is valid for cases where the target deliverable requires wall networks, door openings, and room boundaries. However, it does not establish whether floor slabs or calibration steps are always required.  

**Citation:** Trajectory `R16` (FP02) demonstrates the sequence but does not confirm or deny the necessity of `floor_slabs` or calibration tools.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Floor-Plan Completion Workflow  
**Supported Rules**:  
1. **Sequential Dependencies**:  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish`  
   - Each step produces an output required for the subsequent operation (e.g., `wall_solids` from `extrude_walls` is needed for `cut_openings`).  
   - The final `publish` requires all outputs listed in `starting_stock` plus `floor_slabs` and `walls_with_openings`.  

2. **Inventory Management**:  
   - Reuse pre-existing outputs (e.g., `assembled_plan`, `door_positions`, `metric_mosaic`) from `starting_stock` to avoid redundant processing.  
   - Validate inventory completeness before `publish` via `inspect` (implied by the terminal `process_score` of 1.0).  

**Applicability**:  
This workflow applies to tasks requiring a complete model with walls, floors, and door openings, given pre-existing fragments like `assembled_plan` and `door_positions`.  

**Unresolved Cases**:  
- **Alternative Order**: Could `trace_rooms` or `split_intersections` be interleaved? The evidence does not test this, but the observed success suggests strict sequentiality.  
- **Missing Prerequisites**: If `wall_solids` were absent, `cut_openings` would fail (evidenced by the trajectory’s success relying on `wall_solids` being present).  

**Cited Trajectory**: R17 (FP02) demonstrates the workflow’s validity, with all steps contributing to the `complete_model` target. The terminal `task_success` confirms the sequence’s efficacy under the given conditions.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: Sequential Wall Processing for Openings  
**Supported Rules**:  
1. **Dependency Chain**: To produce `walls_with_openings`, the following steps must be executed in order:  
   - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
   - This sequence ensures wall solids are created, door positions are resolved, and openings are cut based on resolved positions.  

2. **Publication Trigger**: Once `walls_with_openings` is generated, `publish` can be used to finalize the deliverable.  

**Applicability**:  
- Valid for work orders requiring `walls_with_openings` as the target output.  
- Requires starting_stock to include `assembled_plan`, `floor_slabs`, `room_boundaries`, and `split_axes` (as seen in trajectory R18).  

**Unresolved Cases**:  
- **Alternative Paths**: Could `cut_openings` be executed without `resolve_door_positions`? The evidence in R18 rules this out, as `resolve_door_positions` is a prerequisite for `cut_openings` (step 3 → step 4).  
- **Missing Inputs**: If `wall_solids` is missing, `cut_openings` cannot proceed, but this is addressed by `extrude_walls` (step 2).  

**Cited Evidence**:  
- Trajectory R18 demonstrates the successful execution of the dependency chain, achieving a `process_score` of 1.0 with task success.  
- Observations confirm each step’s output is added to `available_outputs`, validating the sequence.  

**Note**: This skill assumes the starting_stock includes necessary artifacts like `wall_network` and `split_axes`, which are critical for wall extrusion and axis alignment.
</trajectory_skill>

<trajectory_skill id="R19">


### Skill: Wall Openings Require Prior Door Position Resolution  
**Applicability**: When the target output is `walls_with_openings`, ensure `resolve_door_positions` is completed before attempting to cut openings.  
**Observations**:  
- Trajectory R19 executed `resolve_door_positions` (step 2) but skipped `cut_openings`, leading to publication rejection (step 4).  
- `walls_with_openings` was never generated, confirming that cutting openings is a missing prerequisite.  
**Untested Possibility**: Could `cut_openings` be bypassed via an alternative tool? The evidence rules this out, as no other tool produces `walls_with_openings`.  
**Alternative Explanation**: If `door_positions` were invalid, `cut_openings` might fail, but the trajectory’s rejection implies the absence of the required output, not an invalid input.  
**Rule**: `cut_openings` must follow `resolve_door_positions` and `extrude_walls` to fulfill the `walls_with_openings` requirement.
</trajectory_skill>

<trajectory_skill id="R20">


### Skill: Floor-Plan Completion Sequence  
**Supported Rules:**  
1. **Dependent Processing Order:**  
   - `build_floor_slabs` (floor_slabs) must precede `extrude_walls` (wall_solids) and `cut_openings` (walls_with_openings).  
   - `resolve_door_positions` (door_positions) must precede `cut_openings` to locate openings in model coordinates.  
   - `extrude_walls` (wall_solids) is required for `cut_openings` to modify wall solids.  
   - `publish` requires all artifacts: `floor_slabs`, `wall_solids`, `walls_with_openings`, `assembled_plan`, `room_boundaries`, and `metric_mosaic`.  

2. **Inventory Validation:**  
   - Starting stock includes `assembled_plan`, `metric_mosaic`, `room_boundaries`, `split_axes`, `wall_axes`, and `wall_network`, which are prerequisites for downstream steps.  
   - `wall_footprints` must be built before `extrude_walls` to generate wall solids.  

**Unresolved Cases:**  
- **Alternative Order:** Could `split_intersections` or `weld_endpoints` be interleaved without violating dependencies? The trajectory does not test this.  
- **Missing Inputs:** If `wall_solids` were absent, `cut_openings` would fail, but this was not observed here.  

**Observations (R20):**  
- The trajectory successfully completes the workflow with `process_score = 1.0`, confirming the sequence works under the given starting stock.  
- The final publication was accepted (`task_success = true`), validating the dependency chain.  

**Caveats:**  
- This sequence assumes starting stock includes `assembled_plan` and `metric_mosaic`. Variations in initial inventory may require adjustments.  
- `resolve_door_positions` and `cut_openings` are critical for openings but were not tested in isolation.  

This skill applies to instances with similar starting stock and target deliverables.
</trajectory_skill>