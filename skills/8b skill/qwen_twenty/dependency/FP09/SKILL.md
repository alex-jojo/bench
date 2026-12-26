<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution via Assembled Plan and Wall Network  
**Supported Rules**:  
1. **Sequence Dependency**: To resolve door positions (`door_positions`), the assembled plan (`assembled_plan`) and wall network (`wall_network`) must first be generated. This is confirmed by the trajectory's steps, where `resolve_door_positions` is executed after `stitch_sheets`, `extract_wall_axes`, `split_intersections`, and `weld_endpoints`.  
2. **Calibration Prerequisite**: Calibrating both fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) is required to produce the assembled plan, as evidenced by the `stitch_sheets` step relying on `east_metric` and `west_metric`.  
3. **Wall Network Necessity**: The wall network (`wall_network`) derived from splitting axes and welding endpoints is critical for accurate door position calculation, as the trajectory explicitly uses `wall_network` as an input to `resolve_door_positions`.  

**Observations**:  
- The trajectory successfully completes all steps in the sequence above, culminating in a publication-accepted deliverable (`door_positions`).  
- The process score increases incrementally with each step, confirming that each operation was valid and contributed to the final outcome.  

**Unresolved Cases**:  
- **Alternative Order**: Could `resolve_door_positions` be executed earlier if wall axes were directly used? The evidence rules this out, as the trajectory explicitly requires the wall network (`wall_network`) as an input, not just `wall_axes`.  
- **Missing Inputs**: If `assembled_plan` or `wall_network` were absent, `resolve_door_positions` would fail. This is validated by the trajectory’s failure to produce `door_positions` without these dependencies.  

**Applicability**: This skill applies to work orders requiring door position tables where the input includes fragmented drawings (e.g., east/west sheets) and wall-based geometry. It does not apply to cases where door positions are derived from non-wall-based data (e.g., direct 3D modeling).  

**Citation**: Trajectory `R01` (FP09 instance) demonstrates this sequence as a valid path to task success.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Room Boundary Tracing as a Prerequisite for Floor Slab Construction  
**Supported Rule**:  
To produce `floor_slabs`, the operation `trace_rooms` (which generates `room_boundaries`) must be completed **before** `build_floor_slabs`. This dependency is inferred from the trajectory where `trace_rooms` (step 6) precedes `build_floor_slabs` (step 7), and the final publication accepts `floor_slabs` as the deliverable.  

**Observations Establishing Conditions**:  
1. **Sequential Execution**: The trajectory shows `trace_rooms` (step 6) is completed before `build_floor_slabs` (step 7), and both are required for the final deliverable.  
2. **Inventory Dependency**: The `floor_slabs` output is only available after `room_boundaries` is generated, confirming `trace_rooms` as a prerequisite.  
3. **Process Score Validation**: Each step contributes to the cumulative `process_score`, with `trace_rooms` and `build_floor_slabs` both earning reward 1, indicating their necessity.  

**Untested Possibility vs. Rules Out**:  
- **Untested Possibility**: Could `floor_slabs` be built without `room_boundaries` in alternate scenarios?  
- **Evidence Rules Out**: The trajectory’s success depends on `trace_rooms` preceding `build_floor_slabs`, and no alternative path exists in this instance. However, this does not establish an absolute rule (e.g., "always" requires `trace_rooms`), as the problem notes single examples cannot define universal constraints.  

**Alternative Explanations**:  
- If `room_boundaries` were derived from another method (e.g., `wall_network`), the dependency might differ. However, the trajectory does not explore such alternatives.  
- The `floor_slabs` production might rely on additional steps (e.g., `extrude_walls`), but the trajectory’s success does not require them, suggesting they are optional or handled implicitly.  

**Applicability**:  
This rule applies to work orders requiring `floor_slabs` as a deliverable, provided the inventory includes `room_boundaries` and the process adheres to the observed sequence.  

**Citation**: Trajectory `R02` (FP09) demonstrates the dependency via steps 6–7 and the accepted publication.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: **Floor Slabs Construction as a Required Step**

#### **Established Observations**  
The trajectory demonstrates that resolving door positions, tracing rooms, building wall footprints, extruding walls, and cutting openings are sufficient to generate intermediate outputs (`door_positions`, `room_boundaries`, `wall_solids`, `walls_with_openings`). However, **publication was rejected**, indicating that the `complete_model` required additional steps not executed in this instance.  

The **starting_stock** included `assembled_plan`, `wall_network`, and calibrated fragments (`east_metric`, `west_metric`), but **`floor_slabs`** were absent. This absence aligns with the rejection, as the target deliverable explicitly requires "room floors and walls with all scheduled door openings."  

#### **Tested Possibility**  
The sequence of steps up to `cut_openings` is valid and contributes to the required deliverable. However, the **missing `floor_slabs`** (produced by `build_floor_slabs`) directly correlates with the publication rejection. This establishes that **floor slabs are a required component** of the final model.  

#### **Unconfirmed Possibility**  
The trajectory did not execute `calibrate_mosaic` or `build_floor_slabs`, leaving uncertainty about whether **calibration of the assembled plan** is mandatory. While `assembled_plan` exists, the absence of `metric_mosaic` (produced by `calibrate_mosaic`) could imply a dependency. However, the rejection in this case **does not definitively rule out** the possibility that calibration is optional, as the error may stem solely from missing floor slabs.  

#### **Alternative Explanations**  
1. **Floor Slabs as Mandatory**: The rejection confirms that `floor_slabs` are required for `complete_model`.  
2. **Calibration as Optional**: The absence of `calibrate_mosaic` does not conclusively invalidate its necessity, as the trajectory did not test this path.  
3. **Interdependency of Steps**: The workflow assumes `floor_slabs` must be built after `walls_with_openings`, but this order is not explicitly validated in the evidence.  

#### **Applicability**  
This skill applies to instances where the target deliverable includes "room floors and walls" and where `floor_slabs` are not already present in the starting stock. It does **not** apply to cases where `floor_slabs` are pre-existing or where calibration is explicitly required by the work order.  

#### **Citation**  
Trajectory `R03` (FP09) confirms that missing `floor_slabs` leads to publication rejection, while the absence of `calibrate_mosaic` remains untested.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Wall Openings Require Extrusion and Cutting  
**Supported Rules**:  
1. **Extrusion Precedes Openings**: To produce `walls_with_openings`, the intermediate output `wall_solids` must first be generated via `extrude_walls`.  
2. **Cutting Depends on Door Positions**: The `cut_openings` tool requires `door_positions` (already in starting_stock) and `wall_solids` to execute.  
3. **Missing Steps Cause Rejection**: The trajectory failed to execute `extrude_walls` or `cut_openings`, leaving `walls_with_openings` unproduced, leading to publication rejection.  

**Observations**:  
- The trajectory included `build_wall_footprints` (producing `wall_footprints`) but skipped `extrude_walls`, which is critical for generating `wall_solids`.  
- `door_positions` was present in starting_stock, but without `wall_solids`, `cut_openings` could not proceed.  
- The final `publish` action failed because `walls_with_openings` was missing from the inventory.  

**Unresolved Cases**:  
- **Alternative Path**: Could `wall_network` or `split_axes` bypass the need for `extrude_walls`? The evidence rules this out, as `wall_solids` is explicitly required for `cut_openings`.  
- **Redundant Steps**: The `trace_rooms` and `build_floor_slabs` steps, while valid, were irrelevant to the required output and did not contribute to the task success.  

**Applicability**: This skill applies to workflows requiring `walls_with_openings` as a deliverable, where `extrude_walls` and `cut_openings` must be executed in sequence after `build_wall_footprints`.  

**Trajectory ID**: R04 (FP09)  
**Outcome**: Task failure due to missing critical steps, not due to invalid actions.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Openings Workflow  
**Rule:** To produce `walls_with_openings`, first execute `build_wall_footprints`, then `extrude_walls`, followed by `resolve_door_positions`, and finally `cut_openings`. This sequence ensures wall solids are generated, door positions are resolved, and openings are cut.  

**Applicability:**  
- **Required Inputs:** `wall_footprints` (from `build_wall_footprints`), `wall_solids` (from `extrude_walls`), and `door_positions` (from `resolve_door_positions`) are prerequisites for `cut_openings`.  
- **Observations:** Trajectory R05 (FP09) validates this sequence, with each step incrementally adding necessary outputs to the inventory. The `cut_openings` step directly produces the target output `walls_with_openings`, confirmed by the publication acceptance.  

**Unresolved Cases:**  
- **Alternative Order:** Could `resolve_door_positions` be executed before `extrude_walls`? The evidence does not test this, so it remains untested.  
- **Dependencies:** The role of `wall_network` (present in starting_stock) in `resolve_door_positions` is implicit but not explicitly validated.  

**Excluded Possibility:**  
- **Missing Precedence:** Attempting `cut_openings` without `wall_solids` or `door_positions` would fail, as shown by the irreversible failure rule in the context.  

**Note:** This skill is provisional and applies to cases with similar starting_stock and target outputs. Single examples cannot establish universal rules.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill:  
**"Calibrating fragments, stitching sheets, and extracting wall axes are prerequisites for publication, but building floor slabs is a missing step required for task success."**  

---

### Observations Established:  
1. **Calibration and Assembly**: The trajectory successfully calibrates the west fragment (`calibrate_west_sheet`), stitches the fragments into an assembled plan (`stitch_sheets`), and extracts wall axes (`extract_wall_axes`). These steps align with the expected workflow for preparing a plan.  
2. **Publication Failure**: The final `publish` action was rejected, indicating the required deliverable (`floor_slabs`) was not generated. This rules out the possibility of completing the task without explicitly building floor slabs.  
3. **Missing Dependency**: The `build_floor_slabs` tool, which produces the required output, was not executed in this trajectory. This establishes that the absence of this step directly caused the task failure.  

---

### Distinguished Possibilities:  
- **Ruled Out**: The trajectory’s failure confirms that **floor slabs cannot be delivered without explicitly building them** (via `build_floor_slabs`).  
- **Untested**: It remains unverified whether alternative workflows (e.g., deriving floor slabs from other outputs like `wall_solids` or `room_boundaries`) could bypass `build_floor_slabs`. However, the tools listed do not include such dependencies, so this remains speculative.  

---

### Caveats:  
- A single trajectory (R06) cannot confirm an "always" rule; other instances may involve different dependencies.  
- Alternative explanations (e.g., missing `room_boundaries` or `wall_solids`) are not ruled out, but the evidence here directly implicates the absence of `build_floor_slabs`.  

**Citation**: Trajectory R06 (FP09) shows publication rejection due to missing `floor_slabs`, confirming the necessity of `build_floor_slabs` in this context.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: Door Position Resolution Dependency  
**Rule**: To achieve the target deliverable (`door_positions`), the `resolve_door_positions` tool must be executed **before** `publish`.  
**Applicability**: This rule applies when the required output `door_positions` is missing from the inventory at submission.  
**Observations**:  
- Trajectory `R07` failed because `door_positions` was absent when `publish` was called (step 5).  
- No step in the trajectory used `resolve_door_positions`, which is the sole tool producing this output.  
- Earlier steps (e.g., `calibrate_east_sheet`, `stitch_sheets`) do not generate `door_positions`.  

**Unresolved Case**:  
- The tool `resolve_door_positions` may depend on unobserved prerequisites (e.g., `wall_solids` or `assembled_plan`). However, the evidence does not confirm or deny this, as the trajectory did not execute this step.  

**Alternative Explanation**:  
- If `door_positions` were generated via an unlisted tool or workflow, the rule would not hold. However, the toolset explicitly defines `resolve_door_positions` as the sole producer of this output.  

**Outcome**:  
- The trajectory’s failure rules out the possibility of deriving `door_positions` without explicitly invoking `resolve_door_positions`.  
- This does not establish an "always" rule, as other workflows (not tested here) might differ.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: Completing a Floor-Plan Model  
**Supported Rules**:  
1. **Stitch Sheets → Extract Wall Axes → Split Intersections → Weld Endpoints**: These steps establish a coherent wall network (`wall_network`) by aligning fragments and resolving axis intersections.  
2. **Resolve Door Positions → Cut Openings**: Door positions (`door_positions`) must be applied to wall solids to generate `walls_with_openings`, a required artifact for the final model.  
3. **Trace Rooms → Build Floor Slabs**: Room boundaries (`room_boundaries`) are prerequisites for constructing floor slabs (`floor_slabs`).  

**Applicability**:  
- The trajectory **R08** demonstrates that stitching sheets and extracting axes are foundational but insufficient.  
- The rejection of publication in **R08** rules out skipping **`cut_openings`** (to create `walls_with_openings`) and **`extrude_walls`** (to generate `wall_solids`). These steps are critical for integrating door openings into walls.  
- **Unresolved Case**: The trajectory omitted `extrude_walls` and `cut_openings`, leaving `wall_network` without solid geometry. This suggests that `wall_solids` must precede `cut_openings` to enable openings.  

**Alternative Explanations**:  
- The rejection might also stem from missing `metric_mosaic` (calibration of the assembled plan), though the trajectory’s starting stock included `east_metric` and `west_metric`.  
- `build_floor_slabs` could depend on `wall_solids` and `room_boundaries`, both of which were incomplete in **R08**.  

**Citation**: Trajectory **R08** (failed publication) confirms that `cut_openings` and `extrude_walls` are required but untested in this instance.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Room Boundaries First**: `trace_rooms` must precede `build_floor_slabs` and `build_wall_footprints` to establish spatial relationships.  
2. **Floor Slabs and Wall Footprints**: These are foundational steps that must occur before extruding walls or cutting openings.  
3. **Extrusion Before Openings**: `extrude_walls` (producing `wall_solids`) must complete before `cut_openings` to ensure walls exist for openings.  
4. **Publish Final State**: `publish` requires all outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, `assembled_plan`, etc.) to be present.  

**Applicability**: Valid for trajectories where starting_stock includes `assembled_plan`, `door_positions`, `split_axes`, `wall_axes`, `wall_network`, `east_metric`, and `west_metric`.  

**Unresolved Cases**:  
- **Alternative Orderings**: Could `build_wall_footprints` precede `trace_rooms`? The evidence does not rule this out, but the observed trajectory prioritizes room boundaries first.  
- **Missing Dependencies**: If `wall_solids` were missing, `cut_openings` would fail, but this case confirms its necessity.  

**Citations**:  
- Trajectory R09 successfully executed the sequence, achieving a `task_success`: `true`.  
- Observations confirm each step’s output was critical for subsequent processing (e.g., `wall_solids` enabled `walls_with_openings`).  

**Note**: This skill is context-specific and does not generalize to all workflows.
</trajectory_skill>

<trajectory_skill id="R10">


### Skill: Wall Footprint Construction Dependency  
**Supported Rule**: Building wall footprints (`build_wall_footprints`) is a required precursor to generating walls_with_openings but depends on unresolved prerequisites.  
**Applicability**: Valid when `assembled_plan`, `wall_axes`, and `split_axes` are present, but `wall_footprints` cannot be produced without additional inputs (e.g., `room_boundaries` or `wall_network` dependencies).  
**Unresolved Case**: The trajectory failed at `build_wall_footprints` due to an irreversible candidate void, suggesting missing inputs or ordering constraints.  
**Observations**:  
- Trajectory R10 achieved `assembled_plan`, `split_axes`, and `wall_network` but failed to produce `wall_footprints`, blocking `walls_with_openings`.  
- The failure rules out `build_wall_footprints` as a standalone step without prior unobserved dependencies.  
**Alternative Explanations**:  
1. `wall_footprints` may require `room_boundaries` (from `trace_rooms`) not processed in this trajectory.  
2. `extrude_walls` (producing `wall_solids`) might be a missing prerequisite for `build_wall_footprints`.  
**Caveat**: A single failure does not confirm or deny dependencies; further testing with `room_boundaries` or `wall_solids` is needed.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Floor Slab Construction Workflow  
**Supported Rules:**  
1. **Dependency Chain for Floor Slabs:**  
   - `floor_slabs` requires `room_boundaries`, which depend on a fully formed `wall_network`.  
   - `wall_network` is achieved by sequentially executing `split_intersections`, `weld_endpoints`, and `trace_rooms` after assembling the plan (`stitch_sheets`).  
   - Calibration of fragments (`east_metric`, `west_metric`) is prerequisite to assembling the plan.  

2. **Publication Trigger:**  
   - `publish` is valid only when `floor_slabs` is in the inventory and all prior steps (stitching, axis extraction, network formation, room tracing) are completed.  

**Applicability:**  
This workflow applies to tasks requiring floor slabs for enclosed rooms, given calibrated drawing fragments and a plan assembled via `stitch_sheets`.  

**Unresolved Cases:**  
- **Alternative Order:** Could `trace_rooms` be executed before `split_intersections`? The evidence here rules out this possibility, as `split_intersections` is explicitly called before `trace_rooms` in the successful trajectory.  
- **Missing Inputs:** If `room_boundaries` were missing, `build_floor_slabs` would fail, but this case confirms the chain is valid for the recorded conditions.  

**Citation:**  
Trajectory `R11` (FP09) demonstrates this workflow’s success with a process score of 1.0, confirming the dependency chain and publication rules. A single example does not establish universal applicability but validates these steps for this instance.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Door Position Resolution via Wall Network Construction  
**Supported Rules**:  
1. **Sequence Dependency**: To produce `door_positions`, the steps `extract_wall_axes`, `split_intersections`, `weld_endpoints`, and `resolve_door_positions` must be executed in order. This sequence constructs a coherent wall network (`wall_network`) required for resolving door positions.  
2. **Intermediate Outputs**: The outputs `wall_axes`, `split_axes`, and `wall_network` are critical intermediates for `resolve_door_positions`. Their absence would prevent the final step.  

**Observations Established**:  
- The trajectory confirms that `resolve_door_positions` (step 4) succeeds only after `weld_endpoints` (step 3) completes, producing `wall_network`.  
- The required output `door_positions` is generated in step 4, validated by the publication acceptance (step 5).  

**Untested Possibilities**:  
- Alternative sequences (e.g., skipping `split_intersections`) might still yield `door_positions`, but this instance does not test such paths.  
- The necessity of `wall_network` for `resolve_door_positions` is inferred here but not universally proven.  

**Ruled Out Cases**:  
- Reusing incomplete intermediates (e.g., `wall_axes` without `split_intersections`) would fail, as evidenced by the trajectory’s success relying on full wall network construction.  

**Alternative Explanations**:  
- The workflow might work with fewer steps in other contexts, but this instance’s success depends on the observed sequence. A single example cannot confirm or deny broader applicability.  

**Applicability**: Valid for this instance’s conditions (assembled_plan, east/west metrics). Not a universal rule.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill:  
**"To deliver floor slabs, the `build_floor_slabs` tool must be executed after wall network creation and door position resolution."**  

### Observations:  
1. **Established Dependencies**:  
   - The trajectory failed to produce `floor_slabs`, the required output, despite completing steps like `split_intersections`, `weld_endpoints`, and `resolve_door_positions`. This indicates that `build_floor_slabs` is a missing prerequisite for publication.  
   - The `wall_network` (from `weld_endpoints`) and `door_positions` (from `resolve_door_positions`) were present but insufficient to fulfill the task, as the final deliverable (`floor_slabs`) was not generated.  

2. **Ruled-Out Possibilities**:  
   - **Alternative Outputs**: The absence of `floor_slabs` in the final inventory confirms that no other tool in the workflow produces this output. The `build_floor_slabs` tool is the sole candidate for this deliverable.  
   - **Redundant Steps**: The `resolve_door_positions` step did not contribute to the required output, suggesting it is not a critical predecessor for `floor_slabs` in this context.  

3. **Unresolved Cases**:  
   - **Order of Operations**: While `build_floor_slabs` is necessary, the trajectory does not confirm whether it must occur before or after `resolve_door_positions` or `weld_endpoints`. This remains untested.  
   - **Edge Cases**: A single instance cannot establish whether `floor_slabs` is always required or if exceptions exist (e.g., cases where door positions or wall networks are already sufficient).  

### Notes:  
- **Applicability**: This skill applies to workflows where `floor_slabs` are the target deliverable and the starting stock includes `wall_network` and `door_positions`.  
- **Preserved Alternatives**: The possibility that `floor_slabs` might be derivable from other tools (e.g., `extrude_walls` or `calibrate_mosaic`) is not ruled out in broader contexts, though the evidence here explicitly excludes such alternatives.  

This skill is provisional and must be validated against additional trajectories to confirm its generality.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Wall Openings Preparation  
**Rule**: To produce `walls_with_openings`, ensure `wall_solids` and `door_positions` are available. Execute `cut_openings` after these dependencies are fulfilled.  
**Applicability**: Valid when `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) exist in the inventory.  
**Observations**:  
- Trajectory R14 shows `cut_openings` (step 7) succeeds only after `wall_solids` (step 6) and `door_positions` (step 3) are confirmed.  
- The process score increments to 1.0 upon publication, confirming `walls_with_openings` meets the required output.  
**Unresolved Cases**:  
- **Untested**: Whether `wall_solids` and `door_positions` alone suffice for `cut_openings` (no prior failures contradict this).  
- **Ruled Out**: Steps like `split_intersections` or `weld_endpoints` are not directly required for `cut_openings`, as their outputs (`split_axes`, `wall_network`) are not dependencies for the final deliverable.  
**Alternative Explanations**:  
- Other steps (e.g., `trace_rooms`, `build_wall_footprints`) may contribute to structural integrity but are not critical for the `walls_with_openings` workflow.  
- The sequence could vary if intermediate outputs are reused, but the evidence supports the dependency chain outlined.  

This skill prioritizes the direct dependencies for `cut_openings`, ensuring minimal steps for the target deliverable.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: **Door Position Resolution as a Required Precondition for Publication**

#### **Supported Rules**  
1. **Necessity of `resolve_door_positions`**:  
   The trajectory demonstrates that the target deliverable (`door_positions`) is not generated by any step except `resolve_door_positions`. Since the final `publish` action failed due to missing required outputs, the evidence rules out the possibility of completing the task without explicitly invoking `resolve_door_positions`.  

2. **Dependency Order**:  
   The sequence of steps in this trajectory (e.g., `split_intersections`, `weld_endpoints`, `trace_rooms`, etc.) does not include `resolve_door_positions`, which is required to produce the deliverable. This establishes that `resolve_door_positions` must precede `publish` in valid workflows.  

#### **Unresolved Cases**  
- **Alternative Paths**: While `resolve_door_positions` is the only tool producing `door_positions`, the evidence does not confirm whether other workflows (e.g., deriving positions from `wall_solids` or `room_boundaries`) could achieve the same result. This remains untested.  
- **Redundancy**: The trajectory includes steps like `build_floor_slabs` and `build_wall_footprints`, which are unrelated to door positions. This suggests the possibility of unnecessary steps, but no evidence confirms or denies their role in other scenarios.  

#### **Observations**  
- **Trajectory R15 (FP09)**: The missing `resolve_door_positions` step directly caused the `publish` rejection, confirming its necessity for the target deliverable.  
- **Process Score**: The cumulative score of 0.5 (out of 6 missing operations) reflects the partial completion of unrelated tasks, further emphasizing the critical gap in achieving the required output.  

#### **Applicability**  
This rule applies to workflows requiring `door_positions` as a deliverable. It does not generalize to cases where door positions might be inferred from other outputs (e.g., `wall_solids`), which remain untested.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
1. **Dependent Ordering:**  
   - `weld_endpoints` must precede `resolve_door_positions` (wall_network is required for door positioning).  
   - `trace_rooms` must occur before `build_floor_slabs` (room_boundaries inform floor slab placement).  
   - `extrude_walls` requires `build_wall_footprints` (wall_solids depend on footprints).  
   - `cut_openings` depends on `resolve_door_positions` (door_positions guide openings).  

2. **Publication Trigger:**  
   - `publish` is valid only when all required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, `room_boundaries`, `assembled_plan`) are present.  

**Observations Establish:**  
- The trajectory confirms that the sequence of operations in R16 successfully produces the `complete_model` by fulfilling all dependencies.  
- The process_score increments linearly with each required step, indicating no missing operations.  

**Untested Possibilities:**  
- Alternative ordering of non-dependent steps (e.g., `split_intersections` vs. `stitch_sheets`) might exist but are not explored here.  
- Other workflows could potentially use `calibrate_mosaic` or `calibrate_east_sheet`/`calibrate_west_sheet` if metric alignment is required.  

**Ruled Out in This Case:**  
- Repeating steps (e.g., re-calibrating sheets) or omitting critical steps (e.g., `extrude_walls`) would void the candidate, as seen in the irreversible failure semantics.  
- Skipping `trace_rooms` would leave `room_boundaries` absent, preventing `build_floor_slabs` from completing.  

**Unresolved Cases:**  
- The role of `split_intersections` or `stitch_sheets` in this trajectory is untested, as they were not used.  
- The necessity of `calibrate_mosaic` for metric alignment is not confirmed here, as the `assembled_plan` was already in starting_stock.  

**Applicability:**  
This skill applies to workflows requiring floor-plan models with doors, rooms, and walls, but assumes the starting_stock includes `assembled_plan`, `split_axes`, and `wall_axes`. Alternative paths may exist if these prerequisites differ.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill:  
**"To produce `walls_with_openings`, first extrude walls into `wall_solids` using `extrude_walls`, then cut openings with `cut_openings`. This sequence is required to satisfy the deliverable's dependency chain."**

---

### Observations & Applicability:  
1. **Established Dependency**:  
   - The trajectory failed to generate `walls_with_openings` (the required output) because the steps `extrude_walls` and `cut_openings` were omitted.  
   - The available outputs after Step 3 included `wall_axes` but not `wall_solids` or `walls_with_openings`, confirming that the critical missing operations were not executed.  

2. **Rule Validity**:  
   - The sequence `extrude_walls → cut_openings` is necessary to produce `walls_with_openings`, as per the tool definitions.  
   - The trajectory’s failure directly supports this rule, as omitting these steps led to publication rejection.  

3. **Unresolved Cases**:  
   - **Alternative Path**: Could `walls_with_openings` be generated without `extrude_walls`? The evidence rules this out, as `cut_openings` explicitly requires `wall_solids` as input (implied by the tool’s description).  
   - **Untested Possibility**: Could `cut_openings` accept pre-existing openings from other steps (e.g., `door_positions`)? The trajectory did not use `resolve_door_positions`, and the tool’s description does not permit such an alternative.  

---

### Skill Constraints:  
- **Applicability**: Valid only when `wall_solids` is a prerequisite for `walls_with_openings`.  
- **Limitation**: Does not address cases where `wall_solids` might be derived from non-standard workflows (e.g., merging pre-existing solids).  
- **Citation**: Trajectory R17 (FP09) demonstrates failure due to missing `extrude_walls` and `cut_openings`.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Sequential Construction of Floor and Wall Elements with Door Openings  

**Supported Rules:**  
1. **Floor and Wall Foundation:**  
   - `build_floor_slabs` must precede `extrude_walls` to establish floor slabs and wall solids.  
   - `build_wall_footprints` and `extrude_walls` are required to generate wall solids (`wall_solids`) before cutting openings.  
   - **Observation (R18):** The trajectory confirms that `build_floor_slabs` (step 1) and `extrude_walls` (step 3) are critical for producing `floor_slabs` and `wall_solids`, which are prerequisites for `cut_openings` (step 5).  

2. **Door Positioning and Openings:**  
   - `resolve_door_positions` must occur before `cut_openings` to locate openings in model coordinates.  
   - **Observation (R18):** The sequence `resolve_door_positions` (step 4) → `cut_openings` (step 5) successfully produces `walls_with_openings`, validating this dependency.  

3. **Publication Dependency:**  
   - `publish` requires all artifacts (`floor_slabs`, `wall_solids`, `walls_with_openings`, etc.) to be present.  
   - **Observation (R18):** The final `publish` (step 6) is accepted only after all required outputs are available, confirming this rule.  

**Untested Possibilities:**  
- Alternative ordering of `build_wall_footprints` and `extrude_walls` (e.g., extruding walls before footprints) might be viable but is not tested here.  
- Using `split_intersections` or `weld_endpoints` could modify wall networks but is not required in this trajectory.  

**Evidence Rules Out:**  
- Skipping `resolve_door_positions` would prevent accurate opening placement (confirmed by the successful `cut_openings` in R18).  
- Reusing uncalibrated sheets (e.g., `source_sheets`) without `stitch_sheets` or `calibrate_*` tools would fail, as the starting stock includes calibrated metrics (`east_metric`, `west_metric`).  

**Applicability:**  
This skill applies to work orders requiring floor slabs, wall solids, and door openings, provided starting stock includes `assembled_plan`, `split_axes`, and calibrated fragments.  

**Unresolved Cases:**  
- Whether `trace_rooms` or `extract_wall_axes` could replace `build_wall_footprints` in certain configurations.  
- The necessity of `weld_endpoints` for wall networks in scenarios with fewer intersections.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Assembling and Axis Processing as Preliminary Steps  
**Supported Rules:**  
1. **Calibrate both fragments** (`calibrate_east_sheet`, `calibrate_west_sheet`) and **stitch sheets** (`stitch_sheets`) to produce an `assembled_plan` before extracting wall axes.  
2. **Extract and split axes** (`extract_wall_axes`, `split_intersections`) is required to generate `split_axes`, a prerequisite for resolving door positions or extruding walls.  
3. **Publication requires completeness**: Missing steps like `extrude_walls`, `cut_openings`, or `build_floor_slabs` prevent successful delivery, as seen in trajectory R19's rejected publish.  

**Applicability:**  
These steps are necessary for workflows involving fragmented drawings and wall networks. They establish the geometric foundation but do not suffice for final delivery.  

**Unresolved Cases:**  
- The trajectory lacks steps to extrude walls or cut openings, which may be critical for the `complete_model` target.  
- The rejection of `publish` in R19 rules out the possibility that axis processing alone satisfies the deliverable, but alternative explanations (e.g., missing calibration steps) remain untested.  

**Cited Evidence:**  
- Trajectory R19’s `publish` failure after assembling sheets and splitting axes confirms that additional processing (e.g., wall extrusion, door positioning) is required.  
- The sequence of calibrating, stitching, and axis processing is consistent across valid operations but incomplete without downstream steps.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill:  
**"To produce `floor_slabs`, first create `wall_network` via `weld_endpoints` and `room_boundaries` via `trace_rooms`, then apply `build_floor_slabs`."**  

### Observations:  
1. **Dependencies Established**:  
   - The trajectory shows `weld_endpoints` (step 1) and `trace_rooms` (step 2) as prerequisites for `build_floor_slabs` (step 3). The `wall_network` (output of `weld_endpoints`) and `room_boundaries` (output of `trace_rooms`) are explicitly required to enable `build_floor_slabs`.  
   - The starting stock included `split_axes` and `wall_axes`, but these were not sufficient alone; `weld_endpoints` was needed to form `wall_network`.  

2. **Untested Possibility vs. Excluded Path**:  
   - **Untested**: Alternative workflows might bypass `weld_endpoints` (e.g., using `wall_solids` directly), but this trajectory rules out such paths.  
   - **Excluded**: The evidence confirms `build_floor_slabs` cannot proceed without `wall_network` and `room_boundaries`, as these outputs are not present in the starting stock and are explicitly generated by the steps taken.  

3. **Limitations**:  
   - This rule applies to the specific context of this instance (e.g., the starting stock and required output). A single example cannot confirm this is a universal rule.  
   - Other workflows might achieve `floor_slabs` via different steps (e.g., using `extrude_walls` or `cut_openings`), but this trajectory does not test those possibilities.  

### Citation:  
Trajectory **R20** (FP09) demonstrates the sequence `weld_endpoints → trace_rooms → build_floor_slabs` as critical for fulfilling the work order. The terminal `publish` step confirms the deliverable was accepted, validating the dependency chain.
</trajectory_skill>