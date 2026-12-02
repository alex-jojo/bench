<trajectory_skill id="R01">


### Skill: Resolving Door Positions Requires Assembled Plan and Wall Network  
**Supported Rule**:  
To generate `door_positions`, the tools `assembled_plan` (from `stitch_sheets`) and `wall_network` (from `weld_endpoints`) must be available. This is confirmed by trajectory **R01**, where `resolve_door_positions` succeeded after `assembled_plan`, `split_axes`, `wall_axes`, and `wall_network` were in the inventory.  

**Observations**:  
- The sequence in **R01** validates that `resolve_door_positions` depends on prior steps extracting axes (`extract_wall_axes`), splitting intersections (`split_intersections`), and welding endpoints (`weld_endpoints`).  
- The final `publish` action accepted `door_positions`, confirming its correctness under these conditions.  

**Untested Possibility**:  
If `assembled_plan` or `wall_network` were missing, `resolve_door_positions` might fail. However, this case does not rule out alternative paths (e.g., using `wall_solids` directly), as the trajectory only demonstrates one valid workflow.  

**Applicability**:  
This rule applies when the target is `door_positions` and the inventory includes `assembled_plan` and `wall_network`. It does not apply to cases requiring different outputs (e.g., `walls_with_openings`).  

**Citation**:  
Trajectory **R01** (steps 1–6) confirms the dependency chain leading to successful `door_positions` generation.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Floor Slab Construction Dependency Chain  
**Supported Rule:**  
To produce `floor_slabs`, the sequence `extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs` must be executed in order. This chain ensures wall networks are resolved, rooms are identified, and floor slabs are generated for enclosed spaces.  

**Applicability:**  
Valid for instances where `assembled_plan`, `metric_mosaic`, and `source_sheets` are in the starting stock. The trajectory confirms this sequence works for `FP06` without conflicts.  

**Unresolved Cases:**  
- **Alternative orderings:** Could `trace_rooms` be performed earlier? The trajectory shows `trace_rooms` (step 5) precedes `build_floor_slabs` (step 6), but the evidence does not rule out parallel paths (e.g., `trace_rooms` after `build_wall_footprints`).  
- **Missing inputs:** If `room_boundaries` were absent, `build_floor_slabs` would fail. However, this trajectory assumes `trace_rooms` is always required.  

**Evidence:**  
Trajectory `R02` (success) confirms the chain produces `floor_slabs` with no irreversible failures. Earlier steps (e.g., `split_intersections`, `weld_endpoints`) are critical for forming `wall_network`, which is a prerequisite for `build_wall_footprints` and subsequent room tracing.  

**Testable Possibility:**  
If `trace_rooms` is skipped, would `build_floor_slabs` still succeed? The evidence does not address this, so it remains untested.
</trajectory_skill>

<trajectory_skill id="R03">


### Skill: Building Floor Slabs is a Required Step for Complete Model Assembly  
**Supported Rules**:  
- **Necessity of Floor Slabs**: The trajectory's failed publication indicates that `floor_slabs` were absent from the inventory when `publish` was called. This establishes that `floor_slabs` are a required artifact for the `complete_model` deliverable.  
- **Sequence Dependency**: The `build_floor_slabs` tool must be executed **before** `publish` to ensure the final model includes both walls with openings and floor slabs.  

**Applicability**:  
- **Valid in This Instance**: The absence of `floor_slabs` in the trajectory's final inventory directly rules out the possibility that walls with openings alone suffice for the deliverable.  
- **Unresolved Cases**: The skill does not confirm whether `floor_slabs` are always required (e.g., in other instances with different deliverables).  

**Observations**:  
- **Trajectory R03** failed due to missing `floor_slabs` (step 8).  
- All wall-related steps (e.g., `extrude_walls`, `cut_openings`) were completed, but `build_floor_slabs` was omitted.  

**Alternative Explanations**:  
- The `complete_model` might require additional artifacts (e.g., `build_floor_slabs` and `metric_mosaic`), but the evidence here confirms `floor_slabs` are critical.  
- The order of operations could vary, but the failure explicitly rules out omitting `floor_slabs`.  

**Citation**:  
- Trajectory `R03` (step 8) shows `publish` was called without `floor_slabs`, leading to rejection.
</trajectory_skill>

<trajectory_skill id="R04">


### Skill: **Cutting Openings Requires Resolving Door Positions and Wall Solids**

**Supported Rules:**  
1. **Dependency Chain:** To produce `walls_with_openings`, the tool `cut_openings` must be executed **after** `resolve_door_positions` (to locate openings) and `extrude_walls` (to generate `wall_solids`).  
   - *Applicability:* This is inferred from the trajectory's failure to include `cut_openings` in steps 1–4, despite `door_positions` and `wall_network` being available. The absence of `wall_solids` (not listed in `available_outputs`) suggests `extrude_walls` was not executed, blocking `cut_openings`.  

2. **Publishing Validation:** The `publish` tool requires **all** outputs in the work order's `required_output` (here, `walls_with_openings`).  
   - *Applicability:* The trajectory's final `publish` step failed because `walls_with_openings` was never generated, confirming the necessity of `cut_openings`.  

**Unresolved Cases:**  
- **Alternative Path:** Could `cut_openings` accept `wall_network` directly without `wall_solids`? The evidence does not confirm or deny this, as the trajectory did not test this possibility.  
- **Tool Order:** The sequence of `resolve_door_positions` → `extrude_walls` → `cut_openings` is implied but not explicitly validated by the trajectory.  

**Citations:**  
- Trajectory `R04` (instance `FP06`) failed to generate `walls_with_openings`, confirming that `cut_openings` was not executed.  
- `available_outputs` in steps 1–3 lacked `walls_with_openings`, and `wall_solids` was not produced, ruling out shortcuts.  

**Conclusion:**  
The trajectory demonstrates that `cut_openings` is essential but was omitted. Future tasks must include this step after resolving door positions and extruding walls.
</trajectory_skill>

<trajectory_skill id="R05">


### Skill: Sequential Dependency of Door Position Resolution and Opening Cuts  
**Supported Rule**: Resolving door positions (`resolve_door_positions`) must precede cutting openings (`cut_openings`) to achieve `walls_with_openings`.  
**Applicability**: Valid in this instance where `door_positions` was generated before `cut_openings`, enabling accurate opening placement.  
**Unresolved Cases**:  
- **Alternative Path**: Could `cut_openings` be performed without `door_positions` in other scenarios? This instance does not rule it out, as the success here depends on prior steps (e.g., `extrude_walls` producing `wall_solids`).  
- **Tool Redundancy**: The presence of `calibrate_east_sheet`/`calibrate_west_sheet` in the toolset suggests calibration might be optional, but this trajectory bypassed them using `assembled_plan`.  

**Observation Basis**:  
- Trajectory `R05` confirms `resolve_door_positions` (step 6) directly precedes `cut_openings` (step 7), producing `walls_with_openings` (step 7 output).  
- No irreversible failures or voided candidates in the sequence, validating the dependency.  

**Excluded Possibility**:  
- The evidence rules out executing `cut_openings` without first resolving door positions in this context, as the trajectory’s success hinges on the ordered use of these tools.  

**Caveat**: This rule is provisional and applies only to the conditions of this instance, where `assembled_plan` and `metric_mosaic` were pre-existing inputs.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill: Resolve Door Positions Requires Wall Solids  
**Supported Rule**: To generate `door_positions`, the tool `resolve_door_positions` must be applied after `extrude_walls` has produced `wall_solids`.  
**Applicability**: This rule applies when the target output is `door_positions` and the inventory includes `wall_solids` but not `door_positions`.  
**Unresolved Case**: If `wall_solids` are missing, `resolve_door_positions` cannot execute, and alternative steps (e.g., reordering operations) may be required.  
**Evidence**: Trajectory R06 failed to call `resolve_door_positions`, leaving `door_positions` absent at publication. The available outputs after step 4 included `wall_solids` but not `door_positions`, confirming the missing tool.  
**Alternative Explanation**: The failure might stem from an untested possibility that `resolve_door_positions` depends on additional preconditions (e.g., calibrated sheets), but the evidence rules out missing tool usage as the primary cause.  

**Citation**: Trajectory R06 (steps 1–5), observation after step 4 shows `wall_solids` exists but `door_positions` is absent.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: **Build Floor Slabs Precedes Publication**  
**Supported Rule**: To satisfy the deliverable "floor_slabs," the `build_floor_slabs` tool must be executed before `publish`.  
**Applicability**: This rule applies when the required output `floor_slabs` is absent from the inventory at the time of publication.  
**Observations**:  
- Trajectory `R07` failed because `floor_slabs` was never produced (steps only used `split_intersections`, `weld_endpoints`, and `build_wall_footprints`).  
- The `build_floor_slabs` tool is explicitly required to generate the deliverable but was omitted.  
**Untested Possibility**: Could `floor_slabs` be derived from other outputs (e.g., `metric_mosaic` or `assembled_plan`)? The evidence rules this out, as no tool in the workflow produces `floor_slabs` except `build_floor_slabs`.  
**Alternative Explanation**: If `floor_slabs` were already in the starting stock, publication might succeed. However, the starting stock explicitly lists `assembled_plan`, `metric_mosaic`, and `source_sheets`—not `floor_slabs`.  
**Caveat**: This rule is conditional on the absence of `floor_slabs` in the inventory. A single instance cannot confirm an "always" requirement, but the evidence here definitively links the missing tool to the failure.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: Wall Openings Workflow  
**Supported Rules**:  
- **Extrude walls before cutting openings**: The trajectory failed to produce `walls_with_openings` because it skipped `extrude_walls` (which generates `wall_solids`) and `cut_openings`. The `trace_rooms` step, which failed, likely depended on incomplete wall structures.  
- **Calibration precedes assembly**: `calibrate_mosaic` (step 2) succeeded, confirming that `assembled_plan` and `metric_mosaic` are valid prerequisites for subsequent steps.  
- **Axis splitting is required for welding**: `split_intersections` (step 4) and `weld_endpoints` (step 5) produced `split_axes` and `wall_network`, indicating that axis processing is necessary but insufficient for final deliverables.  

**Unresolved Cases**:  
- **Dependency on room boundaries**: The failed `trace_rooms` step (step 6) may have required `room_boundaries` (not produced in this trajectory), but this is untested. The evidence does not confirm whether `trace_rooms` is a mandatory step for `walls_with_openings`.  
- **Missing steps for openings**: The absence of `extrude_walls` and `cut_openings` in the trajectory rules out a direct path to `walls_with_openings`, but alternative workflows (e.g., using `resolve_door_positions` directly) remain untested.  

**Observations**:  
- Trajectory R08’s failure validates that `walls_with_openings` requires `cut_openings`, which depends on `wall_solids` (from `extrude_walls`).  
- The sequence `stitch_sheets → calibrate_mosaic → extract_wall_axes → split_intersections → weld_endpoints` is valid but incomplete for the target deliverable.  

**Applicability**: This skill applies to instances requiring `walls_with_openings` where `extrude_walls` and `cut_openings` are missing from the workflow.
</trajectory_skill>

<trajectory_skill id="R09">


### Skill: Wall Extrusion Precedes Opening Cuts  
**Supported Rule**: To produce `walls_with_openings`, the operation `extrude_walls` (generating `wall_solids`) must precede `cut_openings`.  
**Applicability**: This rule applies when the target deliverable requires walls with scheduled openings, and the inventory lacks `walls_with_openings` despite having `door_positions` and `wall_footprints`.  
**Unresolved Case**: If `wall_solids` are already available from an external source, `extrude_walls` may be skipped. However, this trajectory’s failure confirms that `extrude_walls` is necessary in the absence of pre-existing wall solids.  
**Cited Evidence**: Trajectory R09’s publication rejection occurred despite `door_positions` and `floor_slabs` being present, indicating `walls_with_openings` (dependent on `wall_solids` from `extrude_walls`) was missing. The steps omitted `extrude_walls`, confirming its critical role in enabling `cut_openings`.  

**Alternative Explanation**: If `wall_solids` were already in the starting stock, `extrude_walls` might be redundant. However, the starting_stock explicitly lists `wall_axes` and `assembled_plan`, not `wall_solids`, ruling this out in this instance.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Door Position Resolution → Wall Openings**: `resolve_door_positions` must precede `cut_openings` to locate openings in wall solids.  
2. **Wall Openings → Room Boundaries**: `cut_openings` (producing `walls_with_openings`) is a prerequisite for `trace_rooms` to identify rooms.  
3. **Floor Slabs Final Step**: `build_floor_slabs` is executed after room boundaries and wall openings to ensure floors align with structural elements.  
4. **Publication Dependency**: `publish` requires all artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`, etc.) from prior steps.  

**Observations Establish:**  
- In trajectory **R10**, the sequence of operations successfully produced the required `complete_model` by chaining dependent outputs.  
- The inventory after each step confirmed irreversibility (e.g., `walls_with_openings` was not reprocessed).  

**Untested Possibility:**  
- Could `trace_rooms` be performed before `cut_openings` in alternate configurations? The evidence here rules this out, as `walls_with_openings` is explicitly needed for room boundaries.  

**Alternative Explanations:**  
- If starting_stock lacked `door_positions`, `resolve_door_positions` would be mandatory early. However, this instance assumes it is available.  
- The order of `split_intersections` or `extract_wall_axes` is not tested here, as they were not used in the successful trajectory.  

**Applicability:**  
This sequence applies to cases where the target deliverable requires calibrated fragments (`assembled_plan`), resolved door positions, and structural alignment.
</trajectory_skill>

<trajectory_skill id="R11">


### Skill:  
**Resolving Door Positions Precedes Cutting Openings in Wall Solids**  

#### Supported Rules:  
1. **Dependency Chain**: To produce `walls_with_openings`, the tool `cut_openings` requires the intermediate output `door_positions`.  
   - **Applicability**: Confirmed in trajectory R11, where `resolve_door_positions` (step 5) was executed before `cut_openings` (step 6).  
   - **Observation**: The inventory included `wall_solids` (step 4) and `door_positions` (step 5) as prerequisites for `walls_with_openings` (step 6).  

2. **Order of Operations**:  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
   - **Applicability**: This sequence aligns with the trajectory’s success (R11).  
   - **Observation**: The workflow ensures wall solids (`wall_solids`) are available for door position resolution.  

#### Unresolved Cases:  
- **Alternative Path**: Could `door_positions` be derived from `wall_axes` or `assembled_plan` without `wall_solids`?  
  - **Evidence**: The trajectory does not test this. `resolve_door_positions` was applied to `wall_solids`, but other inputs (e.g., `wall_axes`) are not explicitly tested here.  
  - **Rule Status**: Not ruled out, but untested in this instance.  

#### Cautions:  
- **Single-Instance Limitation**: This workflow works for `FP06`, but other cases may require different dependencies (e.g., pre-existing `door_positions` or alternative calibration steps).  
- **Tool Specificity**: `resolve_door_positions` depends on model coordinates, which may vary based on input artifacts.  

#### Citation:  
- **Trajectory**: R11 (steps 5–6).  
- **Key Outputs**: `wall_solids` (step 4) → `door_positions` (step 5) → `walls_with_openings` (step 6).  

This skill is valid for the recorded conditions but does not generalize to all scenarios.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: **Floor Slab Generation via Room Boundaries**

**Supported Rules:**  
1. **Room Boundaries Requirement**: To produce `floor_slabs`, the intermediate output `room_boundaries` must first be generated via `trace_rooms`. This is evidenced by the trajectory where `trace_rooms` (Step 3) precedes `build_floor_slabs` (Step 4) in a successful workflow.  
2. **Sequential Dependency**: The steps `weld_endpoints` (Step 1) and `build_wall_footprints` (Step 2) are prerequisites for `trace_rooms`, but their direct necessity for `floor_slabs` is untested. While they appear in the successful trajectory, the evidence does not rule out alternative paths where these steps might be omitted in other instances.  
3. **Final Output Validation**: `floor_slabs` can be published (`publish`) once `room_boundaries` is available, as demonstrated in the trajectory (Step 5).  

**Applicability**:  
This skill applies when `room_boundaries` is not already present in the inventory. It assumes that `trace_rooms` is the sole method to generate `room_boundaries`, though alternative methods (e.g., manual input) could theoretically exist.  

**Unresolved Cases**:  
- **Alternative Paths**: The trajectory does not test whether `floor_slabs` can be generated without `trace_rooms` (e.g., via direct modeling).  
- **Tool Redundancy**: The role of `weld_endpoints` and `build_wall_footprints` in enabling `trace_rooms` remains untested; their absence might still yield valid results in other contexts.  

**Citation**:  
Trajectory `R12` (FP06) confirms the validity of the `trace_rooms → build_floor_slabs` sequence. Observations from Steps 3–5 establish that `room_boundaries` is a critical prerequisite for `floor_slabs`, while earlier steps are part of a broader workflow.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: **Resolve Door Positions Before Publication**  
**Supported Rules**:  
- **Prerequisite**: `resolve_door_positions` must be executed before `publish` to fulfill the work order's requirement for `door_positions`.  
- **Observation**: The trajectory's publication rejection (step 4) confirms that `door_positions` was absent from the inventory, directly linking the missing output to the failed submission.  

**Applicability**:  
- This rule applies to work orders requiring `door_positions` as a deliverable, provided the starting stock does not already include it.  
- Valid only when `resolve_door_positions` is the sole tool producing `door_positions` (as per the tool list).  

**Unresolved Cases**:  
- **Untested Possibility**: Could alternative workflows (e.g., deriving door positions from `wall_solids` or `split_axes`) bypass `resolve_door_positions`?  
- **Evidence Rules Out**: The tool list explicitly defines `resolve_door_positions` as the sole producer of `door_positions`, eliminating alternative generation paths in this instance.  

**Caveat**:  
- A single trajectory cannot confirm universal rules; other instances may vary based on starting stock or tool availability.  
- The sequence `weld_endpoints → build_wall_footprints → extrude_walls` is valid but insufficient without `resolve_door_positions` for publication.  

**Cited Trajectory**:  
- **ID**: R13 (FP06)  
- **Observation**: Step 4's publication rejection confirms `door_positions` was missing, validating the prerequisite.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rules:**  
1. **Wall Network Foundation:** `weld_endpoints` must precede wall construction to ensure coincident endpoints are joined, creating a valid `wall_network` (observed in step 1).  
2. **Wall Extrusion Dependency:** `extrude_walls` requires `wall_solids` (produced by `build_wall_footprints` in step 2) to generate full-height walls.  
3. **Door Integration:** `cut_openings` depends on both `walls_with_openings` (from `resolve_door_positions` in step 4) and `wall_solids` (step 3).  
4. **Room Boundaries:** `trace_rooms` must occur after `walls_with_openings` (step 6) to define enclosed spaces.  
5. **Final Assembly:** `publish` requires all artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`) to be present (step 8).  

**Applicability:** Valid for instances with starting_stock including `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`.  

**Unresolved Cases:**  
- Alternative orderings (e.g., `trace_rooms` before `cut_openings`) may exist but were not tested in this trajectory.  
- The role of `metric_mosaic` and `calibrate_*` tools remains unexplored in this instance.  

**Cited Evidence:** Trajectory R14 (steps 1–8) demonstrates a successful path to `complete_model` without irreversible failures.
</trajectory_skill>

<trajectory_skill id="R15">


### Skill: Floor Slab Construction Dependency  
**Supported Rule**: The deliverable *floor_slabs* requires the explicit use of the `build_floor_slabs` tool, which is not triggered in the trajectory.  
**Applicability**: This rule applies when the inventory includes wall solids (`wall_solids`) but lacks `floor_slabs`, and the target deliverable explicitly requires floor slabs.  
**Unresolved Case**: The trajectory fails to invoke `build_floor_slabs`, leading to publication rejection (trajectory R15). This rules out the possibility that `floor_slabs` could be derived from other outputs like `wall_solids` or `assembled_plan`.  
**Alternative Explanation**: If `floor_slabs` were implicitly generated from `wall_solids` via an unlisted tool, the trajectory might succeed. However, the tool list explicitly separates floor slab construction as a distinct operation.  
**Citation**: Trajectory R15’s publication rejection confirms the necessity of `build_floor_slabs` for the target deliverable.
</trajectory_skill>

<trajectory_skill id="R16">


### Skill: Floor-Plan Completion Workflow  
**Supported Rules**:  
1. **Extrude Walls First**: `extrude_walls` must precede `cut_openings` and `trace_rooms` to generate `wall_solids`, which are prerequisites for openings and room boundaries.  
2. **Door Position Resolution**: `resolve_door_positions` must occur before `cut_openings` to define openings in model coordinates.  
3. **Room Boundaries Dependency**: `trace_rooms` requires `wall_network` (from `weld_endpoints`) and `wall_solids` to identify enclosed spaces.  
4. **Floor Slabs Final Step**: `build_floor_slabs` depends on `room_boundaries` and must be executed before `publish` to finalize the model.  

**Applicability**:  
- Valid for cases where `starting_stock` includes `assembled_plan`, `metric_mosaic`, `wall_network`, and `wall_footprints`.  
- Requires `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) to proceed.  

**Unresolved Cases**:  
- **Alternative Order**: Could `split_intersections` or `calibrate_east_sheet` interfere with earlier steps? The evidence does not rule this out, as these tools are not used in the trajectory.  
- **Missing Calibration**: The `metric_mosaic` from `calibrate_mosaic` is in `starting_stock`, but its role in the workflow is untested here.  

**Citations**:  
- Trajectory `R16` confirms the sequence `extrude_walls → resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs → publish` produces a valid `complete_model`.  
- No irreversible failures or voided candidates in the steps, supporting the workflow’s viability.  

**Limitation**: This example does not establish a universal rule; other workflows might exist depending on starting inventory or task constraints.
</trajectory_skill>

<trajectory_skill id="R17">


### Skill:  
**Rule:** To successfully publish a complete model, **floor_slabs** must be generated before the final submission. This is inferred from the failure of trajectory R17, where the `publish` step was rejected despite having `walls_with_openings` but lacking `floor_slabs` in the inventory.  

**Applicability:**  
- **Supported by evidence:** The trajectory R17’s rejection occurred after `walls_with_openings` was created but `floor_slabs` was absent from the inventory. Since `build_floor_slabs` is a standalone tool that produces `floor_slabs`, its absence suggests it was not executed, directly correlating to the incomplete model.  
- **Unresolved cases:** This rule applies specifically to instances where `floor_slabs` are required as a mandatory component (e.g., in this task). Other workflows might omit floor slabs if the deliverable excludes them, but this instance explicitly requires them.  

**Alternative explanations:**  
- The rejection could theoretically stem from missing outputs unrelated to `floor_slabs` (e.g., uncalibrated sheets). However, the starting stock included `metric_mosaic` and `assembled_plan`, which are calibration-related, and the trajectory did not attempt further calibration steps. Thus, the most direct cause is the absence of `floor_slabs`.  

**Citation:**  
- Trajectory R17’s `publish` rejection (step 5) confirms the necessity of `floor_slabs` for model completeness. The inventory at step 4 lacked `floor_slabs`, and no subsequent tool was called to generate it.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: Sequential Wall Preparation for Openings  
**Supported Rule**: To produce `walls_with_openings`, the sequence `build_wall_footprints` → `extrude_walls` → `cut_openings` is required. This chain ensures wall solids are generated from footprints and openings are applied using pre-existing `door_positions`.  
**Observations**:  
- The trajectory confirms this sequence works: `build_wall_footprints` (step 1) creates `wall_footprints`, which are extruded into `wall_solids` (step 2). `cut_openings` (step 3) then uses `door_positions` (from starting stock) to produce `walls_with_openings`.  
- The success of this path rules out alternatives that skip `build_wall_footprints` or `extrude_walls`, as those steps are irreversible and their outputs are prerequisites for subsequent operations.  

**Unresolved Case**:  
- The role of `wall_network` or `split_axes` (present in starting stock) in alternative workflows remains untested. While these could theoretically enable different paths, the evidence here validates the explicit sequence above.  

**Citation**: Trajectory `R18` (FP06) demonstrates the rule’s validity, with all steps completing without failure.
</trajectory_skill>

<trajectory_skill id="R19">


### Skill: **Floor Slabs Require Explicit Construction**
**Supported Rule:**  
To produce `floor_slabs`, the `build_floor_slabs` tool must be executed. This step is mandatory and cannot be inferred from prior operations.  

**Applicability:**  
This rule applies when the target deliverable is `floor_slabs` and the starting inventory includes `room_boundaries` (derived from `trace_rooms`) and `wall_solids` (from `extrude_walls`). The tool is required even if other outputs like `wall_network` or `door_positions` are present.  

**Unresolved Cases:**  
- **Alternative Path:** Could `floor_slabs` be generated via an unlisted tool or derived from `metric_mosaic`? The evidence rules this out, as no tool in the provided context produces `floor_slabs` except `build_floor_slabs`.  
- **Missing Dependency:** If `room_boundaries` or `wall_solids` are absent, `build_floor_slabs` might fail, but this is not tested in the trajectory.  

**Observations from Trajectory R19:**  
- The trajectory failed to call `build_floor_slabs`, resulting in its absence from `available_outputs`.  
- `publish` rejected the deliverable due to missing `floor_slabs`, confirming the necessity of the tool.  

**Caveat:**  
This rule is specific to the instance and does not generalize to all scenarios. Other workflows might require different steps for `floor_slabs` if tools or constraints differ.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Sequential Construction of Floor-Plan Elements  
**Supported Rules**:  
1. **Wall Footprints → Wall Solids → Openings → Rooms → Floors**: The trajectory demonstrates that building wall footprints (`build_wall_footprints`) must precede extruding walls (`extrude_walls`), which in turn must precede cutting openings (`cut_openings`). Tracing rooms (`trace_rooms`) and building floor slabs (`build_floor_slabs`) follow as downstream steps. This sequence ensures walls are solidified before openings are cut and rooms are defined.  
2. **Publishing Dependency**: The `publish` tool requires all artifacts (`complete_model`) to be in the inventory, validated by the final step in trajectory R20.  

**Applicability**:  
- Valid for cases where starting_stock includes `assembled_plan`, `door_positions`, `split_axes`, and `wall_axes` (as in R20).  
- Assumes wall solids and openings are critical for defining room boundaries and floor slabs.  

**Unresolved Cases**:  
- **Alternative Sequences**: The evidence does not rule out other valid sequences (e.g., tracing rooms before extruding walls).  
- **Missing Inputs**: If `wall_solids` or `door_positions` are absent, steps like `cut_openings` or `trace_rooms` would fail, but this was not tested in R20.  

**Citations**:  
- Trajectory R20: Steps 1–6 confirm the sequence works under the given starting_stock.  
- Observations: All steps completed without irreversible failures, validating the dependency chain.  

**Preserved Alternatives**:  
- The order of `split_intersections` or `weld_endpoints` (not used in R20) might affect wall network integrity but is not tested here.  
- `calibrate_east_sheet`/`calibrate_west_sheet` (unused in R20) could influence metric alignment but are not required for the observed workflow.
</trajectory_skill>