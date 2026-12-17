<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution Dependency Chain  
**Supported Rules:**  
1. **Calibration Precedence:** `calibrate_mosaic` must precede `resolve_door_positions` to ensure coordinate alignment.  
2. **Wall Network Requirement:** `resolve_door_positions` depends on `weld_endpoints` (which requires `split_intersections` and `extract_wall_axes`) to establish a coherent wall network.  
3. **Assembled Plan Foundation:** `assembled_plan` (from `stitch_sheets`) is a prerequisite for all subsequent steps, including `trace_rooms` and `resolve_door_positions`.  

**Observations Establish:**  
- In trajectory R01, `resolve_door_positions` (step 6) succeeds only after `weld_endpoints` (step 4), which itself relies on `split_intersections` (step 3) and `extract_wall_axes` (step 2). This confirms a dependency chain:  
  `stitch_sheets` → `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `resolve_door_positions`.  
- The availability of `assembled_plan` in starting_stock validates its role as a foundational input, bypassing the need to reprocess source sheets.  

**Untested Possibilities:**  
- Could `trace_rooms` or `resolve_door_positions` operate independently of `weld_endpoints` in alternative workflows? The evidence does not rule this out, as the trajectory only demonstrates one valid path.  
- Might `calibrate_mosaic` be replaced by separate calibration of fragments (e.g., `calibrate_east_sheet` and `calibrate_west_sheet`) without compromising outcomes? This remains untested.  

**Ruled-Out Cases:**  
- Attempting `resolve_door_positions` before `weld_endpoints` would fail due to missing wall network data (confirmed by the irreversible failure mechanism in the interface rules).  
- Reusing unprocessed source sheets (not `assembled_plan`) would void the candidate, as starting_stock explicitly includes only `assembled_plan` and `source_sheets` (with `assembled_plan` being the active input).  

**Alternative Explanations Preserved:**  
- The sequence might vary if additional tools (e.g., `build_wall_footprints`, `extrude_walls`) are integrated, though they are not used in this trajectory.  
- Coordinate resolution could theoretically bypass `trace_rooms` if door positions are directly inferred from `wall_axes` or `split_axes`, but this is unverified.  

This skill applies to workflows requiring door position tables, emphasizing the necessity of calibration, wall network integrity, and plan assembly as non-negotiable prerequisites.
</trajectory_skill>

<trajectory_skill id="R02">


### Skill: Cutting Openings Requires Resolved Door Positions and Wall Solids  
**Supported Rule**: To produce `walls_with_openings`, the tools `resolve_door_positions` (to locate openings) and `cut_openings` (to execute the cuts) must be applied to `wall_solids`.  
**Applicability**: This rule applies when the target output is `walls_with_openings`, and the inventory includes `door_positions` and `wall_solids`.  
**Observations**:  
- Trajectory R02 failed to include `cut_openings`, resulting in `walls_with_openings` being absent from the final inventory.  
- `resolve_door_positions` was executed, producing `door_positions`, but this alone does not create openings.  
- `wall_solids` existed, indicating walls were extruded, but openings were not cut.  
**Untested Possibility**: Could `cut_openings` be redundant if door positions are implicitly integrated into wall solids?  
**Evidence Rules Out**: The publication rejection confirms `walls_with_openings` was missing, ruling out the possibility that door positions alone suffice.  
**Alternative Explanation**: If `cut_openings` requires additional inputs (e.g., a separate openings list), the trajectory might have lacked such data. However, the absence of `walls_with_openings` in the inventory directly implicates the missing tool.  

**Provisional Conclusion**: The sequence `resolve_door_positions → cut_openings` is necessary for `walls_with_openings`, but dependencies on other tools (e.g., `extrude_walls`) must also be confirmed.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Room Floor Slab Construction Workflow  
**Supported Rules:**  
1. **Sequential Dependency:** To produce `floor_slabs`, the following steps must be executed in order:  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`.  
   - This sequence ensures wall networks are formed, rooms are identified, and slabs are built based on room boundaries.  

2. **Prerequisite Inventory:** The starting stock must include `assembled_plan`, `metric_mosaic`, and `source_sheets` to enable calibration and room tracing.  

**Applicability:**  
Valid when the target deliverable is `floor_slabs` and the initial inventory contains `assembled_plan`, `metric_mosaic`, and `source_sheets`.  

**Unresolved Cases:**  
- **Alternative Room Boundary Methods:** While `trace_rooms` is used here, other tools (e.g., `extract_wall_axes` with custom logic) could theoretically identify rooms. However, this trajectory confirms `trace_rooms` is sufficient for the recorded conditions.  
- **Early Calibration:** The absence of `calibrate_east_sheet`/`calibrate_west_sheet` suggests the `metric_mosaic` in starting stock already provides sufficient alignment, eliminating the need for fragment calibration.  

**Cited Evidence:**  
- Trajectory `R03` (FP04) successfully builds `floor_slabs` via the above sequence without failures.  
- Observations confirm `room_boundaries` are generated before `build_floor_slabs`, validating the dependency.  

**Note:** This skill does not establish an "always" rule; deviations (e.g., missing `room_boundaries`) would invalidate the workflow.
</trajectory_skill>

<trajectory_skill id="R04">


### Skill: Building Floor Slabs as a Required Precondition for Publication  
**Supported Rule**: The `build_floor_slabs` tool must be executed before the `publish` tool to fulfill the `complete_model` deliverable.  
**Applicability**: This rule applies when the starting inventory lacks `floor_slabs` and the `complete_model` requires both `wall_solids` and `floor_slabs`.  
**Observations**:  
- Trajectory R04 failed publication because `floor_slabs` were absent from the inventory (starting_stock did not include it, and it was never generated).  
- The sequence `extrude_walls → trace_rooms → resolve_door_positions → cut_openings → publish` omitted `build_floor_slabs`, which is explicitly required by the work order’s target.  
**Unresolved Case**: The failure could also stem from missing steps (e.g., `build_wall_footprints` or `calibrate_mosaic`), but the evidence directly links the absence of `floor_slabs` to the publication rejection.  
**Alternative Explanation**: If `floor_slabs` were redundantly included in starting_stock, the failure might stem from another missing component, but the trajectory confirms they were not present.  
**Citation**: Trajectory R04 (step 1–5), where `floor_slabs` were never produced.
</trajectory_skill>

<trajectory_skill id="R05">


### Skill: Sequential Processing for Wall Openings  
**Supported Rules:**  
1. **Dependence Chain:** To produce `walls_with_openings`, the sequence `trace_rooms → resolve_door_positions → cut_openings` is required. This ensures room boundaries (`room_boundaries`) inform door placement (`door_positions`), which then enables cutting openings into wall solids (`wall_solids`).  
2. **Inventory Validation:** The starting_stock includes `wall_solids`, making `cut_openings` feasible once `door_positions` are resolved.  
3. **Submission Condition:** `publish` is valid only when `walls_with_openings` is in the inventory, confirmed by the terminal observation.  

**Unresolved Cases:**  
- **Alternative Tool Use:** Could `resolve_door_positions` depend on other inputs (e.g., `metric_mosaic`)? The trajectory does not test this, so it remains unverified.  
- **Parallel Processing:** Might `trace_rooms` and `split_intersections` (from starting_stock) interact? The evidence does not address this.  

**Trajectory ID Reference:**  
- **R05** confirms the sequence works without failures, but does not generalize to all scenarios (e.g., missing `room_boundaries` would block `resolve_door_positions`).  

**Key Distinction:**  
The evidence rules out executing `cut_openings` before `resolve_door_positions` (as `walls_with_openings` was only achievable after both steps). However, it does not confirm if other dependencies (e.g., `wall_network`) could alter this chain.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill: Resolving Door Positions Requires Explicit Calibration  
**Supported Rules**:  
- **Mandatory Step**: `resolve_door_positions` must be executed to produce `door_positions`, as it is the sole tool generating this output.  
- **Dependency Order**: `resolve_door_positions` requires `assembled_plan` (from `stitch_sheets`) and `wall_axes` (from `extract_wall_axes`) as inputs, which are present in the starting stock.  
- **Failure Cause**: The trajectory omitted `resolve_door_positions`, leading to its absence in `available_outputs` during `publish`.  

**Unresolved Cases**:  
- **Alternative Path**: Could `door_positions` be derived from `metric_mosaic` or `wall_network` without explicit calibration? The evidence does not confirm or refute this.  
- **Tool Redundancy**: Steps like `split_intersections` or `weld_endpoints` may not directly contribute to door positioning, but their inclusion in the trajectory suggests untested dependencies.  

**Observations**:  
- Trajectory **R06** failed due to missing `door_positions` (step 4).  
- `resolve_door_positions` was never invoked, despite `assembled_plan` and `wall_axes` being available.  
- The `publish` rejection confirms `door_positions` is a required output not fulfilled.  

**Applicability**: This rule applies when the target output is `door_positions` and the starting stock includes `assembled_plan` and `wall_axes`.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: Floor Slab Construction Dependency  
**Supported Rule**: The `build_floor_slabs` tool is required to produce the `floor_slabs` output, which is a mandatory deliverable. This step must occur after `extrude_walls` to generate `wall_solids`, as the trajectory demonstrates that `wall_solids` alone is insufficient for publication.  

**Applicability**: This rule applies when `wall_solids` exists in the inventory but `floor_slabs` is missing, as observed in trajectory R07. The failure to invoke `build_floor_slabs` directly caused the publication rejection.  

**Unresolved Case**: The trajectory does not test whether `build_floor_slabs` can be applied independently of `extrude_walls` (e.g., if `wall_solids` are pre-existing). However, the evidence rules out the possibility that `floor_slabs` could be generated without `wall_solids` in this instance.  

**Alternative Explanation**: The absence of `floor_slabs` might also stem from insufficient resources (e.g., work units) or a missing prerequisite (e.g., `room_boundaries`), but the trajectory’s inventory includes `assembled_plan` and `metric_mosaic`, which are unrelated to floor slab construction. Thus, the most direct cause is the unexecuted `build_floor_slabs` step.  

**Citation**: Trajectory R07’s publication rejection confirms that `floor_slabs` were not in the inventory at submission, despite `wall_solids` being present. This establishes the necessity of `build_floor_slabs` for task completion.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: **Provisional Rule for Wall Openings Workflow**

**Supported Rule:**  
To produce `walls_with_openings`, the sequence **`extrude_walls` → `resolve_door_positions` → `cut_openings`** must be executed. This ensures `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) are available as prerequisites for `cut_openings`.

**Applicability:**  
This rule applies when the target deliverable is `walls_with_openings` and the inventory lacks `wall_solids` or `door_positions`. The failure in trajectory R08 (step 6) validates this rule: `resolve_door_positions` failed due to missing `wall_solids`, which were never generated in the trajectory.

**Unresolved Cases:**  
- **Alternative Path:** Could `resolve_door_positions` operate without `wall_solids` if door positions are inferred from `wall_axes` or `split_axes`? The evidence rules this out, as the step failed in R08, implying `wall_solids` is a required input.  
- **Tool Dependency:** Does `cut_openings` require both `walls_solids` and `door_positions`? The failure in R08 confirms this, as `resolve_door_positions` could not proceed without `wall_solids`.  

**Citation:**  
Trajectory R08’s step 6 failure (voided candidate) demonstrates that `resolve_door_positions` cannot execute without `wall_solids`, which were never produced in the sequence. This rules out omitting `extrude_walls` in favor of earlier steps like `weld_endpoints`.  

**Note:** This rule is context-specific to the deliverable `walls_with_openings` and does not generalize to other workflows.
</trajectory_skill>

<trajectory_skill id="R09">


### Skill: Constructing a Complete Model Requires Extruding Walls and Cutting Openings  
**Supported Rules**:  
1. **Extrude Walls First**: To generate `walls_with_openings`, the intermediate step `extrude_walls` (producing `wall_solids`) must precede `cut_openings` (which requires `wall_solids` and `door_positions`).  
2. **Door Position Resolution**: `resolve_door_positions` must be executed before `cut_openings` to ensure openings are correctly placed.  
3. **Inventory Completeness**: The `complete_model` deliverable depends on `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `metric_mosaic` being present in the inventory.  

**Applicability**:  
- This trajectory (R09) failed to call `extrude_walls` or `cut_openings`, leaving `walls_with_openings` missing. The `publish` step was rejected because the required artifact was absent.  
- The sequence `extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs → resolve_door_positions` is insufficient without wall extrusion and opening cuts.  

**Unresolved Cases**:  
- **Alternative Path**: Could `walls_with_openings` be derived without `extrude_walls` (e.g., via direct manipulation of `wall_footprints`)? The evidence does not confirm or refute this.  
- **Tool Dependencies**: The absence of `wall_solids` in the trajectory’s inventory suggests `extrude_walls` is mandatory, but this is not explicitly stated in the public tools’ rules.  

**Cited Observations**:  
- Trajectory R09’s final `publish` failed due to missing `walls_with_openings` (step 7).  
- `door_positions` was available (step 6), but `cut_openings` was never invoked.  
- `wall_solids` was never generated, preventing the creation of `walls_with_openings`.  

**Key Inference**:  
The workflow must include `extrude_walls` and `cut_openings` to fulfill the `complete_model` requirement. This trajectory’s omission of these steps invalidates the deliverable, even though other components (e.g., `floor_slabs`, `room_boundaries`) were present.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Wall Network Foundation:** `weld_endpoints` must precede wall-related operations (e.g., `extrude_walls`, `cut_openings`) to ensure coherent wall solids.  
2. **Wall Extrusion Dependency:** `extrude_walls` requires `wall_footprints` (built via `build_wall_footprints`) and `wall_network` (from `weld_endpoints`).  
3. **Door Position Resolution:** `resolve_door_positions` depends on `wall_solids` (produced by `extrude_walls`) and `assembled_plan` (starting stock).  
4. **Openings Integration:** `cut_openings` necessitates `door_positions` and `wall_solids` to generate `walls_with_openings`.  
5. **Final Submission:** `publish` requires all artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) from prior steps.  

**Applicability:**  
This sequence is valid for instances where starting_stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`. The order ensures dependencies are met (e.g., `wall_network` before `extrude_walls`).  

**Unresolved Cases:**  
- **Alternative Reordering:** Could `trace_rooms` or `build_floor_slabs` be executed earlier? The trajectory shows no conflict, but the evidence does not confirm or deny this.  
- **Missing Inputs:** If `wall_footprints` were absent, `extrude_walls` would fail, but the trajectory assumes its presence in starting_stock.  

**Citations:**  
- Trajectory R10 steps 1–8 demonstrate the irreversible progression of operations.  
- Observations confirm each step’s output is added to `available_outputs` without voiding the candidate.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill:  
**"To generate `floor_slabs`, first weld wall endpoints into a network (`weld_endpoints`), then trace room boundaries (`trace_rooms`), and finally build the slabs using the derived room data."**  

### Observations & Applicability:  
1. **Supported by R11**: The trajectory confirms that `weld_endpoints` → `trace_rooms` → `build_floor_slabs` is a valid sequence. The starting_stock included `wall_axes` and `split_axes`, which were used to produce `wall_network` (via `weld_endpoints`), then `room_boundaries` (via `trace_rooms`), enabling `build_floor_slabs` to complete successfully.  
2. **Rules Out Alternatives**: The absence of `room_boundaries` in starting_stock and its production via `trace_rooms` rules out skipping this step. Similarly, `wall_network` (from `weld_endpoints`) is a prerequisite for `trace_rooms` to function.  
3. **Unresolved Cases**:  
   - If `room_boundaries` or `wall_network` were already present in starting_stock, this sequence might be shortened.  
   - The dependency on `metric_mosaic` (from starting_stock) for calibration is untested here but implied by the workflow.  

### Cautions:  
- This sequence assumes the presence of `assembled_plan` and `split_axes` for `weld_endpoints`.  
- The order of `weld_endpoints` before `trace_rooms` is critical; reversing them would fail due to missing inputs.  
- The skill does not account for cases where `floor_slabs` might require additional steps (e.g., calibrating fragments via `calibrate_east_sheet`).  

**Trajectory ID**: R11 (FP04) confirms the validity of this workflow under the recorded conditions.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Wall Foundation First:** `build_wall_footprints` → `extrude_walls` → `cut_openings` must precede floor slab construction and door positioning.  
   - Observations from trajectory **R12** confirm that wall solids (`wall_solids`) are generated before resolving door positions (`door_positions`) and cutting openings (`walls_with_openings`). This establishes a dependency chain where wall geometry must be finalized before openings are applied.  
   - *Untested possibility:* Could `resolve_door_positions` be performed before `extrude_walls`? The evidence rules this out, as `cut_openings` requires `wall_solids` as input.  

2. **Room Boundaries and Floor Slabs:** `trace_rooms` → `build_floor_slabs` must occur after wall extrusion.  
   - Trajectory **R12** shows `room_boundaries` are produced after `wall_solids`, ensuring room identification aligns with wall geometry. This sequence is critical for accurate floor slab placement.  
   - *Alternative explanation:* Could `build_floor_slabs` be skipped if rooms are not required? The deliverable explicitly demands "room floors," so this step is mandatory.  

3. **Door Openings as Final Step:** `cut_openings` must precede `publish`.  
   - Trajectory **R12** completes `cut_openings` (step 6) before `publish` (step 7), confirming door openings are integral to the final model.  
   - *Untested possibility:* Could door openings be omitted? The work order’s target explicitly requires "all scheduled door openings," so this is ruled out.  

**Unresolved Cases:**  
- The role of `split_intersections` or `stitch_sheets` is untested, as they are not used in trajectory **R12**. Their absence does not invalidate the current skill but leaves room for alternative workflows.  
- The necessity of `calibrate_east_sheet`/`calibrate_west_sheet` is unclear, as the starting stock includes `metric_mosaic`—suggesting calibration may be redundant in this instance.  

**Note:** This skill is provisional and applies to the observed conditions in trajectory **R12**. A single example cannot generalize to all cases, and alternative paths may exist depending on starting stock or deliverable requirements.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: Door Position Resolution Dependency  
**Supported Rule**: To generate `door_positions`, the intermediate output `walls_with_openings` (produced by `cut_openings`) must be present. This dependency is inferred from the failure of trajectory R13, where `door_positions` was absent despite having `wall_solids` and `room_boundaries`.  

**Applicability**: This rule applies when the target output is `door_positions` and the inventory lacks `walls_with_openings`. It is critical for workflows requiring door placement in model coordinates.  

**Unresolved Case**: The trajectory did not include `cut_openings`, so it is untested whether `resolve_door_positions` could operate without `walls_with_openings`. However, the absence of `door_positions` in the failed outcome rules out the possibility of generating it independently.  

**Citation**: Trajectory R13 (step 5) failed due to missing `door_positions`, confirming the necessity of `walls_with_openings` as a prerequisite.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill:  
**Sequence for Producing `walls_with_openings`**  
To achieve the deliverable `walls_with_openings`, the following steps are required in this order:  
1. **Extrude walls** (`extrude_walls`) to generate `wall_solids`.  
2. **Trace rooms** (`trace_rooms`) to identify room boundaries (`room_boundaries`).  
3. **Resolve door positions** (`resolve_door_positions`) to determine opening locations (`door_positions`).  
4. **Cut openings** (`cut_openings`) using the resolved door positions to produce `walls_with_openings`.  
5. **Publish** the result once all artifacts are confirmed.  

### Observations & Applicability  
- **Established via R14**: The trajectory confirms that this sequence successfully produces `walls_with_openings` without conflicts. The intermediate outputs (`wall_solids`, `room_boundaries`, `door_positions`) are critical for the final step.  
- **Untested Possibility**: Could `resolve_door_positions` be skipped if door placements are pre-defined? The evidence does not rule this out, as the trajectory assumes door positions are derived from room boundaries.  
- **Evidence Rules Out**: Attempting `cut_openings` before `resolve_door_positions` would fail (missing input). The trajectory’s success validates the dependency chain.  

### Alternative Explanations  
- **Tool Reordering**: Could `trace_rooms` be omitted? Unlikely, as `room_boundaries` are explicitly listed in starting_stock, but the trajectory includes it, suggesting it may be necessary for door position resolution.  
- **Resource Constraints**: The workflow uses 8 work units, leaving 4 unused, implying no strict resource bottleneck in this case.  

This skill applies to instances where `walls_with_openings` is the target and the starting_stock includes `wall_footprints`, `metric_mosaic`, and `assembled_plan`.
</trajectory_skill>

<trajectory_skill id="R15">


### Skill:  
**Provisional Rule:** After identifying room boundaries (`trace_rooms`), the next required step is to build floor slabs (`build_floor_slabs`) to produce the deliverable `floor_slabs`.  

### Observations:  
- The trajectory failed at `publish` because `floor_slabs` was missing from the inventory.  
- `trace_rooms` was executed (producing `room_boundaries`), but `build_floor_slabs` was never called.  
- The starting stock did not include `floor_slabs`, and no prior steps in the trajectory generated it.  
- The required output `floor_slabs` depends on `room_boundaries` (from `trace_rooms`) and likely requires wall solids (`wall_solids`), which were produced via `extrude_walls`.  

### Untested Possibility:  
- Could `build_floor_slabs` be executed before `trace_rooms`? The evidence does not rule this out, but the observed failure suggests that `trace_rooms` must precede it (as `room_boundaries` is a dependency for floor slab placement).  

### Resolved Case:  
- The sequence `trace_rooms → build_floor_slabs` is necessary to satisfy the deliverable `floor_slabs`.  
- The failure in trajectory R15 confirms that omitting `build_floor_slabs` leads to a rejected publication.  

### Alternative Explanation:  
- If `floor_slabs` could be generated from `wall_solids` alone (without `room_boundaries`), the sequence might differ. However, the observed failure rules out this possibility in this instance.  

**Citation:** Trajectory R15 (step 4: `publish` rejection due to missing `floor_slabs`).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Floor and Wall Construction Sequence:**  
   - `build_floor_slabs` must precede `extrude_walls` to ensure floor slabs are available for wall integration.  
   - `extrude_walls` (producing `wall_solids`) must occur before `cut_openings` to enable door opening cuts in wall solids.  
   - **Observation (R16, Step 3–5):** `wall_solids` (Step 3) is a prerequisite for `cut_openings` (Step 5).  

2. **Door Positioning Dependency:**  
   - `resolve_door_positions` (producing `door_positions`) must precede `cut_openings` to define openings in wall solids.  
   - **Observation (R16, Step 4–5):** `door_positions` (Step 4) is a direct input to `cut_openings` (Step 5).  

3. **Publication Trigger:**  
   - `publish` requires all artifacts: `floor_slabs`, `wall_solids`, `walls_with_openings`, and `assembled_plan` (from starting stock).  
   - **Observation (R16, Step 6):** `publish` succeeds only after `walls_with_openings` (Step 5) is available.  

**Unresolved Cases:**  
- **Alternative Path:** If `wall_solids` were missing, `cut_openings` would fail, but this instance avoids that by completing `extrude_walls` (Step 3).  
- **Generalization Limitation:** This sequence assumes starting stock includes `assembled_plan` and `metric_mosaic`, which may not hold in other instances.  

**Caveats:**  
- This trajectory does not validate "always" rules (e.g., `build_wall_footprints` is used here but may not be required in all cases).  
- The success of `publish` depends on the exact outputs in starting stock, which vary by instance.  

**Applicability:** Valid for instances with starting stock including `assembled_plan`, `metric_mosaic`, and `room_boundaries`, and requiring floor/wall/door integration.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `resolve_door_positions` → `cut_openings` must follow `extrude_walls`.  
**Applicability**: Required when the target deliverable is `walls_with_openings` and `wall_solids` exists in the inventory.  
**Observations**:  
- Trajectory R17 (FP04) failed to publish because `walls_with_openings` was missing. The inventory included `wall_solids` (from `extrude_walls`) but lacked `door_positions` and `walls_with_openings`.  
- Steps prior to publication omitted `resolve_door_positions` and `cut_openings`, which are prerequisites for `walls_with_openings` (as per tool dependencies).  
**Untested Possibility**: Could `cut_openings` operate without `door_positions`? The evidence rules this out in this instance, as `door_positions` is a required input for `cut_openings` (implied by tool logic).  
**Alternative Explanations**: If `door_positions` were already present in starting_stock, this workflow might succeed. However, the starting_stock for FP04 only includes `assembled_plan`, `metric_mosaic`, and `source_sheets`, which do not include `door_positions`.  
**Citation**: Trajectory R17 (FP04) demonstrates that omitting `resolve_door_positions` and `cut_openings` leads to publication rejection.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Completing the Floor-Plan Model  
**Supported Rule**: To deliver a complete model (`complete_model`), the following steps must be performed in sequence:  
1. **Resolve door positions** (`resolve_door_positions`) to determine opening locations.  
2. **Cut openings** (`cut_openings`) to create walls_with_openings.  
3. **Build floor slabs** (`build_floor_slabs`) to finalize the floor structure.  

**Applicability**: These steps are required if the deliverable includes scheduled door openings and room floors. The observed trajectory failed to include these steps, leaving the model incomplete.  

**Unresolved Cases**:  
- The trajectory did not test whether `cut_openings` or `build_floor_slabs` could be omitted in cases where door openings are absent or floors are not required.  
- The order of `resolve_door_positions` relative to other steps (e.g., `trace_rooms`) remains untested.  

**Evidence**:  
- Trajectory `R18` failed publication because `walls_with_openings` and `floor_slabs` were missing from the inventory.  
- The starting_stock included `wall_axes` and `assembled_plan`, but no door-related outputs or floor slabs.  
- The sequence of steps (split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → trace_rooms → publish) omitted critical prerequisites for the deliverable.  

**Alternative Explanations**:  
- The rejection might have been due to missing artifacts unrelated to the listed steps (e.g., calibration outputs like `east_metric` or `west_metric`).  
- The `metric_mosaic` might have been insufficient for alignment, though this was not explicitly tested.  

**Conclusion**: The observed failure rules out the possibility of completing the model without `walls_with_openings` and `floor_slabs`. However, this single instance cannot confirm whether these steps are always required or if exceptions exist.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill:  
**To produce `walls_with_openings`, the sequence `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required.**  

### Observations:  
1. **Necessity of `wall_solids` and `door_positions`:**  
   - The trajectory successfully generated `walls_with_openings` only after `wall_solids` (via `extrude_walls`) and `door_positions` (via `resolve_door_positions`) were available. This establishes that `cut_openings` depends on both inputs.  
   - **Untested possibility:** Could `door_positions` be derived from other tools (e.g., `split_intersections` or `trace_rooms`)? The evidence rules this out here, as `resolve_door_positions` was explicitly used.  

2. **Order of operations:**  
   - `build_wall_footprints` and `extrude_walls` must precede `resolve_door_positions` and `cut_openings`. The trajectory’s success confirms this sequence, but alternative orderings (e.g., resolving doors before extruding walls) remain untested.  

3. **Exclusion of alternatives:**  
   - The trajectory does not use `calibrate_east_sheet`, `calibrate_west_sheet`, or `stitch_sheets`, suggesting these are irrelevant to the deliverable. However, their absence does not confirm they are always unnecessary—only that they were not required in this instance.  

### Reservations:  
- **Generalizability:** This sequence works for `walls_with_openings` in this case, but other workflows (e.g., using `wall_network` instead of `wall_footprints`) might yield valid results.  
- **Tool redundancy:** `split_intersections` or `weld_endpoints` could theoretically refine wall geometry, but their absence here does not invalidate their potential utility in other contexts.  

**Cited trajectory:** R19 (successful publication of `walls_with_openings`).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill:  
**Sequence for Walls with Openings**  
To produce `walls_with_openings`, first extrude walls (`extrude_walls`) to generate `wall_solids`, then resolve door positions (`resolve_door_positions`) to determine opening locations, and finally cut openings (`cut_openings`). This sequence is supported by trajectory R20, where these steps were executed in order to meet the required output.  

### Observations:  
- **Established**: The trajectory confirms that `extrude_walls` (step 1) and `resolve_door_positions` (step 2) are prerequisites for `cut_openings` (step 3). The availability of `door_positions` after step 2 enables the successful execution of `cut_openings` in step 3.  
- **Untested Possibility**: Alternative workflows might exist where door positions are inferred without explicitly resolving them (e.g., pre-existing data). However, this instance rules out skipping `resolve_door_positions` as a valid shortcut, since its absence would leave `cut_openings` without required input.  
- **Alternative Explanations**: If `door_positions` were already available from another source (e.g., `room_boundaries`), `resolve_door_positions` could be omitted. However, the trajectory’s success depends on this step, so its necessity is context-specific.  

### Applicability:  
This sequence applies when door positions are not pre-defined and require explicit resolution. It does not generalize to all scenarios, as other workflows might bypass `resolve_door_positions` under different conditions.  

### Citation:  
Trajectory R20 (FP04) demonstrates the validity of this sequence, but no single example establishes universal rules.
</trajectory_skill>