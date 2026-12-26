<trajectory_skill id="R01">


### Skill: Sequential Processing for Floor Slab Construction  
**Supported Rules**:  
1. **Dependency Chain**: To produce `floor_slabs`, the following steps must be completed in order:  
   - Calibrate both fragments (`calibrate_west_sheet`, `calibrate_east_sheet`) to generate `west_metric` and `east_metric`.  
   - Stitch fragments into an assembled plan (`stitch_sheets` → `assembled_plan`).  
   - Extract wall axes (`extract_wall_axes` → `wall_axes`).  
   - Split axes at intersections (`split_intersections` → `split_axes`).  
   - Weld endpoints into a wall network (`weld_endpoints` → `wall_network`).  
   - Trace enclosed rooms (`trace_rooms` → `room_boundaries`).  
   - Build floor slabs using room boundaries (`build_floor_slabs` → `floor_slabs`).  
   - Publish the final deliverable (`publish`).  

2. **Inventory Validation**: Each step relies on outputs from prior operations. For example, `stitch_sheets` requires `east_metric` and `west_metric` (from step 1), and `trace_rooms` depends on `assembled_plan` (from step 2).  

**Applicability**:  
- Valid for work orders requiring `floor_slabs` as the target output, with starting stock including at least one fragment calibration (`east_metric` or `west_metric`).  
- Assumes no missing intermediate steps (e.g., `calibrate_east_sheet` is implicitly assumed to be completed via starting stock).  

**Unresolved Cases**:  
- **Alternative Path**: Could `calibrate_mosaic` replace `stitch_sheets` in some workflows? The evidence rules this out here, as `assembled_plan` is explicitly required for `trace_rooms`.  
- **Missing Inputs**: If `room_boundaries` were absent, `build_floor_slabs` would fail, but this trajectory shows it is always preceded by `trace_rooms`.  

**Citations**:  
- Trajectory `R01` demonstrates the full dependency chain with `process_score` increasing incrementally (0.125 → 1.0), confirming each step’s necessity.  
- Terminal `task_success`: True, validating the sequence’s correctness for this instance.  

**Note**: This skill does not generalize to all scenarios (e.g., workflows without fragment calibration). Always verify inventory completeness before proceeding.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: **Floor Slabs Construction as a Required Precondition for Model Completion**

#### **Established Observations**  
The trajectory (R02) demonstrates that the sequence of steps up to `cut_openings` and `publish` completes most components of the floor-plan model (e.g., `walls_with_openings`, `room_boundaries`, `wall_solids`). However, the final `publish` action was **rejected**, indicating the required deliverable `complete_model` was not fully realized.  

Key evidence:  
- The starting stock **did not include** `floor_slabs`, and no step in the trajectory invoked `build_floor_slabs`.  
- The `complete_model` output is explicitly required, but the final inventory (post-publish) does **not** include `floor_slabs` or any output directly tied to it.  
- The process score (0.75) reflects 7/8 missing operations, implying `build_floor_slabs` was the **unexecuted step** critical to meeting the target.  

#### **Distinguished Possibilities**  
- **Untested possibility**: `build_floor_slabs` might be required **before** `cut_openings` or `extrude_walls` to ensure structural integration.  
- **Evidence rules out**: The rejection of `publish` is **not** due to incomplete wall or door logic (e.g., `walls_with_openings` and `door_positions` were present). The absence of `floor_slabs` directly correlates with the missing deliverable.  

#### **Alternative Explanations**  
1. **Missing dependency**: `build_floor_slabs` could be a prerequisite for `complete_model`, untested in this instance.  
2. **Order dependency**: Floor slabs might need to be constructed **after** wall extrusion (e.g., to align with wall heights), but this was not validated here.  
3. **Tool omission**: The `publish` tool might require explicit inclusion of `floor_slabs` in the inventory, which was absent.  

#### **Applicability**  
This skill applies to workflows where `complete_model` is the target, and `floor_slabs` is a required component. It is **not universally applicable** (e.g., if the model excludes floors), but the evidence here **rules out** the possibility that floor slabs were unnecessary for this instance.  

#### **Unresolved Cases**  
- Whether `build_floor_slabs` is a universal requirement or context-dependent.  
- Whether the rejection was due to missing `floor_slabs` or other unaccounted dependencies (e.g., `build_floor_slabs` depends on unlisted preconditions).  

**Citation**: Trajectory R02, observations from steps 1–7 and the rejected publication.
</trajectory_skill>

<trajectory_skill id="R03">


### Skill: Door Position Resolution Dependency  
**Supported Rule**: To deliver `door_positions`, the sequence `calibrate_east_sheet → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → resolve_door_positions` is required.  
**Applicability**: Valid for trajectories where `starting_stock` includes `source_sheets` and at least one calibrated fragment (`east_metric` or `west_metric`).  
**Observations**:  
- Trajectory `R03` (FP11) confirms that resolving door positions (`door_positions`) depends on prior steps creating a coherent wall network (`wall_network`) and room boundaries (`room_boundaries`).  
- The `process_score` increments only after each step, indicating all predecessors are necessary.  
- The final `publish` action succeeds only after `door_positions` is available.  

**Untested Possibility**: Could `resolve_door_positions` bypass `trace_rooms` in alternative workflows?  
**Evidence Rules Out**: In `R03`, `trace_rooms` produces `room_boundaries`, which is a prerequisite for `resolve_door_positions` (implied by the step order and output dependencies).  

**Alternative Explanation**: If `wall_network` alone suffices for door positioning, `trace_rooms` might be optional. However, `R03`’s success depends on both `wall_network` and `room_boundaries`, suggesting both are required.  

**Caveat**: This rule applies to the specific instance `FP11` and may not generalize to all workflows.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Wall Openings Require Extrusion and Positioning  

**Supported Rules:**  
1. **Extrusion Precedes Openings**: To produce `walls_with_openings`, the intermediate output `wall_solids` must first be generated via `extrude_walls`. This is inferred from the absence of `wall_solids` in the final inventory, which is a prerequisite for `cut_openings`.  
2. **Door Positioning Dependency**: The `resolve_door_positions` step produces `door_positions`, which is a required input for `cut_openings`. However, this step was executed before `cut_openings`, indicating a possible missing dependency chain.  

**Applicability:**  
- The trajectory failed to execute `extrude_walls` or `cut_openings`, leaving `walls_with_openings` unproduced.  
- The sequence `extrude_walls → cut_openings` is implied by the tool dependencies but was not tested in this instance.  

**Unresolved Cases:**  
- The absence of `wall_solids` in the available outputs rules out the possibility of directly creating `walls_with_openings` without extrusion.  
- The order of `resolve_door_positions` before `cut_openings` may or may not be valid, as the trajectory does not confirm whether `door_positions` alone suffices for opening placement.  

**Citation:**  
- Trajectory `R04` (FP11) demonstrates that missing `extrude_walls` and `cut_openings` steps caused publication rejection, establishing the necessity of these operations for the deliverable.  
- The evidence does not confirm whether `cut_openings` could bypass extrusion, but the absence of `wall_solids` rules out such an alternative.  

**Alternative Explanations:**  
- The failure might stem from an untested assumption that `wall_network` could substitute for `wall_solids` in `cut_openings`.  
- The `resolve_door_positions` step might have been redundant or insufficient without prior wall extrusion.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Openings Workflow  
**Rule:** To deliver walls with scheduled openings, perform the sequence:  
1. **Build wall footprints** (`build_wall_footprints`) to establish foundational wall geometry.  
2. **Extrude walls** (`extrude_walls`) into full-height solids using the footprints.  
3. **Resolve door positions** (`resolve_door_positions`) to determine opening locations.  
4. **Cut openings** (`cut_openings`) into wall solids using resolved door positions.  
5. **Publish** the result (`publish`) once `walls_with_openings` is confirmed.  

**Applicability:** This sequence is valid when the starting inventory includes `assembled_plan`, `wall_network`, and calibration outputs like `east_metric`/`west_metric`, but lacks `walls_with_openings`.  

**Observations:**  
- The trajectory (R05) confirms that `walls_with_openings` is achieved by sequentially applying these steps, with each intermediate output (e.g., `wall_solids`, `door_positions`) being required for the next.  
- The process score increases linearly, validating each step’s necessity.  

**Unresolved Cases:**  
- **Alternative paths:** Could `cut_openings` be applied without `resolve_door_positions`? The evidence rules this out, as `door_positions` is explicitly required for `cut_openings` (step 3 → step 4).  
- **Redundant steps:** The starting inventory includes `wall_network` and `split_axes`, but they are not used in this workflow, leaving their role unresolved.  

**Caveat:** This sequence is provisional and assumes the presence of calibration outputs (`east_metric`, `west_metric`) and an assembled plan (`assembled_plan`). Variations in starting stock may require adjustments.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill: Door Position Resolution Dependency  
**Supported Rule**: To deliver the required output `door_positions`, the step `resolve_door_positions` must be executed **after** `extract_wall_axes` and **before** `publish`. This is inferred from the trajectory where `extract_wall_axes` was completed (producing `wall_axes`), but `door_positions` was missing at publication.  

**Applicability**: This rule applies when the target deliverable is `door_positions` and the inventory includes `wall_axes` (or its prerequisites like `assembled_plan`).  

**Unresolved Case**: The trajectory did not include `calibrate_mosaic`, which could theoretically refine coordinate systems for door positioning. However, the evidence rules out its necessity here, as the task failed without it. Alternative explanations (e.g., calibration dependencies) remain possible but are not confirmed by this instance.  

**Citation**: Trajectory `R06` (FP11) observes the absence of `door_positions` at publication, confirming the missing step.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: **Floor Slab Construction Dependency**

**Supported Rule:**  
To satisfy the target deliverable "floor_slabs," the `build_floor_slabs` tool must be executed **after** all prerequisite operations that establish room boundaries and wall solids. This step is critical for generating the required output and cannot be inferred from earlier steps.

**Applicability:**  
This rule applies when the `floor_slabs` output is explicitly required (as in this instance) and the trajectory lacks this step. The evidence confirms that the final publication was rejected due to missing `floor_slabs`, even though other steps (e.g., `stitch_sheets`, `extract_wall_axes`) were completed.

**Unresolved Cases:**  
- **Untested Possibility:** Could `floor_slabs` be derived indirectly from other outputs (e.g., `wall_solids` or `room_boundaries`)? The tools list explicitly ties `floor_slabs` to `build_floor_slabs`, ruling out alternative derivations.  
- **Evidence-Ruled Out:** The trajectory’s rejection of publication confirms `floor_slabs` was absent, invalidating any assumption that it could be generated without explicitly calling `build_floor_slabs`.

**Citation:**  
Trajectory `R07` (FP11) shows the final `publish` step failed due to missing `floor_slabs`, despite completing 3/4 required operations. This validates that `build_floor_slabs` is a mandatory step absent in the sequence.  

**Alternative Explanations:**  
- The `floor_slabs` requirement might depend on additional unlisted tools or outputs not observed in this instance.  
- The order of operations (e.g., `build_floor_slabs` before or after `trace_rooms`) could vary without affecting the necessity of the step.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill:  
**Provisional Rule:** If the required output is `walls_with_openings`, then extrude walls to produce `wall_solids` before cutting openings, rather than building wall footprints.  

### Observations:  
- The trajectory failed at `build_wall_footprints` (step 7), which was attempted after creating `wall_network` but before extruding walls. This suggests that `build_wall_footprints` is not a prerequisite for `walls_with_openings`.  
- The required output `walls_with_openings` depends on `cut_openings`, which requires `wall_solids` (produced by `extrude_walls`). However, `extrude_walls` was never executed in this trajectory.  
- The failure to execute `extrude_walls` and the attempt to use `build_wall_footprints` (which was voided) indicate that the correct sequence involves extruding walls first, not building footprints.  

### Untested Possibility vs. Rules Out:  
- **Untested possibility:** `build_wall_footprints` might be optional in some workflows, but this case rules it out for the target output `walls_with_openings`.  
- **Evidence rules out:** The attempt to use `build_wall_footprints` led to a voided candidate, confirming it is not part of the required sequence for this task.  

### Alternative Explanations:  
- The failure could stem from missing dependencies (e.g., `extrude_walls` was not executed), but the trajectory does not include this step.  
- The workflow might require additional steps (e.g., `resolve_door_positions`) to produce `door_positions` before `cut_openings`, but this is not observed in the provided data.  

### Applicability:  
This rule applies when the target output is `walls_with_openings` and the inventory includes `wall_network` or `wall_axes` but lacks `wall_solids`. It does not apply to workflows requiring `wall_footprints` as an intermediate step.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Completion Workflow  
**Rules:**  
1. **Sequence Dependency:** Split intersections (`split_intersections`), weld endpoints (`weld_endpoints`), trace rooms (`trace_rooms`), build floor slabs (`build_floor_slabs`), and resolve door positions (`resolve_door_positions`) are required in this order to generate intermediate outputs (e.g., `split_axes`, `wall_network`, `room_boundaries`, `floor_slabs`, `door_positions`).  
2. **Publication Prerequisite:** The `publish` tool requires all outputs from the above steps **plus** `wall_solids` or `metric_mosaic` (untested in this case).  
3. **Failure Mitigation:** If `publish` is rejected, check for missing outputs like `wall_solids` (from `extrude_walls`) or `metric_mosaic` (from `calibrate_mosaic`), which are not explicitly confirmed in this trajectory.  

**Observations:**  
- The trajectory successfully completed steps 1–5, achieving a `process_score` of 0.55 (5/9) but failed to publish due to an unspecified rejection.  
- Starting stock included `assembled_plan`, `wall_axes`, and `source_sheets`, but no `wall_solids` or `metric_mosaic` (critical for complete_model).  
- The untested possibility of requiring `extrude_walls` or `calibrate_mosaic` is not ruled out, as the rejection could stem from missing artifacts.  

**Unresolved Cases:**  
- The exact reason for publication rejection remains ambiguous.  
- Whether `wall_solids` or `metric_mosaic` are mandatory for `complete_model` depends on external rules not explicitly stated in the trajectory.  

**Applicability:**  
This skill applies to instances where the target deliverable requires floor slabs, door openings, and wall networks, but may need additional steps (e.g., wall extrusion or calibration) to meet publication criteria.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Sequential Wall and Door Processing for Complete Model  
**Supported Rules:**  
1. **Wall Construction Hierarchy:**  
   - `build_wall_footprints` → `extrude_walls` (wall solids must precede door positioning).  
   - **Observation:** Trajectory R10 completes `build_wall_footprints` (step 1) and `extrude_walls` (step 2) before resolving door positions (step 3). This establishes that wall footprints must be extruded into solids to define the geometry for door openings.  

2. **Door Integration Dependency:**  
   - `resolve_door_positions` → `cut_openings` (door placements require wall solids as input).  
   - **Observation:** Step 3 (`resolve_door_positions`) produces `door_positions`, which is consumed by step 4 (`cut_openings`) to generate `walls_with_openings`. This confirms door openings depend on pre-existing wall solids.  

3. **Final Publication Condition:**  
   - `publish` requires `walls_with_openings` and `floor_slabs` (from starting_stock).  
   - **Observation:** Trajectory R10 successfully publishes after `cut_openings` (step 5), validating that all required outputs (`walls_with_openings`, `floor_slabs`, and `assembled_plan`) are present.  

**Unresolved Cases:**  
- **Alternative Order:** Could `resolve_door_positions` be applied to wall footprints (not solids)? The evidence rules this out, as `cut_openings` fails without `wall_solids` (step 4’s output).  
- **Missing Inputs:** If `wall_solids` were absent, `resolve_door_positions` would be invalid. This trajectory assumes `extrude_walls` is always required before door processing.  

**Applicability:** This skill applies to work orders with starting_stock including `assembled_plan`, `wall_network`, and `floor_slabs`, and requiring `complete_model` as the target.  

**Caveat:** A single trajectory cannot confirm this sequence works universally. For example, if wall footprints are already solids (e.g., from prior steps), `extrude_walls` might be redundant. However, in this case, the observed success validates the sequence.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill:  
**"After assembling the plan and extracting wall axes, split intersections, and welding endpoints into a wall network, the next logical step is to build floor slabs. However, resolving door positions may be an untested alternative if wall openings are required, though this step failed in this instance due to missing dependencies."**

---

### Observations and Applicability:  
1. **Confirmed Dependencies**:  
   - The trajectory successfully completed `stitch_sheets`, `extract_wall_axes`, `split_intersections`, and `weld_endpoints`, producing `assembled_plan`, `wall_axes`, `split_axes`, and `wall_network`. These steps align with standard workflows for preparing wall structures.  
   - The required output `floor_slabs` was never generated, indicating the missing step `build_floor_slabs` was not executed.  

2. **Ruled-Out Possibility**:  
   - Attempting `resolve_door_positions` (step 5) failed irreversibly, suggesting it is not a prerequisite for the target output `floor_slabs` in this context. The failure may stem from missing inputs (e.g., `door_positions` or `walls_with_openings`) or an incorrect sequence.  

3. **Untested Possibility**:  
   - The untested alternative is whether `resolve_door_positions` could precede `cut_openings` and `extrude_walls` to create `walls_with_openings`, which might then enable `build_floor_slabs`. However, this path was not explored in the trajectory.  

4. **Unresolved Cases**:  
   - The failure of `resolve_door_positions` does not definitively rule out its use in other instances where door data is explicitly required.  
   - The absence of `floor_slabs` in the final inventory confirms that `build_floor_slabs` is a critical missing step, but its dependencies (e.g., room boundaries or wall solids) were not explicitly addressed.  

---

### Skill Constraints:  
- **Applicability**: Valid if `build_floor_slabs` is the final step after wall network creation.  
- **Limitations**: Cannot assume `resolve_door_positions` is unnecessary in all cases; its failure here may depend on unobserved inputs.  
- **Alternative**: If `walls_with_openings` is required, `resolve_door_positions` must precede `cut_openings`, but this was not tested in this trajectory.  

**Citation**: Trajectory `R11` (steps 1–5), where `resolve_door_positions` failed irreversibly, and `floor_slabs` remained unproduced.
</trajectory_skill>

<trajectory_skill id="R12">


### Skill: Door Position Resolution Dependency  
**Supported Rule**: To produce `door_positions`, the sequence `extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → resolve_door_positions` is required. This chain ensures wall network coherence and room boundaries before locating door positions.  
**Applicability**: Valid in cases where `assembled_plan`, `east_metric`, and `west_metric` are present in starting_stock.  
**Unresolved Cases**: Alternative paths (e.g., bypassing `trace_rooms`) may exist but are untested. This trajectory rules out skipping `trace_rooms` or `weld_endpoints` for door position resolution.  
**Citation**: Trajectory R12 (FP11) demonstrates success via this sequence, with `resolve_door_positions` as the final step before publication.  

**Observations**:  
- `resolve_door_positions` (Step 5) succeeded only after prior wall/room processing.  
- Missing any prior step (e.g., omitting `trace_rooms`) would void the candidate, as seen in the irreversible failure rule.  
- `door_positions` was the sole required output for publication, confirming its critical role.  

**Note**: This sequence is instance-specific; other workflows may vary based on starting_stock or task requirements.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: Sequential Processing for Floor Slabs  
**Supported Rules**:  
1. **Wall Network Prerequisite**: `weld_endpoints` must be executed before `trace_rooms` to ensure wall connectivity for room boundary identification.  
2. **Room Boundaries Dependency**: `trace_rooms` must precede `build_floor_slabs` to define enclosed spaces for slab generation.  
3. **Publish Condition**: `publish` requires all outputs (`floor_slabs`, `room_boundaries`, `wall_network`) to be present in the inventory.  

**Applicability**:  
Valid for work orders requiring `floor_slabs` as the deliverable, provided starting_stock includes `assembled_plan`, `split_axes`, `wall_axes`, and calibrated fragments (`east_metric`, `west_metric`).  

**Unresolved Cases**:  
- **Alternative Path**: Could `trace_rooms` bypass `weld_endpoints` if wall connectivity is already implied by `wall_axes` or `split_axes`?  
- **Tool Redundancy**: Is `weld_endpoints` strictly necessary, or could `wall_solids` or `wall_footprints` suffice for room tracing?  

**Cited Evidence**:  
- Trajectory R13 successfully used `weld_endpoints → trace_rooms → build_floor_slabs` to achieve `task_success`.  
- Evidence rules out skipping `weld_endpoints`, as its absence would void the wall network required for room boundary extraction.  

**Limitation**: This sequence is provisional; other workflows (e.g., using `wall_solids` directly) may also work but were untested in this instance.
</trajectory_skill>

<trajectory_skill id="R14">


### Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Dependency Order**:  
   - `trace_rooms` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
   - Each step requires the output of the prior step (e.g., `wall_solids` from `extrude_walls` is needed for `cut_openings`).  
2. **Publication Condition**:  
   - `publish` is valid only when `floor_slabs`, `walls_with_openings`, and all required calibration outputs (`east_metric`, `west_metric`, `assembled_plan`) are in inventory.  

**Applicability**:  
This sequence applies to work orders requiring a complete model with floors, walls, and door openings, given starting_stock includes `assembled_plan`, `split_axes`, `wall_network`, and calibrated sheets.  

**Unresolved Cases**:  
- If `resolve_door_positions` or `cut_openings` fail, the workflow must backtrack, but this trajectory shows no such failure.  
- Alternative paths (e.g., skipping `split_intersections`) are invalid here, as `split_axes` is already in starting_stock.  

**Cited Evidence**:  
Trajectory R14 successfully completes the workflow, confirming the dependency chain and publication conditions. The process_score increments with each step, validating the sequence.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill:  
**Rule:** When the deliverable requires `door_positions`, the tool `resolve_door_positions` must be executed **before** publication.  
**Applicability:** This rule applies to work orders where the target output is explicitly `door_positions` and the starting inventory lacks this output.  
**Unresolved Cases:**  
- The trajectory does not test whether `resolve_door_positions` is strictly necessary (e.g., could `door_positions` be inferred from `walls_with_openings` or other outputs?).  
- The rejection of publication in this case could stem from missing `door_positions`, but alternative explanations (e.g., incomplete inventory, tool failures) are not ruled out.  

### Observations:  
- **Evidence Rules Out:** The absence of `door_positions` in the final inventory directly caused the publication rejection (trajectory R15, step 4).  
- **Untested Possibility:** The tool `resolve_door_positions` was not used in this trajectory, leaving open whether it is indispensable for generating `door_positions`.  
- **Alternative Explanations:** The starting inventory lacked `wall_solids` or `cut_openings`, which might be prerequisites for `resolve_door_positions`, but this is not confirmed.  

### Citation:  
Trajectory R15 (FP11) demonstrates that missing `door_positions` leads to publication failure. The unexecuted `resolve_door_positions` step remains a critical gap in the workflow.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Wall Openings Workflow  
**Supported Rules**:  
1. **Sequential Dependency**: To produce `walls_with_openings`, the following steps must be executed in order:  
   - `build_wall_footprints` (to generate `wall_footprints`).  
   - `extrude_walls` (to create `wall_solids` from `wall_footprints`).  
   - `resolve_door_positions` (to determine `door_positions` for openings).  
   - `cut_openings` (to apply openings to `wall_solids` using `door_positions`).  
   **Applicability**: Valid when starting stock includes `assembled_plan`, `wall_network`, and `split_axes` (as in trajectory R16).  

2. **Publication Trigger**: `publish` can be invoked immediately after `cut_openings` completes, provided `walls_with_openings` is in the inventory.  

**Unresolved Cases**:  
- **Alternative Paths**: If `door_positions` are already available from prior steps (e.g., `split_intersections` or `trace_rooms`), `resolve_door_positions` may be skipped. However, this trajectory explicitly uses `resolve_door_positions`, so its necessity depends on initial inventory.  
- **Tool Redundancy**: `build_wall_footprints` and `extrude_walls` are critical here, but if `wall_solids` is already present in starting stock (as in some scenarios), these steps could be omitted.  

**Evidence Rules Out**:  
- Skipping `resolve_door_positions` when `door_positions` are not pre-existing.  
- Reordering `cut_openings` before `extrude_walls` (as this would lack `wall_solids`).  

**Caveat**: This workflow is provisional and applies to the specific conditions of trajectory R16. Other trajectories with different starting stocks may require adjustments.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Wall Openings Require Explicit Cutting**
**Applicability**: When the target deliverable is *walls_with_openings*, the sequence must include the `cut_openings` tool after establishing wall solids and door positions.  
**Observations**:  
- The trajectory (R17) completes steps up to `trace_rooms` and `build_floor_slabs` but never invokes `cut_openings`, which produces the required output.  
- The final `publish` fails because `walls_with_openings` is missing from the inventory.  
- Earlier steps like `weld_endpoints` and `trace_rooms` are unnecessary for the target, suggesting redundant processing.  

**Untested Possibility**:  
- The absence of `cut_openings` in the trajectory does not confirm it is always required (e.g., if openings are inferred from door positions).  
- The `build_floor_slabs` step may be irrelevant to the target, but its inclusion here does not invalidate its potential use in other contexts.  

**Rule**:  
If `walls_with_openings` is the required output, the missing step `cut_openings` must be executed after `resolve_door_positions` and `extrude_walls`.  
**Caveat**: This rule is provisional and untested in cases where openings are implicitly defined by other steps (e.g., `resolve_door_positions` alone).  

**Cited Trajectory**: R17 (publication rejected due to missing `walls_with_openings`).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Sequential Processing for Complete Floor-Plan Model  
**Supported Rules:**  
1. **Build Floor Slabs and Wall Footprints First:** `build_floor_slabs` and `build_wall_footprints` must precede wall extrusion to establish foundational geometry.  
2. **Extrude Walls to Create Solids:** `extrude_walls` requires `wall_footprints` (from step 2) to generate `wall_solids` (step 3).  
3. **Resolve Door Positions Before Cutting Openings:** `resolve_door_positions` (step 4) provides coordinates for `cut_openings` (step 5), ensuring accurate openings.  
4. **Publish Only After All Components Are Ready:** `publish` (step 6) depends on `walls_with_openings` (step 5) and other prerequisites in `starting_stock`.  

**Applicability:** Valid for instances with `assembled_plan`, `room_boundaries`, `wall_network`, and `split_axes` in starting_stock.  

**Unresolved Cases:**  
- **Alternative Order:** Could `split_intersections` or `extract_wall_axes` be reordered? The evidence does not rule out dependencies here.  
- **Missing Steps:** If `wall_solids` are missing, `cut_openings` would fail, but this trajectory assumes prior completion.  

**Citation:** Trajectory `R18` (FP11) demonstrates this sequence successfully, with `process_score` reaching 1.0 upon publication.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Door Openings Require Resolving Positions and Cutting Walls**

**Supported Rules:**  
1. **Resolution of door positions** (`resolve_door_positions`) and **cutting openings** (`cut_openings`) are prerequisites for generating `walls_with_openings`, a required component of the `complete_model`.  
2. **Tracing rooms** (`trace_rooms`) and **welding endpoints** (`weld_endpoints`) must occur before resolving door positions, as `room_boundaries` and `wall_network` are dependencies for locating openings.  

**Applicability:**  
This rule applies when the trajectory includes `trace_rooms` and `weld_endpoints` but lacks `resolve_door_positions` and `cut_openings` prior to publication. The sequence `trace_rooms → resolve_door_positions → cut_openings → publish` is necessary to satisfy the `complete_model` requirement.  

**Unresolved Cases:**  
- The trajectory in **R19** failed to include `resolve_door_positions` and `cut_openings`, leading to a rejected publication. This does **not** establish a universal rule (e.g., "always require these steps"), as other trajectories might succeed without them under different conditions (e.g., pre-existing `walls_with_openings`).  
- The absence of `door_positions` and `walls_with_openings` in the final inventory (step 7) confirms that these steps were **not executed**, but does not rule out alternative paths (e.g., using `metric_mosaic` or `calibrate_mosaic` to infer openings).  

**Citation:**  
Trajectory **R19** (instance FP11) demonstrates that omitting `resolve_door_positions` and `cut_openings` results in a rejected publication, while the presence of `room_boundaries` and `wall_network` suggests these steps are logically prior to door-opening operations.  

**Alternative Explanations:**  
- The `assembled_plan` might indirectly encode door positions, potentially bypassing `resolve_door_positions`.  
- If `walls_with_openings` were pre-existing in `starting_stock`, the steps could be skipped, but this is not the case here.  

**Conclusion:**  
The sequence `trace_rooms → resolve_door_positions → cut_openings` is critical for completing the model, but this rule is provisional and context-dependent.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor Slab Construction Sequence  
**Supported Rule**: To produce `floor_slabs`, the sequence `split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` is required, given starting stock including `assembled_plan`, `east_metric`, `source_sheets`, `wall_axes`, and `west_metric`.  
**Applicability**: Valid in cases where the starting inventory includes the listed artifacts and the target output is `floor_slabs`.  
**Unresolved Cases**:  
- **Alternative Path**: Could `trace_rooms` be omitted if `room_boundaries` were pre-existing? The evidence here rules out this possibility, as `room_boundaries` is generated by `trace_rooms` (observed in `available_outputs` after step 3).  
- **Untested Possibility**: Could `split_intersections` or `weld_endpoints` be skipped if `wall_network` were already present? This remains untested in this instance, as the trajectory explicitly includes these steps.  
**Observation Basis**: Trajectory R20 (FP11) demonstrates that `split_intersections`, `weld_endpoints`, and `trace_rooms` are prerequisites for `build_floor_slabs`, culminating in successful publication.  
**Caveat**: This sequence is tied to the specific starting stock and deliverable in this instance; generalization requires further validation.
</trajectory_skill>