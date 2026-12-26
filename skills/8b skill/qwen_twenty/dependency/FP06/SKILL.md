<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution via Wall Network Integration  
**Supported Rules**:  
1. **Dependency Chain**: To generate `door_positions`, the sequence `calibrate_mosaic → extract_wall_axes → split_intersections → weld_endpoints` must first create `wall_network`. This ensures the wall framework is geometrically coherent before resolving door placements.  
2. **Publication Condition**: `publish` requires `door_positions` and all intermediate outputs (`assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, `wall_network`) to be present in the inventory.  
3. **Single-Use Processing**: Repeating steps (e.g., recalibrating) after completion voids the candidate, so steps must be executed once in the correct order.  

**Observations**:  
- Trajectory R01 successfully achieved `task_success` by resolving door positions (step 5) and publishing (step 6).  
- `resolve_door_positions` depended on `wall_network` (produced in step 4) and `assembled_plan` (from starting_stock).  
- The process_score increased incrementally, confirming each step’s contribution to the deliverable.  

**Unresolved Cases**:  
- **Alternative Path**: Could `door_positions` be derived without `split_intersections`? Evidence rules this out, as `split_intersections` produces `split_axes`, a prerequisite for `wall_network`.  
- **Order Flexibility**: Could steps like `calibrate_mosaic` be delayed? The trajectory’s success implies calibration must precede axis extraction for metric alignment.  

**Applicability**: Valid for work orders requiring door-position tables where `assembled_plan` and fragmented sheets (`source_sheets`) are starting assets.
</trajectory_skill>

<trajectory_skill id="R02">


### Skill: Floor Slab Construction Dependency Chain  
**Applicability:** When the target deliverable is `floor_slabs` and the starting inventory includes `assembled_plan` and `metric_mosaic`.  
**Supported Rules:**  
1. **Sequential Processing:**  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs` is a required chain to produce `floor_slabs`.  
   - *Observation:* Trajectory R02 confirms this sequence (steps 1–6) generates `floor_slabs` as the final output before publication.  

2. **Intermediate Outputs:**  
   - `wall_network` (from `weld_endpoints`) and `room_boundaries` (from `trace_rooms`) are critical intermediates.  
   - *Observation:* These outputs are explicitly listed in the inventory after their respective steps, validating their necessity.  

**Unresolved Cases:**  
- **Alternative Path:** Could `build_wall_footprints` be skipped if `wall_network` is pre-existing?  
  - *Evidence Rules Out:* In R02, `build_wall_footprints` is executed after `weld_endpoints`, implying `wall_network` alone is insufficient.  
- **Calibration Role:** Is `calibrate_east_sheet`/`calibrate_west_sheet` required if `assembled_plan` is already present?  
  - *Evidence Rules Out:* R02 skips calibration tools, relying on `assembled_plan` and `metric_mosaic` directly.  

**Caveats:**  
- This chain is validated in R02 but may not generalize to all scenarios (e.g., if wall data is incomplete).  
- `metric_mosaic` and `assembled_plan` are prerequisites, but their calibration steps are not tested here.  

**Citation:** Trajectory R02 (steps 1–7) demonstrates the sequence leading to successful publication of `floor_slabs`.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Floor Slabs as Required Component for Complete Model

**Supported Rule**:  
If the target deliverable explicitly includes "room floors," the `build_floor_slabs` tool must be executed **before** the final `publish` step. This is necessary to ensure the complete_model artifact includes the required floor slabs.

**Applicability**:  
This rule applies to work orders where the `required_output` is `complete_model` and the target explicitly mentions "room floors and walls." It is derived from the observation that the trajectory **R03** failed to include `build_floor_slabs`, even though the target required room floors. The publication rejection (task_success: false) implies that missing floor slabs invalidated the deliverable.

**Observations**:  
- **Trajectory R03** executed steps up to `cut_openings` but omitted `build_floor_slabs`.  
- The final `publish` step was rejected, suggesting that the absence of `floor_slabs` in the inventory (as it was not produced) caused the failure.  
- Starting_stock did not include `floor_slabs`, and no prior steps generated them.  

**Unraveled Possibilities**:  
- **Tested**: The sequence of steps (extracting axes, splitting, welding, building walls, resolving doors, cutting openings) is valid for wall and door components.  
- **Ruled Out**: The absence of `floor_slabs` directly caused the publication rejection, confirming their necessity for the complete_model.  
- **Unresolved**: Whether `build_floor_slabs` is always required for all `complete_model` deliverables (e.g., if the target excludes floors). This requires further testing with variations of the work order.  

**Alternative Explanations**:  
- The rejection might have been due to other missing outputs (e.g., `room_boundaries` or `wall_network`), but the trajectory’s inventory after `cut_openings` included all required wall-related artifacts.  
- The `metric_mosaic` and `assembled_plan` from starting_stock may have been sufficient for calibration, but floor slabs were explicitly required by the target.  

**Actionable Insight**:  
When the target includes "room floors," ensure `build_floor_slabs` is called **before** `publish`. This avoids publication rejections due to incomplete artifacts.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill:  
**Rule**: To deliver walls with scheduled openings, resolve door positions first, then cut openings.  
**Applicability**: This sequence is required when the target output is `walls_with_openings` and the starting inventory includes `door_positions` (from `resolve_door_positions`) and `wall_solids` (implied by `wall_network`/`wall_footprints`).  
**Unresolved Case**: The trajectory failed to execute `cut_openings`, which is the direct producer of the required output. This does not rule out the possibility that other steps (e.g., `extrude_walls` or `weld_endpoints`) could indirectly enable openings, but the evidence here confirms that `cut_openings` is the missing prerequisite.  
**Observations**:  
- Trajectory R04’s publication failed because `walls_with_openings` was never generated.  
- `resolve_door_positions` (step 1) and `trace_rooms` (step 2) were executed but did not fulfill the required output.  
- The required operation `cut_openings` was omitted, despite `door_positions` being available.  
**Alternative Explanation**: If `wall_solids` were already present (from `extrude_walls`), `cut_openings` could proceed. However, the starting_stock does not explicitly list `wall_solids`, so this remains untested.  

**Citation**: Trajectory R04 (FP06) shows that resolving door positions alone is insufficient; the missing `cut_openings` step directly invalidates the deliverable.
</trajectory_skill>

<trajectory_skill id="R05">


### Skill: Wall Openings Workflow  
**Supported Rules**:  
1. **Sequential Dependency**: To produce `walls_with_openings`, the following steps must occur in order:  
   - Extract wall axes (`extract_wall_axes`).  
   - Split axes at intersections (`split_intersections`).  
   - Weld endpoints into a network (`weld_endpoints`).  
   - Build wall footprints (`build_wall_footprints`).  
   - Extrude walls into solids (`extrude_walls`).  
   - Resolve door positions (`resolve_door_positions`).  
   - Cut openings using resolved positions (`cut_openings`).  
   - Publish the final output.  

2. **Inventory Validation**: The trajectory confirms that `walls_with_openings` is achievable only after `door_positions` and `wall_solids` are available.  

**Applicability**:  
This workflow applies to tasks requiring walls with scheduled openings, provided the starting inventory includes `assembled_plan`, `metric_mosaic`, and `source_sheets`.  

**Unresolved Cases**:  
- **Alternative Order**: Could `resolve_door_positions` be performed earlier? The evidence rules this out, as `cut_openings` depends on both `wall_solids` and `door_positions`.  
- **Redundancy**: Steps like `split_intersections` and `weld_endpoints` are critical for forming a valid wall network, but their necessity is confirmed by the trajectory’s success.  

**Citation**: Trajectory `R05` (FP06) demonstrates this workflow’s validity, with all steps contributing to the final accepted publication.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill: Door Position Resolution Dependency  
**Rule**: When the target output is `door_positions`, the required processing step is `resolve_door_positions`, which locates openings in model coordinates.  
**Applicability**: This rule applies when the deliverable requires explicit door placement data, as inferred from the work order's target.  
**Unresolved Cases**: The trajectory in **R06** failed to use `resolve_door_positions`, suggesting it was either omitted or misordered. The evidence rules out alternative paths (e.g., wall extrusion or axis splitting) as sufficient for generating door positions.  
**Observations**:  
- **R06**’s steps focused on wall network creation (`split_intersections`, `weld_endpoints`, `extrude_walls`) but omitted `resolve_door_positions`, leading to a publication rejection.  
- The starting stock included `assembled_plan` and `metric_mosaic`, which are prerequisites for calibration but not directly tied to door positioning.  
**Preserved Alternative**: While `resolve_door_positions` is the only tool producing `door_positions`, other workflows might require it in conjunction with wall solids or openings. However, this instance confirms its necessity for the stated deliverable.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Floor Slab Construction Dependency**

**Supported Rule**:  
To fulfill the task of delivering floor slabs for enclosed rooms, the `build_floor_slabs` tool must be executed **after** establishing wall networks and footprints. This step is critical for generating the required output `floor_slabs`, which is explicitly mandated by the work order.

**Applicability**:  
This rule applies when the starting inventory includes `assembled_plan`, `metric_mosaic`, and `wall_axes` (as in this instance), and the target deliverable is `floor_slabs`. It assumes that wall structures (e.g., `wall_network`, `wall_footprints`) are already processed, as these are prerequisites for defining room boundaries and slab geometries.

**Unresolved Cases**:  
- **Alternative Path**: If `floor_slabs` could be derived indirectly (e.g., via `metric_mosaic` calibration), this trajectory’s rejection might suggest a missing step. However, the tools list explicitly ties `floor_slabs` to `build_floor_slabs`, ruling out such an alternative in this context.  
- **Tool Availability**: If `build_floor_slabs` were unavailable or redundant in another workflow, this rule might not hold. However, the current tools do not support such a scenario.  

**Evidence from Trajectory R07**:  
- The trajectory omitted `build_floor_slabs`, leading to a publication rejection despite completing wall-related steps.  
- The `floor_slabs` output was never generated, directly linking the missing tool to task failure.  

**Caveat**:  
This single instance does not establish a universal "always" rule. For example, if `floor_slabs` were already present in `starting_stock`, this step might be unnecessary. However, in this case, the evidence definitively rules out task completion without it.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Wall Openings Workflow  
**Supported Rules:**  
1. **Sequence Dependency:** `stitch_sheets` → `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` are foundational steps for creating a coherent wall network. These steps are validated as irreversible and necessary for subsequent operations.  
2. **Excluded Step:** `trace_rooms` is not required for producing `walls_with_openings`. Its failure (trajectory R08, step 6) does not directly impact the target output, indicating it is an alternative path not aligned with the deliverable.  
3. **Missing Critical Steps:** The trajectory lacks `resolve_door_positions` and `cut_openings`, which are prerequisites for `walls_with_openings`. This absence explains the task failure, as the required output was never generated.  

**Observations:**  
- Trajectory R08 successfully completes steps 1–5, producing `wall_network` but not the final deliverable.  
- The failure of `trace_rooms` (step 6) is an irreversible failure, but it does not invalidate earlier steps.  
- The required output `walls_with_openings` is unattainable without `cut_openings`, which was never executed.  

**Unresolved Cases:**  
- Whether `resolve_door_positions` is a mandatory predecessor to `cut_openings` remains untested in this instance.  
- Alternative paths (e.g., bypassing `trace_rooms`) may still yield valid outcomes, but this trajectory does not confirm or refute them.  

**Citation:** Trajectory R08 (steps 1–6), observations from `inspect` receipts, and the terminal `task_success: false` outcome.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Wall Extrusion and Opening Cuts for Complete Model  
**Supported Rules:**  
1. **Extrusion and Openings Requirement:** After building wall footprints (`wall_footprints`) and resolving door positions (`door_positions`), **extrude walls** to generate `wall_solids` and **cut openings** using `door_positions` to produce `walls_with_openings`. These are prerequisites for the `complete_model` deliverable.  
   - **Applicability:** Valid in cases where `wall_footprints` and `door_positions` are confirmed (as in this trajectory).  
   - **Ruled Out:** The trajectory’s publication failure directly rules out omitting `extrude_walls` and `cut_openings` as viable shortcuts.  

2. **Order of Operations:**  
   - **Tested Possibility:** `extrude_walls` must precede `cut_openings` to ensure wall solids exist before openings are cut.  
   - **Unresolved:** The trajectory does not confirm whether `stitch_sheets` or `calibrate_mosaic` were required, but their absence in the steps does not invalidate this rule.  

**Unresolved Cases:**  
- The rejection of `publish` could stem from missing outputs beyond `extrude_walls`/`cut_openings` (e.g., `floor_slabs` or `room_boundaries`), but the trajectory’s `build_floor_slabs` and `trace_rooms` steps suggest these were completed.  
- Alternative explanations for publication failure (e.g., resource limits, tool-specific constraints) remain untested in this instance.  

**Citation:** Trajectory `R09` (FP06) observes that omitting `extrude_walls` and `cut_openings` led to a rejected publication, establishing their necessity.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Completion Sequence  
**Applicability:** When starting stock includes `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, `wall_footprints`, `wall_network`, and `wall_solids`, the sequence `resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs → publish` reliably produces a valid `complete_model`.  

**Observations:**  
- The trajectory (R10) confirms that resolving door positions (`door_positions`) enables `cut_openings` to generate `walls_with_openings`, which is a prerequisite for `trace_rooms` to identify `room_boundaries`.  
- `build_floor_slabs` requires no prior dependencies beyond the starting stock, but its execution here aligns with the target deliverable of "room floors and walls."  
- The final `publish` succeeds only after all required outputs (including `floor_slabs`, `walls_with_openings`, and `room_boundaries`) are in the inventory.  

**Untested Possibilities:**  
- Alternative orderings (e.g., `trace_rooms` before `cut_openings`) might work if door positions are not required for room tracing.  
- The absence of `calibrate_east_sheet`/`calibrate_west_sheet` in the trajectory suggests their outputs (`east_metric`, `west_metric`) are not critical for this instance’s workflow.  

**Evidence Rules Out:**  
- Repeating steps (e.g., `resolve_door_positions` again) would void the candidate, as confirmed by the irreversible failure rule.  
- Missing inputs (e.g., `wall_solids` absent) would prevent `cut_openings` from completing, as seen in the trajectory’s dependency chain.  

**Limitation:** This sequence is validated for FP06 but cannot be generalized as an "always" rule. Other instances may require calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`) or different processing orders.
</trajectory_skill>

<trajectory_skill id="R11">


### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required. This chain ensures wall solids are prepared, door positions are resolved, and openings are cut.  
**Applicability**: Valid for trajectories where `walls_with_openings` is the target output, and starting stock includes `wall_axes`, `assembled_plan`, and `metric_mosaic`.  
**Unresolved Cases**:  
- **Alternative Path**: Could `build_wall_footprints` be omitted if `wall_solids` is directly derived from `wall_axes`? The evidence does not rule this out, as `wall_footprints` is a prerequisite for `extrude_walls` in this case.  
- **Order Flexibility**: Is `split_intersections` strictly necessary? The trajectory includes it, but the starting stock already contains `wall_axes`, which might suffice for `extrude_walls` without splitting.  
**Ruled Out**:  
- `cut_openings` cannot precede `resolve_door_positions` (the trajectory shows `resolve_door_positions` must occur first).  
- `walls_with_openings` cannot be produced without `door_positions` (confirmed by the successful completion of `cut_openings` in step 6).  

**Citation**: Trajectory `R11` (FP06) demonstrates this workflow leading to a successful publication.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: **Sequential Wall and Room Preparation for Floor Slabs**  
**Supported Rules**:  
1. **Wall Network Foundation**: `weld_endpoints` must precede wall-related operations (e.g., `build_wall_footprints`) to ensure a unified wall network (`wall_network`).  
2. **Wall Footprints as Basis**: `build_wall_footprints` must occur before `trace_rooms` to define room boundaries using wall footprints.  
3. **Room Boundaries Required**: `trace_rooms` is mandatory to generate `room_boundaries`, which are prerequisites for `build_floor_slabs`.  
4. **Direct Output Dependency**: `build_floor_slabs` requires `room_boundaries` and prior wall operations to produce the final deliverable (`floor_slabs`).  

**Applicability**:  
This sequence is validated in trajectory **R12** (FP06), where the steps `weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs` incrementally build dependencies. The process score (0.2 → 0.4 → 0.6 → 0.8 → 1.0) confirms each step contributes to task success.  

**Unresolved Cases**:  
- **Alternative Order**: Could `build_wall_footprints` be deferred after `trace_rooms`? The evidence rules this out in R12, as `room_boundaries` alone cannot generate wall footprints.  
- **Skippable Steps**: Is `weld_endpoints` strictly necessary? While not explicitly tested here, its inclusion in the trajectory suggests it is critical for wall network integrity.  

**Caveat**: This skill applies to instances with `starting_stock` including `assembled_plan`, `metric_mosaic`, and `split_axes`. Other configurations may require adjustments.  

**Cited Evidence**: Trajectory R12 (FP06) demonstrates the sequence’s validity, with `floor_slabs` successfully published after all prerequisites are met.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: **Resolving Door Positions is a Required Precondition for Publication**

#### **Supported Rules**  
1. **Dependency Rule**: The output `door_positions` (required for publication) is produced exclusively by the `resolve_door_positions` tool.  
   - **Applicability**: This tool must be executed *after* `build_wall_footprints` (to ensure wall footprints are available) and *before* `publish` (to satisfy the task's required output).  
   - **Evidence**: In trajectory R13, `door_positions` was absent from the final inventory, leading to publication rejection. The steps omitted `resolve_door_positions`, confirming its necessity.  

2. **Ordering Rule**: `resolve_door_positions` must precede `publish` but follows `build_wall_footprints`.  
   - **Applicability**: Valid only when `wall_solids` (from `extrude_walls`) and `split_axes` (from `split_intersections`) are already in the inventory.  
   - **Evidence**: Trajectory R13 executed `extrude_walls` but skipped `resolve_door_positions`, violating this order.  

#### **Unresolved Cases**  
- **Alternative Explanation**: Could `wall_network` (from `weld_endpoints`) or `assembled_plan` implicitly encode door positions?  
  - **Ruled Out**: The `door_positions` output is explicitly required by the task, and no other tool produces it. The absence of `door_positions` in the final inventory confirms this.  
- **Untested Possibility**: Could `calibrate_mosaic` or `stitch_sheets` indirectly enable door position resolution?  
  - **Status**: Untested. The trajectory does not explore this path, so it remains a potential alternative.  

#### **Key Observations**  
- **Critical Missing Step**: `resolve_door_positions` was never called in R13, directly causing the publication failure.  
- **Inventory Constraints**: The starting stock included `split_axes` and `wall_axes`, but these are insufficient for resolving door positions without explicit tool execution.  

#### **Applicability**  
This skill applies to tasks requiring `door_positions` as a deliverable, where the workflow includes `build_wall_footprints` and `extrude_walls`. It does **not** apply to tasks where door positions are derived from other outputs (e.g., `metric_mosaic`).  

#### **Citation**  
Trajectory R13 (FP06) demonstrates that omitting `resolve_door_positions` results in a failed publication, while its inclusion would satisfy the required output.
</trajectory_skill>

<trajectory_skill id="R14">


### Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Dependency Chain**:  
   - `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish`.  
   - Each step produces an output required by the subsequent step (e.g., `wall_network` enables `wall_solids`, and `door_positions` enables `walls_with_openings`).  

2. **Publication Threshold**:  
   - `publish` requires all outputs in the final inventory: `floor_slabs`, `walls_with_openings`, `room_boundaries`, `metric_mosaic`, and `assembled_plan`.  

**Applicability**:  
- Valid when starting_stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`.  
- Assumes no missing intermediate steps (e.g., `split_intersections` or `calibrate_*` tools are not needed in this trajectory).  

**Unresolved Cases**:  
- **Alternative Paths**: Could `trace_rooms` or `build_floor_slabs` be reordered? The evidence does not test this, so the sequence here is provisional.  
- **Tool Redundancy**: The absence of `calibrate_east_sheet`/`west_sheet` or `stitch_sheets` suggests the `assembled_plan` was already pre-registered, avoiding calibration steps.  

**Observations**:  
- Trajectory R14’s success confirms the dependency chain and publication criteria.  
- No irreversible failures, and all steps incrementally increase `process_score` toward 1.0.  

**Caveats**:  
- This sequence assumes starting_stock completeness and does not account for missing tools (e.g., `split_intersections` could affect `wall_network` quality).  
- A failed episode might retain partial outputs (e.g., `wall_solids` without `cut_openings`), but this case does not test such scenarios.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Floor Slab Construction Dependency  
**Supported Rule**: If the required deliverable is `floor_slabs`, then `build_floor_slabs` must be executed before publication.  
**Applicability**: This rule applies to work orders requiring `floor_slabs` as the final output, particularly when starting stock lacks `floor_slabs` and the trajectory includes steps like `extrude_walls`, `resolve_door_positions`, and `cut_openings` but omits `build_floor_slabs`.  
**Observations**:  
- In trajectory **R15**, the `publish` step failed despite completing steps to generate `wall_solids`, `door_positions`, and `walls_with_openings`. The required `floor_slabs` was never produced, as `build_floor_slabs` was not called.  
- The starting stock included `wall_network` and `assembled_plan`, but these alone do not suffice to generate `floor_slabs`.  
**Unresolved Cases**:  
- The example does not confirm whether `build_floor_slabs` is universally required or if alternative workflows (e.g., deriving slabs from `wall_solids` via unlisted steps) could suffice.  
- The rejection of `publish` could stem from missing outputs other than `floor_slabs` (e.g., unmentioned dependencies in the work order).  
**Caveat**: This rule is provisional; further evidence is needed to determine if `build_floor_slabs` is always required or if exceptions exist.  

**Cited Trajectory**: R15 (failed publication due to absence of `floor_slabs`).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Dependency Chain:** `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish` is a valid sequence to achieve the required output `complete_model`.  
   - *Applicability:* This order ensures intermediate outputs (e.g., `wall_solids`, `door_positions`, `walls_with_openings`, `room_boundaries`, `floor_slabs`) are generated in a logically dependent sequence.  
   - *Observation:* Trajectory R16 successfully completes all steps in this order, with each action adding a required artifact (e.g., `walls_with_openings` enables `publish`).  

2. **Publication Trigger:** `publish` requires all artifacts in `starting_stock` plus `floor_slabs`, `walls_with_openings`, and `room_boundaries`.  
   - *Applicability:* The final step depends on prior outputs being available, as confirmed by the terminal `process_score` of 1.0.  
   - *Observation:* Trajectory R16’s `publish` step is valid because all required outputs (e.g., `floor_slabs`, `walls_with_openings`) are present.  

**Unresolved Cases:**  
- **Alternative Sequences:** The trajectory does not test whether other orders (e.g., `trace_rooms` before `extrude_walls`) could also produce a valid model.  
- **Missing Dependencies:** If `wall_solids` were absent, `cut_openings` would fail, but this case does not explore such a scenario.  

**Caveats:**  
- This skill is provisional and derived from a single successful trajectory. It cannot establish universal rules (e.g., whether `trace_rooms` is always required).  
- The example rules out invalid sequences (e.g., attempting `publish` before `build_floor_slabs`), but untested possibilities (e.g., omitting `split_intersections`) remain unresolved.  

**Cited Evidence:**  
- Trajectory R16 (FP06) confirms the dependency chain and publication success.  
- Observations show each step’s output is critical for subsequent actions, with no irreversible failures.
</trajectory_skill>

<trajectory_skill id="R17">


### Skill: Building Floor Slabs is a Required Precondition for Publication  
**Applicability**: When the required deliverable includes room floors and walls with door openings, and the inventory lacks `floor_slabs` after completing wall-related operations.  
**Observations**:  
- The trajectory failed to include `build_floor_slabs`, resulting in the absence of `floor_slabs` in the inventory at publication.  
- The `publish` step was rejected, consistent with missing `floor_slabs` (required for `complete_model`).  
- The available outputs after step 4 included `walls_with_openings`, `door_positions`, and other wall components but not `floor_slabs`.  

**Untested Possibility**:  
- Could other missing outputs (e.g., `room_boundaries`, `wall_network`) also contribute to the rejection?  
- **Ruled Out**: The starting stock included `wall_network`, and all wall operations (e.g., `extrude_walls`, `cut_openings`) were completed. The rejection specifically points to missing floor components.  

**Alternative Explanations**:  
- The `complete_model` might require additional steps (e.g., `trace_rooms`, `calibrate_mosaic`) not explicitly tested in this trajectory.  
- The rejection could stem from unobserved dependencies (e.g., missing calibration steps).  

**Actionable Rule**:  
If `floor_slabs` are not present in the inventory before `publish`, the deliverable is incomplete. Always execute `build_floor_slabs` after wall operations but before finalizing the model.  

**Citation**: Trajectory `R17` (FP06) shows the absence of `floor_slabs` at publication, correlating with the rejected task.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, first generate `wall_footprints` (via `build_wall_footprints`), then extrude them into `wall_solids` (via `extrude_walls`), and finally cut openings using `cut_openings`. This sequence is validated by trajectory **R18**, where the steps completed successfully and triggered publication.  

**Observations**:  
- The trajectory confirms that `walls_with_openings` depends on prior outputs: `wall_footprints` → `wall_solids` → `walls_with_openings`.  
- The `cut_openings` step requires `wall_solids` as input, which is produced by `extrude_walls`.  
- The starting_stock included `door_positions` and `split_axes`, but these were not directly used in the critical path for this deliverable.  

**Unresolved Cases**:  
- Alternative paths (e.g., bypassing `wall_footprints` via `wall_network`) remain untested.  
- The role of `door_positions` in opening placement is not explicitly validated here.  

**Applicability**: This sequence applies when `walls_with_openings` is the target and the starting inventory includes `assembled_plan`, `door_positions`, and `split_axes`.  

**Caveat**: This rule is derived from a single successful trajectory and does not preclude other valid workflows.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill:  
**Rule**: If `room_boundaries` is present, then `build_floor_slabs` must be executed to produce `floor_slabs` before publication.  
**Applicability**: This rule applies when the target deliverable requires `floor_slabs` and `room_boundaries` is already in the inventory.  
**Observations**:  
- In trajectory R19, `room_boundaries` was generated via `trace_rooms` (step 4), but `build_floor_slabs` was never executed.  
- The final `publish` step failed because `floor_slabs` (the required output) was missing.  
- The inventory after step 4 included `room_boundaries` but not `floor_slabs`, confirming the necessity of `build_floor_slabs` for completion.  

**Unresolved Cases**:  
- The absence of `floor_slabs` in the trajectory does not confirm an "always" rule, as other workflows might require different steps (e.g., if `floor_slabs` is derived from another tool).  
- Alternative explanations: Perhaps `build_floor_slabs` depends on unlisted prerequisites (e.g., `wall_solids` or `metric_mosaic`), but the evidence does not rule this out.  

**Citation**: Trajectory R19 (step 4) shows `room_boundaries` exists without `floor_slabs`, and publication fails due to missing `floor_slabs`. This rules out the possibility that `room_boundaries` alone satisfies the target deliverable.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor-Plan Completion Workflow  
**Supported Rules:**  
1. **Sequential Dependency:**  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish`  
   - Each step's output is a prerequisite for the next (e.g., `wall_solids` from `extrude_walls` is required for `cut_openings`).  
   - **Applicability:** When starting_stock includes `assembled_plan`, `door_positions`, `metric_mosaic`, `split_axes`, `wall_axes`, and `wall_network` (as in trajectory R20).  

2. **Publication Trigger:**  
   - `publish` is valid only when all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) are in `available_outputs`.  
   - **Applicability:** After completing all non-publication steps, as observed in R20.  

**Unresolved Cases:**  
- **Alternative Paths:** If `assembled_plan` or `metric_mosaic` were missing, calibrating sheets (`calibrate_east_sheet`, `calibrate_west_sheet`, `stitch_sheets`) might be required, but this is ruled out in R20 due to starting_stock.  
- **Missing Steps:** If `room_boundaries` were absent, `trace_rooms` would be mandatory, but R20’s success implies it was already present.  

**Caveats:**  
- This sequence assumes starting_stock includes `assembled_plan` and `door_positions`, which may not hold in other instances.  
- A single successful trajectory (R20) does not confirm this is the only valid workflow; alternative orders (e.g., `weld_endpoints` before `extrude_walls`) could exist but are not tested here.  

**Citation:** Trajectory R20 (FP06) demonstrates the workflow’s validity under the given conditions.
</trajectory_skill>