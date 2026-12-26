<trajectory_skill id="R01">


### Skill: Door Position Resolution via Sheet Calibration and Wall Network Construction  
**Applicability**: When the target output is `door_positions` and the starting inventory includes `east_metric` and `source_sheets`, this sequence ensures the required deliverable.  
**Supported Rules**:  
1. **Calibrate both fragments**: `calibrate_west_sheet` produces `west_metric`, which is required to stitch sheets into `assembled_plan`.  
2. **Sheet stitching**: `stitch_sheets` combines `east_metric` and `west_metric` into `assembled_plan`, enabling subsequent wall analysis.  
3. **Wall axis extraction**: `extract_wall_axes` generates `wall_axes`, which are split into `split_axes` to resolve intersections.  
4. **Wall network formation**: `weld_endpoints` creates `wall_network`, a prerequisite for `resolve_door_positions` to map openings.  
**Tested Validity**:  
- The trajectory confirms that this sequence produces `door_positions` (step 6) and achieves publication acceptance (step 7).  
- **Ruled Out**: Alternative paths omitting `stitch_sheets` or `weld_endpoints` would lack the `assembled_plan` or `wall_network` dependencies, failing to resolve door positions.  
**Unresolved Cases**:  
- If `source_sheets` were absent, calibrating fragments alone might insufficiently align data.  
- If `resolve_door_positions` fails, untested causes could include missing `door_positions` inputs or conflicting geometries.  

**Citation**: Trajectory R01 (FP05) validates this sequence as successful.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Floor Slab Construction Dependency Chain  
**Rule**: To produce `floor_slabs`, the following steps must be executed in sequence:  
1. **Stitch sheets** (`stitch_sheets`) to create `assembled_plan`.  
2. **Extract wall axes** (`extract_wall_axes`) to generate `wall_axes`.  
3. **Split intersections** (`split_intersections`) to derive `split_axes`.  
4. **Weld endpoints** (`weld_endpoints`) to form `wall_network`.  
5. **Build wall footprints** (`build_wall_footprints`) to obtain `wall_footprints`.  
6. **Trace rooms** (`trace_rooms`) to identify `room_boundaries`.  
7. **Build floor slabs** (`build_floor_slabs`) using `room_boundaries` and `wall_footprints`.  
8. **Publish** (`publish`) the final deliverable.  

**Observations**:  
- The trajectory (R02) confirms this chain is valid, with each step’s output enabling the next (e.g., `assembled_plan` → `wall_axes` → `split_axes` → `wall_network`).  
- The `floor_slabs` output is only available after `trace_rooms` and `build_wall_footprints`, ruling out alternative paths that skip these steps.  

**Unresolved Case**:  
- The order of `build_wall_footprints` (step 5) and `trace_rooms` (step 6) is critical. While the trajectory shows `build_wall_footprints` precedes `trace_rooms`, alternative workflows might prioritize `trace_rooms` first, but this would void the chain (as `trace_rooms` depends on `wall_network` from `weld_endpoints`).  

**Applicability**:  
This chain applies to instances where `floor_slabs` are the target output and the starting stock includes `east_metric`, `source_sheets`, and `west_metric`.  

**Citation**: Trajectory R02 (FP05) demonstrates the chain’s validity, with `floor_slabs` successfully published after all prerequisites.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: **Floor Slabs Construction as a Required Precondition for Publication**

**Supported Rules:**  
1. **Mandatory Step:** `build_floor_slabs` must be executed before `publish` to fulfill the "complete_model" deliverable.  
   - *Applicability:* This rule applies when the target deliverable explicitly requires room floors (as implied by the task description).  
   - *Evidence:* The trajectory failed at `publish` despite completing steps up to `cut_openings`. The missing `floor_slabs` (not produced in the steps) likely invalidated the final output.  

2. **Dependency Order:** `build_floor_slabs` should precede `extrude_walls` and `cut_openings` to ensure structural completeness.  
   - *Applicability:* Relevant when floor slabs are a foundational component of the model.  
   - *Evidence:* The trajectory omitted `build_floor_slabs`, suggesting it is a prerequisite for subsequent wall and opening operations.  

**Unresolved Cases:**  
- **Alternative Explanation:** The rejection of `publish` might stem from missing outputs other than `floor_slabs` (e.g., `room_boundaries` from `trace_rooms`). However, the trajectory does not include `trace_rooms`, leaving this possibility untested.  
- **Untested Possibility:** The `complete_model` deliverable might not strictly require `floor_slabs` in all contexts. This instance’s failure does not definitively prove a universal "always" rule.  

**Citation:**  
- Trajectory `R03` (FP05) shows `floor_slabs` was never produced, correlating with the publication rejection. No prior steps in the trajectory address floor slabs, distinguishing this case from others where `floor_slabs` might be optional.  

**Note:** This skill is provisional, as a single failure does not establish a universal rule. Further validation with trajectories that include or exclude `floor_slabs` is required.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Wall Openings Require Extrusion and Door Positioning

**Supported Rule**:  
To produce `walls_with_openings`, the workflow must first generate `wall_solids` via `extrude_walls` and `door_positions` via `resolve_door_positions`. These are prerequisites for `cut_openings`, which directly creates the required output.  

**Applicability**:  
This rule applies when the target deliverable is `walls_with_openings` and the inventory includes `door_positions` (from `resolve_door_positions`) but lacks `wall_solids`. It is critical in scenarios where `cut_openings` is the final step, as demonstrated in trajectory R04.  

**Unresolved Cases**:  
- **Alternative Path**: Could `cut_openings` be applied to non-extruded walls (e.g., `wall_footprints`)? The evidence rules this out, as `wall_solids` is explicitly required for openings.  
- **Redundant Steps**: Steps like `trace_rooms` or `build_floor_slabs` (performed in R04) do not contribute to the required output and may be distractions. However, their inclusion does not invalidate the core dependency on `extrude_walls` and `resolve_door_positions`.  

**Observations from R04**:  
- The trajectory failed to execute `extrude_walls`, leaving `wall_solids` missing. Without it, `cut_openings` could not proceed, resulting in a rejected publication.  
- `resolve_door_positions` was completed, but its output alone is insufficient.  
- The sequence of steps (e.g., `trace_rooms`, `build_floor_slabs`) does not align with the required dependency chain for `walls_with_openings`.  

**Conclusion**:  
The evidence confirms that `extrude_walls` and `resolve_door_positions` are prerequisites for `cut_openings`. Other steps in the trajectory (e.g., `trace_rooms`, `build_floor_slabs`) are unrelated to the target deliverable and do not mitigate the missing dependency on `wall_solids`. This rule is provisional but strongly supported by the failure in R04.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: **Resolving Door Positions Requires Explicit Calibration and Axis Alignment**

#### **Established Observations**  
In trajectory R05, the task to deliver `door_positions` failed due to the absence of this output in the inventory at publication. The sequence of operations included calibrating fragments (`calibrate_east_sheet`), stitching sheets (`stitch_sheets`), extracting wall axes (`extract_wall_axes`), and splitting intersections (`split_intersections`), but **`resolve_door_positions` was never executed**. This confirms that the required output `door_positions` was not generated, directly leading to the publication rejection.  

#### **Ruled Out Possibility**  
The evidence rules out the possibility that `door_positions` could be derived from earlier outputs like `split_axes`, `wall_axes`, or `assembled_plan` without explicitly invoking `resolve_door_positions`. No tool in the workflow produces `door_positions` as a side effect, and the tool’s description explicitly ties it to locating openings in model coordinates.  

#### **Untested Possibility**  
An untested possibility is whether alternative workflows (e.g., using `trace_rooms` or `extrude_walls` prior to `resolve_door_positions`) could implicitly generate door positions. However, the current evidence does not support this, as the required output was absent even after standard axis and sheet calibration steps.  

#### **Applicability and Limitations**  
This skill applies to tasks requiring `door_positions` as a deliverable. It does **not** establish an absolute rule (e.g., "always use `resolve_door_positions`"), as alternative methods might exist in different contexts. However, in this instance, the absence of the tool’s execution directly caused task failure, emphasizing its necessity for this specific workflow.  

#### **Preserved Alternative Explanations**  
- If `door_positions` were generated via a non-standard tool (e.g., `calibrate_mosaic`), it would require explicit verification.  
- The failure might stem from missing prerequisites (e.g., `wall_solids` or `cut_openings`) that could indirectly affect door-position accuracy.  

This skill highlights the critical dependency on `resolve_door_positions` for door-position deliverables, while acknowledging unresolved edge cases.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill: Sequential Wall Preparation for Openings  
**Supported Rules**:  
1. **Dependent Processing Order**: To produce `walls_with_openings`, the following steps must be executed in sequence:  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
   - Each step relies on the prior output as input (e.g., `split_intersections` requires `wall_axes`, `cut_openings` requires `door_positions` and `wall_solids`).  

2. **Publication Dependency**: `publish` can only succeed if `walls_with_openings` is in the inventory, confirmed by the terminal `process_score` of 1.0 and `task_success`: true.  

**Applicability**:  
- Valid for work orders requiring `walls_with_openings` as the deliverable, provided starting_stock includes `assembled_plan`, `east_metric`, `west_metric`, and `source_sheets`.  

**Unresolved Cases**:  
- **Alternative Paths**: Could `build_wall_footprints` or `extrude_walls` be skipped in other contexts? The evidence here rules this out, as `wall_solids` is a prerequisite for `cut_openings`.  
- **Parallel Processing**: Could steps like `split_intersections` and `weld_endpoints` be reordered? The trajectory’s success depends on their sequential execution, but the rules do not explicitly prohibit parallelism.  

**Cited Evidence**:  
- Trajectory `R06` confirms all steps are required, with `process_score` incrementally increasing (0.125 → 1.0) and `task_success`: true.  
- Missing any step (e.g., omitting `resolve_door_positions`) would void the candidate, as seen in the irreversible failure of repeated actions.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Floor Slab Construction Dependency  
**Supported Rule**: To deliver floor slabs, calibrate both fragments (`calibrate_east_sheet`, `calibrate_west_sheet`), stitch sheets into an assembled plan (`stitch_sheets`), extract wall axes (`extract_wall_axes`), and explicitly build floor slabs (`build_floor_slabs`) before publication.  
**Applicability**: This sequence is required when the starting stock lacks `floor_slabs` and the target deliverable depends on room boundaries or wall networks.  
**Unresolved Case**: The trajectory failed to include `build_floor_slabs`, proving that omitting this step invalidates the deliverable. However, this does not confirm that `build_floor_slabs` is universally mandatory (e.g., if starting stock already contains `floor_slabs`, it might be skipped).  
**Evidence**: Trajectory R07’s publication rejection confirms that `floor_slabs` were absent, even after assembling sheets and extracting axes. This rules out the possibility of bypassing `build_floor_slabs` in this context.  
**Alternative Explanation**: If `room_boundaries` or `wall_network` were present, they might indirectly enable slab construction, but the trajectory did not include such steps.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Wall Extrusion Precedes Door Opening Resolution  
**Applicability**: When assembling a complete floor-plan model requiring wall solids and door openings, extrude_walls must be executed before resolve_door_positions.  

**Observations**:  
- The trajectory failed to include `extrude_walls`, which produces `wall_solids` (a prerequisite for `cut_openings`). The final `publish` step was rejected, implying missing artifacts for the `complete_model`.  
- The available outputs after all steps included `door_positions` but not `wall_solids`, suggesting a dependency gap.  

**Untested Possibility**:  
- The rejection might stem from missing steps beyond `extrude_walls` (e.g., `calibrate_mosaic` or `build_floor_slabs`). However, the trajectory already included `build_floor_slabs`, so `extrude_walls` is the most plausible missing link.  

**Alternative Explanations**:  
- The `complete_model` might require additional artifacts like `metric_mosaic` or `wall_network`, but the trajectory’s steps align with a logical flow up to `build_floor_slabs`.  
- The rejection could reflect a validation rule requiring all walls to be solid before door positions are resolved, making `extrude_walls` critical.  

**Rule**: If `cut_openings` or `resolve_door_positions` is attempted without `wall_solids`, the deliverable will be rejected. This rule is supported by the trajectory’s failure but not definitively proven.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rules:**  
1. **Extrude walls first** to generate `wall_solids` (required for `cut_openings`).  
2. **Resolve door positions** (`resolve_door_positions`) before cutting openings (`cut_openings`) to ensure accurate placement.  
3. **Trace rooms** (`trace_rooms`) before building floor slabs (`build_floor_slabs`) to define room boundaries.  
4. **Publish** only after all components (`walls_with_openings`, `floor_slabs`, `room_boundaries`, etc.) are complete.  

**Applicability:**  
This sequence is valid for workflows where the starting stock includes `assembled_plan`, `wall_network`, and calibration outputs (`east_metric`, `west_metric`). It assumes wall footprints and axes are pre-processed.  

**Unresolved Cases:**  
- **Alternative order:** Could `trace_rooms` be performed after `build_floor_slabs`? The evidence does not rule this out, but the trajectory shows `trace_rooms` precedes `build_floor_slabs`, suggesting room boundaries are prerequisites for floor slabs.  
- **Missing steps:** If `split_intersections` or `weld_endpoints` were required, their absence in the trajectory does not invalidate this skill, as they may have been part of the starting stock.  

**Citations:**  
- Trajectory `R09` demonstrates successful completion via this sequence, with `process_score` reaching 1.0 upon publication.  
- The terminal `task_success: true` confirms the deliverable met requirements.  

**Note:** This skill is context-specific to the provided instance and does not generalize to all floor-plan workflows.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: **Cutting Openings Requires Resolving Door Positions First**

#### **Supported Rules**  
1. **Dependency Chain**: `resolve_door_positions` → `cut_openings`  
   - The `cut_openings` tool requires `door_positions` as an input (implicit from tool descriptions).  
   - Trajectory R10 failed to produce `walls_with_openings`, the required output, because `cut_openings` was never executed.  

2. **Observation-Based Rule**:  
   - The `trace_rooms` step (step 5) failed with a `candidate_void` error, but this does not directly explain the absence of `walls_with_openings`.  
   - The inventory after step 4 (step 5’s pre-condition) lacked `door_positions` or `walls_with_openings`, confirming the missing dependency.  

#### **Unresolved Cases**  
- **Alternative Explanation**: Could `resolve_door_positions` have been completed earlier but omitted from the inventory?  
  - The available_outputs after step 4 do not include `door_positions`, ruling this out.  
- **Tool Order Ambiguity**: Could `cut_openings` have been executed before `resolve_door_positions`?  
  - No, as `cut_openings` depends on `door_positions` (explicit in tool descriptions).  

#### **Applicability**  
This rule applies to instances where the target output is `walls_with_openings` and the inventory lacks `door_positions` or `cut_openings`. It does **not** apply to cases where door positions are already resolved or where openings are cut via alternative methods (e.g., manual adjustments).  

#### **Citation**  
Trajectory ID: `R10` (failed to produce `walls_with_openings` due to missing `cut_openings` and `door_positions`). Observations confirm `door_positions` was never generated.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: **Door Position Resolution Requires Prior Wall Network Preparation**

**Supported Rule**:  
To produce `door_positions`, the steps `extract_wall_axes`, `split_intersections`, and `weld_endpoints` must be completed first. This sequence ensures the wall network is fully resolved before locating openings.

**Applicability**:  
This rule applies to work orders requiring `door_positions` as a deliverable, where the starting inventory includes `assembled_plan`, `east_metric`, and `west_metric` but not `wall_network` or `split_axes`. The trajectory confirms this dependency chain in **R11** (FP05), where each step incrementally builds the wall network infrastructure.

**Unresolved Cases**:  
- **Alternative Path**: Could `resolve_door_positions` be executed without `split_intersections`? The evidence in **R11** rules this out, as `split_intersections` (step 2) is required to generate `split_axes`, a prerequisite for `weld_endpoints` (step 3).  
- **Generalization**: This sequence may not apply to all instances (e.g., if walls are pre-networked), but **R11** demonstrates its necessity under the given starting conditions.  

**Observations**:  
- **R11**'s process_score increments by 0.2 per step, confirming each operation's contribution.  
- The final `publish` action succeeds only after `door_positions` is available, validating the dependency chain.  

**Caveat**:  
A single successful trajectory does not establish an absolute rule. Other instances may vary based on starting stock or deliverable requirements.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Sequential Processing for Floor Slabs  
**Supported Rules**:  
1. **Dependency Chain**: `split_intersections → weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs` is required to generate `floor_slabs` for enclosed rooms.  
2. **Calibration Prerequisite**: `assembled_plan`, `east_metric`, and `west_metric` (from starting_stock) must be available to validate spatial alignment before `trace_rooms` and `build_floor_slabs`.  
3. **Single-Use Constraints**: Tools like `split_intersections` and `weld_endpoints` cannot be reused once completed, as their outputs (`split_axes`, `wall_network`) are consumed in subsequent steps.  

**Observations**:  
- The trajectory successfully achieves `floor_slabs` via the above chain, with each step contributing to the `process_score` (0.166 → 1.0).  
- `trace_rooms` (step 4) depends on `wall_network` (from `weld_endpoints`) and `wall_footprints` (step 3) to define room boundaries.  
- `build_floor_slabs` (step 5) requires `room_boundaries` (from `trace_rooms`) and `wall_footprints` to construct slabs.  

**Untested Possibilities**:  
- Could `split_intersections` or `weld_endpoints` be omitted in alternative workflows?  
- Might `trace_rooms` be replaced by another tool (e.g., `extract_wall_axes`) for room identification?  

**Evidence Rules Out**:  
- The sequence `split_intersections → weld_endpoints → build_wall_footprints` is critical for creating valid `wall_network` and `wall_footprints`, which are prerequisites for `trace_rooms` and `build_floor_slabs`.  
- The starting_stock’s `assembled_plan` and calibration outputs (`east_metric`, `west_metric`) are irreplaceable for aligning spatial data.  

**Reservations**:  
- This skill applies to cases with pre-existing `assembled_plan` and calibration data. Variants without these may require additional steps (e.g., `stitch_sheets`).  
- The success of `build_floor_slabs` assumes `room_boundaries` are correctly derived from `trace_rooms`, which may vary in edge cases (e.g., irregular room shapes).  

**Citation**: Trajectory `R12` (FP05) demonstrates this skill with `task_success`: true.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: Floor Slab Construction Dependency  
**Rule:** To satisfy the target deliverable (`floor_slabs`), the `build_floor_slabs` tool must be executed **after** `stitch_sheets` and `extract_wall_axes` to ensure wall axes and assembled plans are available.  
**Applicability:** This rule applies when the required output `floor_slabs` is missing from the inventory, and the trajectory includes `stitch_sheets` and `extract_wall_axes` but not `build_floor_slabs`.  
**Unresolved Case:** The trajectory in **R13** failed because `build_floor_slabs` was omitted, leading to publication rejection. This does not establish a universal "always" rule but confirms that missing `floor_slabs` invalidates the deliverable.  
**Alternative Explanation:** If `floor_slabs` were already present in `starting_stock`, this rule would not apply. However, the evidence here rules out such a scenario, as `starting_stock` only includes `source_sheets` and `west_metric`.  
**Citation:** Trajectory R13 (step 4) shows publication rejection due to absence of `floor_slabs`, confirming the necessity of `build_floor_slabs` in this context.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Wall Openings Workflow  
**Supported Rules**:  
1. **Sequential Dependency**: To produce `walls_with_openings`, the following steps must be executed in order:  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
   - This sequence ensures wall axes are split, endpoints are welded into a network, footprints are built, walls are extruded into solids, door positions are resolved, and openings are cut.  

2. **Publication Trigger**: Once `walls_with_openings` is generated, `publish` must be called immediately to finalize the deliverable.  

**Applicability**:  
- Valid for work orders requiring walls with openings, provided starting_stock includes `assembled_plan`, `wall_axes`, and calibration metrics (`east_metric`, `west_metric`).  
- Assumes no missing intermediate outputs (e.g., `split_axes`, `wall_network`, `door_positions`).  

**Unresolved Cases**:  
- **Alternative Order**: Could `resolve_door_positions` precede `extrude_walls`? The evidence does not test this, but the observed success rules out failure in this specific context.  
- **Missing Inputs**: If `wall_footprints` or `wall_solids` were absent, `cut_openings` would fail. This case avoids such scenarios.  

**Citation**: Trajectory `R14` (FP05) demonstrates this workflow achieving `task_success` with a process_score of 1.0.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: **Door Position Resolution Dependency**

**Supported Rules:**  
1. **Required Output Generation:** The deliverable "door_positions" must be explicitly generated via the `resolve_door_positions` tool. This step is mandatory for publication and cannot be inferred from prior outputs.  
2. **Order of Operations:** The `resolve_door_positions` tool must be executed **before** the `publish` tool, as the latter depends on the former's output.  

**Applicability:**  
- This rule applies to work orders requiring "door_positions" as the target output.  
- It is valid when the starting_stock includes `assembled_plan`, `wall_axes`, or `wall_network` (inputs for resolving door positions).  

**Unresolved Cases:**  
- **Missing Intermediate Steps:** If `resolve_door_positions` is not executed, publication fails (as seen in trajectory R15). However, this does not rule out the possibility that other tools (e.g., `cut_openings`) might indirectly contribute to door position data in alternate workflows.  
- **Alternative Explanations:** The absence of `door_positions` in trajectory R15 could stem from a missing tool call, but it could also theoretically result from an untested interaction between `wall_network` and `assembled_plan` (e.g., implicit alignment).  

**Citations:**  
- Trajectory R15: The `publish` step failed due to missing `door_positions`, confirming the necessity of `resolve_door_positions`.  
- Observation: No prior steps (e.g., `split_intersections`, `weld_endpoints`) produce "door_positions", ruling out indirect derivation.  

**Limitations:**  
- A single failure (R15) cannot establish an "always" rule; other trajectories might succeed without `resolve_door_positions` if alternative workflows exist.  
- The skill assumes standard tool dependencies; deviations (e.g., custom workflows) may require re-evaluation.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Wall Construction Hierarchy:**  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` is required to generate `wall_solids` with openings.  
   - *Applicability:* Validated by trajectory R16, where `extrude_walls` (step 2) depends on `build_wall_footprints` (step 1), and `cut_openings` (step 4) depends on `resolve_door_positions` (step 3).  
   - *Unresolved:* No evidence rules out alternative orderings (e.g., `resolve_door_positions` before `extrude_walls`), but this sequence succeeded.  

2. **Room and Floor Integration:**  
   - `trace_rooms` → `build_floor_slabs` must occur after wall and door processing to ensure room boundaries align with structural elements.  
   - *Applicability:* Trajectory R16 shows `trace_rooms` (step 5) precedes `build_floor_slabs` (step 6), producing `room_boundaries` and `floor_slabs` in the final inventory.  
   - *Unresolved:* Could `build_floor_slabs` be optional? The success of publication (step 7) depends on its inclusion in `starting_stock` and the target deliverable.  

3. **Publication Dependency:**  
   - `publish` requires all required outputs (`complete_model`) to be in inventory.  
   - *Applicability:* Trajectory R16’s final step (step 7) succeeds only after `floor_slabs`, `walls_with_openings`, and `room_boundaries` are available.  
   - *Untested Possibility:* Could `publish` accept partial outputs? The terminal observation confirms publication was accepted, implying completeness is mandatory.  

**Citations:**  
- Trajectory R16’s steps 1–7 demonstrate the workflow, with `process_score` increasing incrementally.  
- Observations in steps 1–7 confirm irreversible success for each action, validating the sequence.  

**Reservations:**  
- A single instance cannot confirm if alternative sequences (e.g., `stitch_sheets` before `trace_rooms`) would fail or succeed.  
- The role of `calibrate_mosaic` or `calibrate_east_sheet` remains untested in this context.
</trajectory_skill>

<trajectory_skill id="R17">


### Skill: Wall Openings Require Explicit Cutting  
**Applicability**: When the target deliverable is "walls_with_openings," the step `cut_openings` must be executed after wall footprints are built and before publication.  

**Observations**:  
- In trajectory R17, the workflow reached `build_wall_footprints` (step 7) but skipped `cut_openings`, resulting in the absence of `walls_with_openings` in the inventory.  
- The final `publish` action failed because the required output was missing, confirming that `cut_openings` is a prerequisite for the deliverable.  

**Untested Possibility**:  
- Could `walls_with_openings` be derived from earlier outputs like `wall_solids` or `wall_network` without explicitly cutting openings?  
- **Evidence Rules Out**: The trajectory’s failure confirms that `cut_openings` is necessary, as no prior step produces the required output.  

**Alternative Explanations**:  
- If `wall_solids` or `door_positions` were available, could they substitute for `cut_openings`?  
- **Preserved**: The tools’ definitions specify that only `cut_openings` produces `walls_with_openings`, so alternative paths are invalid.  

**Rule**:  
If `build_wall_footprints` is completed but `walls_with_openings` is not in the inventory, the missing step is `cut_openings`. This applies unless the deliverable explicitly permits skipping openings (not the case here).  

**Citation**: Trajectory R17 (FP05) demonstrates the necessity of `cut_openings` for successful publication.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Floor Slab Construction Sequence  
**Supported Rules**:  
1. **Dependency Chain**: To produce `floor_slabs`, the following steps must be executed in sequence:  
   - `weld_endpoints` → `wall_network` (required for wall construction).  
   - `build_wall_footprints` → `wall_footprints` (foundation for walls).  
   - `trace_rooms` → `room_boundaries` (defines room enclosures).  
   - `build_floor_slabs` (final output).  
2. **Publication Requirement**: `floor_slabs` must be present in the inventory to trigger `publish`.  

**Applicability**:  
This sequence is valid for work orders requiring `floor_slabs` as the deliverable, given starting stock including `assembled_plan`, `split_axes`, and calibrated sheets (`east_metric`, `west_metric`).  

**Unresolved Cases**:  
- **Alternative Path**: Could `calibrate_mosaic` (assembled drawing calibration) precede `weld_endpoints`? The trajectory does not test this, but the evidence confirms `assembled_plan` was already available in starting stock.  
- **Skippable Steps**: Is `split_intersections` or `extract_wall_axes` required? The trajectory skips these, but their absence is not ruled out in other contexts.  

**Observations**:  
- Trajectory `R18` confirms success via sequential processing, with each step contributing to the process score (0.2 → 1.0).  
- `publish` was accepted only after `floor_slabs` was generated, validating the final dependency.  

**Caveat**: This skill is provisional and applies to the specific instance. Other work orders may require additional steps or differ in order.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Wall and Floor Completion Dependency  
**Rule:** To achieve a valid `complete_model`, calibrate both fragments (`calibrate_east_sheet`, `calibrate_west_sheet`), stitch sheets (`stitch_sheets`), extract and split wall axes (`extract_wall_axes`, `split_intersections`), weld endpoints (`weld_endpoints`), **then** extrude walls into solids (`extrude_walls`), resolve door positions (`resolve_door_positions`), cut openings (`cut_openings`), and build floor slabs (`build_floor_slabs`).  

**Applicability:** This sequence is required when the starting inventory includes `source_sheets` and one calibrated fragment (`west_metric`). The trajectory **R19** confirms this dependency: steps 1–5 establish the wall network but omit critical operations (`extrude_walls`, `resolve_door_positions`, `cut_openings`, `build_floor_slabs`), leading to a **publication rejection** (step 6).  

**Unresolved Cases:**  
- **Alternative Explanation:** Could `assembled_plan` alone suffice for `complete_model`? The terminal outcome rules this out, as `publish` failed despite `assembled_plan` being available.  
- **Untested Possibility:** If `metric_mosaic` (from `calibrate_mosaic`) were included, would it resolve missing calibration? The trajectory does not test this, so it remains unverified.  

**Caveat:** A single trajectory cannot confirm an "always" rule. This skill applies to cases where `source_sheets` and one metric fragment are present, but missing steps may invalidate the deliverable.
</trajectory_skill>

<trajectory_skill id="R20">


### Skill: Wall Openings Workflow  
**Rule**: To produce `walls_with_openings`, first execute `build_wall_footprints`, then `extrude_walls` to generate `wall_solids`, followed by `cut_openings` using `door_positions` from the starting stock. Finalize with `publish` once all required outputs are confirmed.  

**Applicability**: Valid for trajectories where `starting_stock` includes `door_positions`, `assembled_plan`, and `wall_network` (as seen in trajectory R20). The sequence assumes `door_positions` directly informs opening locations, and `wall_solids` are prerequisite to `cut_openings`.  

**Unresolved Cases**:  
- **Alternative dependency**: Could `split_intersections` or `extract_wall_axes` influence opening placement? The evidence does not rule this out, as `split_axes` was in the starting stock but unused in R20.  
- **Tool redundancy**: `build_wall_footprints` and `weld_endpoints` both create wall-related outputs, but R20’s success does not confirm if `wall_network` could substitute for `wall_footprints` in other contexts.  

**Caveat**: This workflow is provisional and derived from a single successful trajectory. It does not guarantee success in all scenarios, as untested dependencies (e.g., `split_axes` integration) may exist.
</trajectory_skill>