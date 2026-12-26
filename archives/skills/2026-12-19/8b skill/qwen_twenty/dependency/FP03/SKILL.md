<trajectory_skill id="R01">


### Provisional Skill: Floor Slab Construction Workflow  
**Supported Rule**: To deliver floor slabs for all enclosed rooms, the sequence `calibrate_west_sheet → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` is required.  
**Applicability**: Valid when starting stock includes `east_metric` and `source_sheets`, and the target is `floor_slabs`.  
**Observations**:  
- The trajectory (R01) confirms that calibrating both fragments (`east_metric`, `west_metric`) and stitching them into `assembled_plan` is foundational.  
- Wall axis extraction (`wall_axes`) and splitting intersections (`split_axes`) precede welding endpoints (`wall_network`), which is necessary for room boundary tracing (`room_boundaries`).  
- `trace_rooms` directly enables `build_floor_slabs`, as evidenced by the successful output.  
**Unresolved Cases**:  
- Alternative orderings (e.g., `split_intersections` before `extract_wall_axes`) may exist but are untested.  
- The role of `source_sheets` beyond initial calibration is unspecified.  
**Rule Scope**: This sequence works for the recorded conditions but does not establish an absolute rule for all instances.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill:  
**Necessity of `build_floor_slabs` for Completeness**  
The trajectory demonstrates that omitting `build_floor_slabs` results in a failed publication, implying that `floor_slabs` are required for the `complete_model` deliverable. This rules out the possibility that `floor_slabs` are optional in this instance. However, the evidence does not establish whether `floor_slabs` are universally required (e.g., in other instances) or if alternative workflows (e.g., deriving floors from other outputs) could suffice.  

### Observations:  
- **Rule Established**: The absence of `floor_slabs` in the inventory at publication (`step 7`) correlates with the `publication_rejected` outcome (trajectory R02).  
- **Untested Possibility**: The trajectory does not test whether `floor_slabs` could be generated via an unlisted method (e.g., deriving them from `source_sheets` or `assembled_plan`).  
- **Alternative Explanations**: The rejection might also stem from missing outputs like `metric_mosaic` (not in `available_outputs`), but the trajectory’s steps explicitly prioritize wall and door workflows over floor slabs.  

### Caveats:  
A single trajectory cannot confirm that `build_floor_slabs` is always required (e.g., in cases where floors are implicit). The failure here only validates that `floor_slabs` were critical in this instance.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Resolving Door Positions Requires Assembled Plan, Wall Network, and Room Boundaries  

**Supported Rules:**  
1. **Dependency Chain:** To produce `door_positions`, the following outputs must be present in the inventory:  
   - `assembled_plan` (from `stitch_sheets`),  
   - `wall_network` (from `weld_endpoints`),  
   - `room_boundaries` (from `trace_rooms`).  
   This sequence was observed in trajectory R03, where these outputs were available before invoking `resolve_door_positions`.  

2. **Order of Operations:**  
   - Calibration (`calibrate_east_sheet`, `calibrate_west_sheet`) and sheet assembly (`stitch_sheets`) are prerequisites for `assembled_plan`.  
   - Wall axis extraction (`extract_wall_axes`) and intersection splitting (`split_intersections`) are required to form `wall_network`.  
   - Room tracing (`trace_rooms`) is necessary to define boundaries before resolving door positions.  

**Untested Possibilities:**  
- Could `door_positions` be resolved without `room_boundaries`? The evidence from R03 does not rule this out, as the trajectory included `trace_rooms` but alternative workflows might omit it.  
- Could `wall_network` alone suffice for door positioning? The observed trajectory required `room_boundaries`, but this might depend on the specific design constraints of the drawing.  

**Evidence-Ruled Out:**  
- Repeating `resolve_door_positions` after `door_positions` was already generated (e.g., in R03, step 7) would void the candidate, as per the rule that completed processing cannot be repeated.  
- Using `metric_mosaic` or `calibrate_mosaic` was unnecessary in this case, as the trajectory did not invoke these tools.  

**Alternative Explanations:**  
- The presence of `source_sheets` and `west_metric` in the starting stock might imply that calibration steps are optional in some cases, but R03 explicitly used `calibrate_east_sheet` to produce `east_metric` before `stitch_sheets`.  
- The `door_positions` tool might require additional inputs (e.g., `wall_solids` or `cut_openings`) not explicitly tracked in the trajectory, but the observed success suggests these were not needed here.  

**Applicability:**  
This skill applies to work orders requiring `door_positions` as the deliverable, provided the dependencies are met. It does not generalize to all scenarios, as the example is limited to FP03's specific conditions.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill:  
**Rule:** To deliver "walls_with_openings," the sequence **extrude_walls → cut_openings** must precede **publish**, and **resolve_door_positions** must be completed before **cut_openings**.  

**Applicability:**  
- The trajectory **rules out** skipping **extrude_walls** (which generates "wall_solids") and **cut_openings** (which produces "walls_with_openings") as critical steps. The absence of these in the workflow caused the publication rejection.  
- **Resolve_door_positions** (producing "door_positions") is a prerequisite for **cut_openings**, as evidenced by the trajectory’s inclusion of "door_positions" in the final inventory but not "walls_with_openings."  

**Unresolved Cases:**  
- The trajectory does not confirm whether **trace_rooms** or **build_floor_slabs** are required for the final deliverable. These steps may be irrelevant or context-dependent.  
- The failure could stem from missing tools (e.g., **cut_openings**) or incorrect ordering, but the evidence does not distinguish between these possibilities.  

**Citation:**  
- Trajectory **R04** shows "walls_with_openings" is absent from the final inventory, while "door_positions" is present, indicating a gap between resolving door positions and cutting openings.  
- The **publish** step failed due to missing "walls_with_openings," confirming the necessity of **cut_openings** in the workflow.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Sequential Processing for Wall Openings  
**Supported Rule**: To produce `walls_with_openings`, the sequence `extrude_walls → resolve_door_positions → cut_openings` is required.  
- **Applicability**: This order ensures wall solids (`wall_solids`) are generated first, enabling door positions (`door_positions`) to be resolved against them. Subsequently, `cut_openings` uses both `wall_solids` and `door_positions` to create the final output.  
- **Observations**:  
  - Trajectory R05 successfully completes the task by following this sequence, with no irreversible failures.  
  - `walls_with_openings` is only generated after `cut_openings` (Step 4), which depends on prior steps.  
- **Unresolved Cases**:  
  - Alternative paths (e.g., using `trace_rooms` or `split_intersections` earlier) may exist but are not tested here.  
  - The dependency of `resolve_door_positions` on `wall_solids` is implicit but not explicitly ruled out by the evidence.  
- **Excluded Possibility**: Directly using `wall_footprints` or `wall_network` without `wall_solids` would fail, as `cut_openings` requires fully extruded walls.  

**Citation**: Trajectory R05 (Steps 1–4) validates this sequence as functional under the recorded conditions.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill: **Pre-Publish Validation for Door Position Output**

**Supported Rule:**  
Before using the `publish` tool, the inventory must include the required output `door_positions`. This output is generated by the `resolve_door_positions` tool, which depends on prior processing of wall solids or wall axes.  

**Applicability:**  
This rule applies to work orders requiring `door_positions` as the deliverable (e.g., instance `FP03`). The trajectory in **R06** failed because `door_positions` was absent from the inventory at publication.  

**Unresolved Cases:**  
- The exact prerequisites for `resolve_door_positions` (e.g., `wall_solids`, `wall_network`, or `wall_axes`) are not explicitly tested in this instance.  
- The sequence of operations to generate `door_positions` (e.g., whether `extrude_walls` or `weld_endpoints` must precede `resolve_door_positions`) remains unverified.  

**Evidence:**  
- **R06** failed publication because `door_positions` was not in the inventory (`available_outputs` lacked it).  
- The trajectory included `extract_wall_axes` but not `resolve_door_positions`, indicating a missing step.  

**Alternative Explanations:**  
- The `resolve_door_positions` tool might require additional inputs (e.g., `walls_with_openings`) not accounted for in this trajectory.  
- The `assembled_plan` from `stitch_sheets` might be a prerequisite for calibrating door positions, but this is untested.  

**Actionable Guidance:**  
Ensure `resolve_door_positions` is executed before `publish` in workflows requiring `door_positions`. Verify dependencies (e.g., wall solids or axes) are available.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: **Floor Slab Construction Dependency**
**Supported Rule**: To fulfill the target of delivering floor slabs for enclosed rooms, the `build_floor_slabs` tool must be executed **after** wall-related operations (e.g., `extract_wall_axes`, `extrude_walls`, or `trace_rooms`) to ensure room boundaries are defined.  
**Applicability**: This rule applies when the inventory lacks `floor_slabs` and the target requires them, as seen in trajectory `R07` (FP03). The failure in `R07` directly correlates to omitting `build_floor_slabs`, which was not executed in the steps.  
**Unresolved Cases**:  
- **Untested Possibility**: Could `trace_rooms` or `weld_endpoints` precede `build_floor_slabs`? The evidence does not confirm or deny this ordering.  
- **Ruled Out**: The absence of `floor_slabs` in the final inventory (step 4 of `R07`) definitively rules out completing the task without explicitly invoking `build_floor_slabs`.  
**Preserved Alternative**: The workflow might require additional steps (e.g., `resolve_door_positions` or `cut_openings`) before `build_floor_slabs`, but this is not validated by the provided trajectory.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: Wall Solid Extrusion and Opening Cuts for Complete Model  
**Supported Rules**:  
1. **Extrude Walls Before Openings**: To generate `walls_with_openings`, wall solids (`wall_solids`) must first be created via `extrude_walls`. This is required because `cut_openings` depends on solid wall geometry.  
2. **Door Position Resolution**: `resolve_door_positions` produces `door_positions`, but this alone does not suffice for openings; it must be paired with `cut_openings` on `wall_solids`.  

**Applicability**:  
- **Required for**: Achieving the `complete_model` deliverable.  
- **Untested Possibility**: Could `cut_openings` operate on `wall_network` instead of `wall_solids`? The evidence rules this out, as `wall_network` lacks 3D solid geometry needed for cutting.  

**Unresolved Cases**:  
- **Missing Steps**: The trajectory omitted `extrude_walls` and `cut_openings`, leading to the absence of `walls_with_openings` at submission. This highlights a dependency chain not fully addressed.  
- **Alternative Explanation**: Could `assembled_plan` implicitly include openings? No, as `assembled_plan` is a 2D registration of fragments, not a 3D model.  

**Citation**: Trajectory R08’s failed publication confirms `walls_with_openings` is mandatory, while `door_positions` alone is insufficient.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Extrude Walls → Trace Rooms → Build Floor Slabs → Resolve Door Positions → Cut Openings → Publish**  
   - The trajectory demonstrates that these steps are required in this order to produce the final deliverable (`complete_model`).  
   - **Observations**:  
     - `extrude_walls` (step 1) generates `wall_solids`, a prerequisite for `cut_openings` (step 5).  
     - `trace_rooms` (step 2) produces `room_boundaries`, a necessary output for defining enclosed spaces.  
     - `resolve_door_positions` (step 4) and `cut_openings` (step 5) are interdependent: door positions guide openings in wall solids.  
     - `build_floor_slabs` (step 3) is executed after wall and room structures are defined.  
     - `publish` (step 6) is the terminal action, validated by the presence of all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`).  

2. **Avoid Unnecessary Calibration Steps**  
   - **Ruled Out**: The trajectory does not use `calibrate_east_sheet`, `calibrate_west_sheet`, or `calibrate_mosaic`, despite the starting stock including `east_metric`, `west_metric`, and `source_sheets`.  
   - **Untested Possibility**: Calibration might be optional in this instance, but its absence does not invalidate the workflow. Alternative explanations (e.g., pre-calibrated inputs) are preserved.  

**Unresolved Cases**:  
- **Alternative Path**: Could `stitch_sheets` or `split_intersections` be required in other scenarios? The trajectory’s success without these tools does not rule out their necessity in different contexts.  
- **Order Flexibility**: Could `trace_rooms` or `build_floor_slabs` be reordered? The trajectory’s sequence suggests dependencies (e.g., walls must exist before floor slabs), but this requires further validation.  

**Applicability**: This skill applies to instances where the target deliverable includes walls with openings, room boundaries, and floor slabs, and where starting stock includes `assembled_plan`, `wall_network`, and `split_axes`.
</trajectory_skill>

<trajectory_skill id="R10">


### Skill: Floor Slab Construction Dependency  
**Supported Rule:** To generate `floor_slabs`, the workflow requires a valid `wall_network` and must execute `build_floor_slabs` after resolving door positions.  
**Applicability:** This rule applies when `wall_network` is confirmed and `door_positions` are resolved, as these are prerequisites for slab construction.  
**Unresolved Case:** The trajectory failed at `resolve_door_positions`, preventing further steps. This does not definitively rule out the possibility that `build_floor_slabs` could succeed in a scenario where door positions are resolved.  
**Observations:**  
- Trajectory R10’s failure to produce `floor_slabs` aligns with the absence of `build_floor_slabs` in the steps.  
- The `wall_network` was created (step 4), but without resolved door positions, the workflow terminated.  
**Alternative Explanation:** If `door_positions` were not required for slab construction, `build_floor_slabs` might still be applicable. However, the failure here rules out completing the task without resolving door positions.  
**Citation:** Trajectory R10 (step 5 failure), observations from steps 1–4.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Door Position Resolution via Wall Network and Room Boundaries

**Supported Rules:**  
To deliver `door_positions`, the sequence `extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → resolve_door_positions` is required. This chain establishes the wall network (`wall_network`) and room boundaries (`room_boundaries`) as prerequisites for locating openings.  

**Applicability:**  
This sequence is valid for work orders requiring `door_positions` when starting stock includes `assembled_plan`, `east_metric`, and `west_metric`. The trajectory confirms that `resolve_door_positions` produces the required output only after these prior steps.  

**Unresolved Cases:**  
- **Alternative dependency paths:** Could `resolve_door_positions` rely on `wall_solids` or `cut_openings` instead of `wall_network`? The evidence rules this out, as `walls_with_openings` is absent from the inventory.  
- **Reordering flexibility:** Could `trace_rooms` be performed before `split_intersections`? The trajectory’s success implies a specific order, but the rules do not explicitly prohibit alternative sequences.  

**Cited Observations:**  
- Trajectory R11’s step 5 produces `door_positions` only after `wall_network` (step 3) and `room_boundaries` (step 4) are available.  
- No irreparable failures occurred, confirming the sequence’s viability.  

**Note:** This skill does not guarantee success in all scenarios but is supported by the observed trajectory.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Building Floor Slabs Requires Room Boundaries  
**Supported Rule**: To produce `floor_slabs`, the intermediate output `room_boundaries` must first be generated via `trace_rooms`. This requires prior steps:  
1. **Split axes** (`split_intersections`) to prepare wall axes.  
2. **Weld endpoints** (`weld_endpoints`) to form a coherent wall network.  
3. **Trace rooms** (`trace_rooms`) to identify enclosed spaces.  

**Observations**:  
- In trajectory `R12`, `room_boundaries` was generated after `split_intersections`, `weld_endpoints`, and `trace_rooms`, enabling `build_floor_slabs` to complete successfully.  
- The sequence is irreversible: omitting `trace_rooms` (or prior steps) would leave `room_boundaries` missing, blocking `floor_slabs` production.  

**Unresolved Cases**:  
- Alternative workflows might exist if `room_boundaries` is derived differently (e.g., from `wall_solids` or `wall_footprints`), but this trajectory rules out such paths.  
- The necessity of `split_intersections` and `weld_endpoints` depends on the initial `wall_axes` availability, which may vary across instances.  

**Applicability**: Valid only when `assembled_plan`, `wall_axes`, and `source_sheets` are present in starting_stock, as in this case.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: Wall Openings Workflow  
**Supported Rules**:  
- To produce `walls_with_openings`, the sequence **extrude_walls → resolve_door_positions → cut_openings** is required.  
- Calibration (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching (`stitch_sheets`) are insufficient for generating the required output.  
- The `publish` tool cannot succeed unless `walls_with_openings` is in the inventory.  

**Applicability**:  
This workflow applies when the target deliverable is `walls_with_openings`, and the starting inventory includes `source_sheets` (to enable calibration).  

**Unresolved Cases**:  
- If `wall_solids` or `door_positions` are missing, the workflow fails. This instance confirms that `cut_openings` cannot proceed without these prerequisites.  
- Alternative paths (e.g., using `wall_network` or `room_boundaries`) were not tested here.  

**Citations**:  
- **Trajectory R13** (FP03) demonstrates that `publish` failed due to absence of `walls_with_openings`, ruling out reliance on earlier steps like `stitch_sheets`.  
- The missing steps (`extrude_walls`, `resolve_door_positions`, `cut_openings`) are inferred as necessary based on tool dependencies.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rule**:  
To fulfill the target deliverable "complete_model," the following sequence of operations is required:  
1. **Build wall footprints** (`build_wall_footprints`) → produces `wall_footprints`.  
2. **Extrude walls** (`extrude_walls`) → produces `wall_solids`.  
3. **Trace rooms** (`trace_rooms`) → produces `room_boundaries`.  
4. **Build floor slabs** (`build_floor_slabs`) → produces `floor_slabs`.  
5. **Resolve door positions** (`resolve_door_positions`) → produces `door_positions`.  
6. **Cut openings** (`cut_openings`) → produces `walls_with_openings`.  
7. **Publish** (`publish`) → requires all artifacts (`assembled_plan`, `floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.).  

**Observations Establish**:  
- The trajectory (R14) confirms that each step’s output is critical and added to the inventory in order.  
- The final `publish` action succeeds only after all required outputs (e.g., `walls_with_openings`, `floor_slabs`, `room_boundaries`) are present.  
- Skipping steps (e.g., `trace_rooms` before `build_floor_slabs`) would void the candidate, as seen in the irreversible failure rule.  

**Untested Possibility**:  
Alternative sequences might exist if dependencies are relaxed (e.g., `stitch_sheets` or `calibrate_mosaic` could be inserted). However, the evidence rules out such deviations in this instance, as the starting_stock and step order enforce a strict workflow.  

**Unresolved Case**:  
The role of `split_intersections` or `weld_endpoints` is untested here, as they are not used in the successful trajectory. Their inclusion might depend on specific plan complexity not observed in this case.
</trajectory_skill>

<trajectory_skill id="R15">


### Skill: Resolve Door Positions Before Publication  
**Supported Rule**: To fulfill the target of delivering door positions in model coordinates, the `resolve_door_positions` tool must be executed prior to using the `publish` tool. This step generates the required `door_positions` output, which is absent in the trajectory leading to the publication rejection.  

**Applicability**:  
- **Required**: The `resolve_door_positions` tool is necessary when the deliverable depends on locating openings in model coordinates.  
- **Evidence**: In trajectory R15, the absence of `door_positions` in the inventory at the time of `publish` caused the rejection. The `resolve_door_positions` tool is the only listed tool that produces this output.  

**Unresolved Cases**:  
- **Alternative Explanation**: If `door_positions` could be inferred from other outputs (e.g., `walls_with_openings`), this step might be redundant. However, the tools listed do not include such a dependency.  
- **Untested Possibility**: If the `assembled_plan` or `wall_network` implicitly contains door positions, the `resolve_door_positions` step might be unnecessary. This remains unverified in the provided context.  

**Caveat**: This rule is derived from a single instance and does not establish a universal requirement. Other workflows may vary based on available tools or intermediate outputs.
</trajectory_skill>

<trajectory_skill id="R16">


### Skill: **Sequential Processing for Walls with Openings**  
**Supported Rules**:  
1. **Dependency Chain**: To produce `walls_with_openings`, the following steps must occur in order:  
   - **`resolve_door_positions`** (to determine opening locations) must precede **`cut_openings`** (to apply openings to wall solids).  
   - **`extrude_walls`** (to generate `wall_solids`) must occur before **`cut_openings`** (since openings are cut from wall solids).  
   - **`build_wall_footprints`** (to create `wall_footprints`) must precede **`extrude_walls`** (as footprints are prerequisites for extrusion).  

2. **Inventory Utilization**: Starting outputs like `assembled_plan`, `wall_network`, and `split_axes` are prerequisites but do not replace required steps (e.g., `build_wall_footprints` and `extrude_walls`).  

**Applicability**:  
This sequence applies when the target output is `walls_with_openings` and the starting inventory includes `assembled_plan`, `wall_network`, and `split_axes` (as in trajectory R16).  

**Unresolved Cases**:  
- **Alternative Path**: Could `cut_openings` be applied directly to `wall_network` without `wall_solids`? Trajectory R16 rules this out by explicitly using `wall_solids` as input.  
- **Redundancy**: Steps like `trace_rooms` or `stitch_sheets` (present in starting_stock) are not required here, but their absence does not invalidate the skill.  

**Citations**:  
- Trajectory R16 demonstrates success via `resolve_door_positions → cut_openings` and `build_wall_footprints → extrude_walls`.  
- Failure to resolve door positions or extrude walls would void the `walls_with_openings` output (as seen in invalid action formats).  

**Note**: This skill does not generalize to all instances (e.g., if `wall_solids` are preexisting).
</trajectory_skill>

<trajectory_skill id="R17">


### Skill: **Cut Openings Requires Wall Solids and Door Positions**

**Supported Rules:**  
1. **Sequence Dependency:** To produce `walls_with_openings`, the intermediate output `wall_solids` must exist. This is confirmed by the trajectory, which extrudes walls to generate `wall_solids` (Step 7) before attempting publication. However, `walls_with_openings` was never created, indicating the missing step `cut_openings` (which requires `wall_solids` as input).  
2. **Prerequisite for Cutting:** The tool `cut_openings` depends on both `wall_solids` and `door_positions` (from `resolve_door_positions`). The trajectory omitted `resolve_door_positions`, leaving `door_positions` absent. This untested possibility (whether `door_positions` is mandatory) remains unresolved, as the failure could stem from either missing `cut_openings` or unmet prerequisites for it.  

**Observations:**  
- The trajectory successfully generated `wall_solids` (Step 7) but skipped `cut_openings`, leading to the rejection of the final publication.  
- `resolve_door_positions` was not executed, so `door_positions` was absent. This rules out the possibility that `door_positions` were already available in the starting stock or inferred from earlier steps.  

**Unresolved Cases:**  
- The failure could be due to the absence of `cut_openings` (confirmed) or the absence of `door_positions` (untested). The evidence does not distinguish between these two possibilities.  
- A single example (this trajectory) cannot establish an "always" or "never" rule for dependencies between `resolve_door_positions` and `cut_openings`.  

**Applicability:**  
This skill applies when the target output is `walls_with_openings`, requiring `wall_solids` and potentially `door_positions`. It highlights the necessity of `cut_openings` but leaves open whether `resolve_door_positions` is a mandatory prior step.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Sequential Processing for Complete Model Assembly**

**Supported Rules:**  
1. **Floor and Wall Construction Order**:  
   - `build_floor_slabs` must precede `extrude_walls` and `cut_openings` to ensure floor slabs are available for wall integration.  
   - `extrude_walls` (generating `wall_solids`) must occur before `cut_openings` to provide the solid walls needed for door openings.  
   *Observation (R18, Step 3-5):* The trajectory confirms this order, as `wall_solids` is produced before `walls_with_openings`.  

2. **Door Positioning Dependency**:  
   - `resolve_door_positions` (producing `door_positions`) must precede `cut_openings` to define openings in wall solids.  
   *Observation (R18, Step 4-5):* The sequence aligns with this rule, as `door_positions` is present before `walls_with_openings`.  

3. **Publishing Condition**:  
   - `publish` requires all outputs in the `starting_stock` plus `floor_slabs`, `wall_solids`, and `walls_with_openings`.  
   *Observation (R18, Step 6):* The final inventory includes all required artifacts, enabling successful publication.  

**Unresolved Cases:**  
- **Alternative Order for Wall Footprints**: The trajectory includes `build_wall_footprints` (Step 2), but its placement after `build_floor_slabs` (Step 1) is not explicitly justified. While the evidence does not rule out placing it earlier, the observed sequence works.  
- **Redundancy of Wall Axes**: `wall_axes` and `split_intersections` (producing `split_axes`) are in the starting stock, but their use is not directly tied to the final deliverable. The evidence does not confirm or deny their necessity.  

**Testable Hypothesis:**  
If `build_wall_footprints` were executed before `build_floor_slabs`, would the model still complete? The current trajectory does not test this, so the rule remains provisional.  

**Citation:** Trajectory R18 demonstrates a valid path, but alternative sequences may exist. The evidence supports the observed order but does not exclude others.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Completing a Floor-Plan Model  
**Supported Rules:**  
1. **Wall Extrusion and Door Integration**: To achieve a complete model, wall footprints must be extruded into full-height wall solids (`extrude_walls` → `wall_solids`), and door openings must be resolved via `resolve_door_positions` and `cut_openings` to produce `walls_with_openings`.  
2. **Floor Slabs Requirement**: The `build_floor_slabs` tool is mandatory to fulfill the target deliverable of "room floors and walls."  
3. **Sequence Dependency**: The `publish` tool requires all intermediate outputs (`assembled_plan`, `wall_network`, `wall_solids`, `walls_with_openings`, `floor_slabs`) to be present in the inventory.  

**Observations from Trajectory R19:**  
- The trajectory failed at `publish` due to missing outputs: `wall_solids`, `walls_with_openings`, and `floor_slabs`.  
- Steps completed included `stitch_sheets`, `extract_wall_axes`, `split_intersections`, `weld_endpoints`, and `build_wall_footprints`, but critical steps like `extrude_walls`, `resolve_door_positions`, and `build_floor_slabs` were omitted.  

**Untested Possibility vs. Evidence-Ruled Out Cases:**  
- **Untested**: Could `build_wall_footprints` implicitly generate wall solids? The evidence rules this out, as `wall_solids` was not produced.  
- **Ruled Out**: The `publish` tool cannot accept partial outputs. The failure confirms that all required artifacts (e.g., `walls_with_openings`, `floor_slabs`) must be explicitly generated.  

**Alternative Explanations:**  
- The order of operations might allow parallel processing (e.g., calibrating sheets before extruding walls), but the trajectory’s linear approach omitted critical steps.  
- Missing `calibrate_mosaic` could affect alignment, but the `assembled_plan` was already created, suggesting calibration was sufficient.  

**Applicability**: This skill applies to instances where the starting stock includes `source_sheets` and `west_metric`, and the target requires integrated walls, floors, and door openings.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill:  
**Sequence for Generating Floor Slabs**  
To produce `floor_slabs`, the following steps are required in this order:  
1. **`weld_endpoints`** to create `wall_network` (joining wall endpoints into a network).  
2. **`trace_rooms`** to derive `room_boundaries` (identifying enclosed rooms).  
3. **`build_floor_slabs`** using `room_boundaries` to generate the final output.  

**Observations Establish:**  
- The trajectory confirms that this sequence successfully produces `floor_slabs` (step 3) when `room_boundaries` (step 2) and `wall_network` (step 1) are available.  
- The starting_stock included `wall_axes` and `split_axes`, which may inform earlier steps (e.g., `split_intersections` or `extract_wall_axes`), but these were not explicitly used in this instance.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested possibility:** Could `trace_rooms` be performed before `weld_endpoints`? The evidence does not rule this out, as `room_boundaries` might theoretically be derived from `wall_axes` or other inputs.  
- **Ruled out:** Repeating `weld_endpoints` after `floor_slabs` is built would void the candidate (per the "single-use" rule), but this was not attempted in the trajectory.  

**Alternative Explanations Preserved:**  
- The reliance on `room_boundaries` might depend on prior steps like `extract_wall_axes` or `split_intersections`, which were not executed here.  
- The success of this sequence does not preclude other valid workflows (e.g., using `calibrate_mosaic` or `stitch_sheets` if the target required assembled_plan adjustments).  

**Citation:** Trajectory `R20` (FP03) confirms the sequence works under the recorded conditions.
</trajectory_skill>