<trajectory_skill id="R01">


**Provisional Skill:**  
The tool `resolve_door_positions` is valid for generating `door_positions` when the required output is "Deliver the scheduled door positions in model coordinates." This is supported by trajectory `R01`, where the action `resolve_door_positions` was executed successfully (status: `processing_completed`) and resulted in `door_positions` being added to `available_outputs`. The work order was then published without failure, confirming the output met the target.  

**Observations:**  
- The sequence of steps in `R01` relies on prior tools (`calibrate_mosaic`, `extract_wall_axes`, etc.) to prepare the environment for `resolve_door_positions`.  
- The final `publish` action was triggered only after `door_positions` was confirmed in `available_outputs`, aligning with the rule that submission occurs when all artifacts are in the inventory.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `door_positions` be derived from another tool (e.g., `cut_openings` or `extrude_walls`)? The tools list shows no other tool produces `door_positions`, so this remains untested.  
- **Ruled-Out:** Repeating `resolve_door_positions` after `door_positions` is already in `available_outputs` would void the candidate (per rules), but this was not attempted in the trajectory.  

**Alternative Explanations:**  
- The success of `resolve_door_positions` might depend on prior calibration steps (e.g., `calibrate_mosaic`), which are critical for aligning fragments. However, the trajectory confirms these steps were completed before `resolve_door_positions`, so their inclusion is necessary but not explicitly tested in isolation.
</trajectory_skill>

<trajectory_skill id="R02">


**Provisional Skill:**  
The required output `walls_with_openings` was not achieved because the `cut_openings` tool was never invoked in the trajectory. The final `publish` action was rejected, confirming the missing step.  

**Observations:**  
- The trajectory included steps like `split_intersections`, `weld_endpoints`, `extrude_walls`, and `resolve_door_positions`, but none of these produce `walls_with_openings`.  
- The `cut_openings` tool (which produces `walls_with_openings`) was absent from the sequence, despite being necessary for the deliverable.  
- The final `publish` failure explicitly rules out the presence of `walls_with_openings` in the inventory.  

**Un tested possibility vs. ruled-out case:**  
- **Ruled out:** The use of `cut_openings` was not performed, eliminating the possibility of `walls_with_openings` being generated via this method.  
- **Un tested:** Alternative tools (e.g., modifying `wall_solids` directly) could theoretically produce openings, but no such step was taken in the trajectory.  

**Alternative explanations:**  
- The `publish` rejection might also depend on other artifacts (e.g., `door_positions`), but the explicit absence of `walls_with_openings` in the final inventory confirms the critical missing step.  

**Applicability:**  
This skill highlights that `cut_openings` must be explicitly called to generate `walls_with_openings`, as no other tool in the provided list produces this output. The trajectory’s failure to include this step directly caused the deliverable to be rejected.
</trajectory_skill>

<trajectory_skill id="R03">


**Provisional Skill:**  
The trajectory confirms a sequence of operations to generate `floor_slabs` for enclosed rooms:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural boundaries.  
2. **Split intersections** (`split_intersections`) to refine axis connections.  
3. **Weld endpoints** (`weld_endpoints`) to create a coherent wall network.  
4. **Trace rooms** (`trace_rooms`) to identify room boundaries.  
5. **Build floor slabs** (`build_floor_slabs`) using room boundaries.  
6. **Publish** (`publish`) the final output.  

**Observations:**  
- The sequence relies on `wall_axes`, `split_axes`, `wall_network`, and `room_boundaries` as intermediate artifacts.  
- `floor_slabs` is directly produced by `build_floor_slabs` after room tracing.  
- The final `publish` action is triggered only when `floor_slabs` is confirmed in the inventory.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `calibrate_east_sheet` or `calibrate_west_sheet` (producing `east_metric`/`west_metric`) be used to refine floor slab dimensions? The trajectory does not include such steps, so this remains unverified.  
- **Ruled-Out:** `metric_mosaic` (from `calibrate_mosaic`) is unused here, but its absence does not invalidate the floor slab workflow, as the task depends only on `room_boundaries` and `wall_network`.  

**Alternative Explanations:**  
- The success of `build_floor_slabs` depends on `room_boundaries`, which are derived from `trace_rooms`. Other methods (e.g., direct use of `assembled_plan`) are not tested in this instance.  
- The workflow assumes `split_intersections` and `weld_endpoints` are necessary to resolve axis connectivity, but this is not universally mandated by the rules.  

**Applicability:**  
This skill is valid for tasks requiring floor slabs from room boundaries, provided `trace_rooms` and `weld_endpoints` are used to establish structural context.
</trajectory_skill>

<trajectory_skill id="R04">


**Provisional Skill:**  
The trajectory confirms that the required output `complete_model` was not generated, leading to the rejection of the publication. The available outputs after step 5 include `walls_with_openings`, `room_boundaries`, and `door_positions`, but `complete_model` is absent. This establishes that the final artifact was not produced through the executed steps.  

**Rules Established:**  
- **Publication Rejection Rule:** The `publish` tool is only triggered when all required artifacts (including `complete_model`) are confirmed in `available_outputs`. The absence of `complete_model` in the final inventory rules out a successful submission.  
- **Processing Completeness Rule:** The steps taken (extrude_walls, trace_rooms, resolve_door_positions, cut_openings) did not generate `complete_model`, indicating a missing processing step or unmet dependency.  

**Untested Possibility:**  
The `complete_model` might be derived from unexecuted tools like `stitch_sheets` or `calibrate_mosaic`, which were not used in this trajectory. These tools could combine existing outputs (e.g., `assembled_plan`, `metric_mosaic`) into the final deliverable.  

**Evidence-Ruled-Out Case:**  
The rejection of `publish` definitively rules out the possibility that `complete_model` was already in the inventory, as it was not listed in the final `available_outputs`.  

**Alternative Explanations:**  
- `complete_model` might require additional processing (e.g., `weld_endpoints` or `split_intersections`) not yet applied.  
- The `complete_model` could depend on `source_sheets` or `east_metric/west_metric`, which were not used in the steps.  

**Trajectory ID:** R04  
**Observation:** Publication rejected due to missing `complete_model` in final inventory.
</trajectory_skill>

<trajectory_skill id="R05">


**Provisional Skill:**  
The trajectory establishes that resolving door positions (via `resolve_door_positions`) and cutting openings (via `cut_openings`) is the necessary sequence to produce `walls_with_openings` when `wall_solids` and `door_positions` are available.  

**Observations:**  
- `trace_rooms` (step 1) generates `room_boundaries`, which is used implicitly in `resolve_door_positions` (step 2) to locate openings.  
- `resolve_door_positions` (step 2) produces `door_positions`, which is then input to `cut_openings` (step 3) to generate `walls_with_openings`.  
- The final `publish` (step 4) confirms `walls_with_openings` is in the inventory, satisfying the work order’s target.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** Could `walls_with_openings` be generated without `resolve_door_positions` (e.g., via direct manipulation of `wall_solids`)? The evidence does not address this, as the trajectory only includes the documented steps.  
- **Ruled-Out:** `cut_openings` cannot produce `walls_with_openings` without prior `door_positions`, as the tool’s description explicitly requires scheduled openings (implied by `resolve_door_positions`).  

**Alternative Explanations:**  
- `split_axes` or `stitch_sheets` are unused but could theoretically contribute to wall definitions, though they are not part of the successful path.  
- `weld_endpoints` is in the starting stock but not applied, leaving open the possibility of alternative wall-network configurations.  

**Applicability:**  
This skill applies to work orders requiring cutting scheduled openings in walls, given `wall_solids` and `door_positions` as inputs.
</trajectory_skill>

<trajectory_skill id="R06">


**Provisional Skill:**  
The trajectory confirms that `resolve_door_positions` must be applied to generate the required `door_positions` output for submission. The observed inventory after step 3 lacks `door_positions`, while `split_axes`, `wall_network`, and `wall_footprints` are present. The failed publication (status: `publication_rejected`) directly rules out the absence of `door_positions` as the critical missing artifact.  

**Supported Rules:**  
- **Required Output Rule:** The `door_positions` output is mandatory for successful submission (target: "Deliver the scheduled door positions in model coordinates").  
- **Processing Order Rule:** `split_intersections` and `weld_endpoints` are prerequisites for wall-related operations but do not directly generate door positions.  
- **Single-Use Processing Rule:** Repeating completed operations (e.g., `split_intersections`) is invalid, but `resolve_door_positions` was not executed.  

**Unresolved Cases:**  
- The trajectory does not include `resolve_door_positions` in its steps, leaving the necessity of this tool untested.  
- Alternative explanations for missing `door_positions` (e.g., incomplete `wall_solids` or `wall_axes`) are invalid, as `split_axes` and `wall_axes` are present.  

**Citations:**  
- Trajectory ID: `R06` (instance `FP04`).  
- Observation: `publication_rejected` after step 4, with `door_positions` absent from `available_outputs`.
</trajectory_skill>

<trajectory_skill id="R07">


**Provisional Skill:**  
The required output `floor_slabs` was not generated in the trajectory, indicating that the `build_floor_slabs` tool was not executed. The available outputs after steps include `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, `wall_axes`, `wall_footprints`, `wall_network`, and `wall_solids`, but `floor_slabs` is absent.  

**Established Conditions:**  
- The `build_floor_slabs` tool (which produces `floor_slabs`) was not used in the steps, as its output is missing from the final inventory.  
- The `publish` action was rejected because the required output `floor_slabs` was not present in the confirmed inventory.  

**Tested vs. Untested Possibilities:**  
- **Rules out:** The `floor_slabs` output cannot be derived from other tools (e.g., `stitch_sheets`, `calibrate_mosaic`, etc.), as no tool in the provided list produces `floor_slabs` except `build_floor_slabs`.  
- **Untested:** The possibility that `floor_slabs` could be generated through an unlisted or non-standard process remains unverified.  

**Alternative Explanations:**  
- The `build_floor_slabs` tool may have been skipped due to resource constraints (e.g., insufficient work units) or a logical dependency not being met.  
- The `publish` rejection could also result from missing intermediate artifacts (e.g., `room_boundaries` or `door_positions`) required for validation, though these are not explicitly cited in the trajectory.  

**Applicability:**  
This skill applies to work orders where `floor_slabs` is the target output and the `build_floor_slabs` tool is the only valid method to generate it. Future instances must ensure this tool is executed if `floor_slabs` is required.
</trajectory_skill>

<trajectory_skill id="R08">


**Provisional Skill:**  
The trajectory establishes that resolving door positions (`resolve_door_positions`) is a critical prerequisite for cutting scheduled openings (`cut_openings`), as the failure of this step directly voids the candidate and ends the work order. The required output `walls_with_openings` is not achieved because `resolve_door_positions` failed, ruling out the possibility of bypassing this step to generate the output.  

**Observations:**  
- **Confirmed Outputs:** `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, `wall_network` (from steps 1–5).  
- **Failed Step:** `resolve_door_positions` (step 6) resulted in an irreversible failure (`candidate_void`), terminating the work order.  
- **Missing Output:** `walls_with_openings` (required deliverable) was never produced, as `cut_openings` was not executed.  

**Tested vs. Untested Possibilities:**  
- **Ruled Out:** The possibility of generating `walls_with_openings` without resolving door positions is invalid, as the required output depends on locating openings via `resolve_door_positions`.  
- **Untested:** Whether alternative tools (e.g., `cut_openings` with direct input) could bypass `resolve_door_positions` remains unexplored. The trajectory does not test this path, leaving it as an unresolved case.  

**Alternative Explanations:**  
- The failure of `resolve_door_positions` may stem from incorrect inputs (e.g., missing model coordinates) rather than a tool failure.  
- The required output `walls_with_openings` could theoretically be generated via a different sequence of tools not included in this trajectory.  

**Applicability:**  
This skill applies to work orders requiring precise opening placement, where `resolve_door_positions` is a mandatory step before `cut_openings`. Future instances must ensure this step succeeds to achieve the deliverable.
</trajectory_skill>

<trajectory_skill id="R09">


**Provisional Skill:**  
The complete model requires both **wall_solids** (generated via `extrude_walls`) and **walls_with_openings** (generated via `cut_openings`). The trajectory omitted `extrude_walls`, leaving wall_solids missing, which is necessary for `cut_openings` to produce walls_with_openings. This omission caused the final `publish` to fail, as the required artifact `walls_with_openings` was not present in the inventory.

**Established Conditions:**  
- **`extrude_walls`** must be performed before `cut_openings` to generate wall_solids.  
- **`walls_with_openings`** is a prerequisite for the complete_model deliverable.  
- The trajectory included `resolve_door_positions` but not `cut_openings`, leaving door openings unlinked to walls.  

**Un tested Possibility:**  
Could `walls_with_openings` be generated without `extrude_walls` (e.g., via alternative tooling)? The evidence rules this out, as `extrude_walls` is the only tool producing `wall_solids`, and `cut_openings` depends on wall_solids.  

**Alternative Explanation:**  
The failure might also stem from incomplete tracing of rooms (`trace_rooms`) or misalignment of axes, but the trajectory’s `split_intersections` and `weld_endpoints` suggest axes were properly processed. The critical gap remains the absence of `extrude_walls`.
</trajectory_skill>

<trajectory_skill id="R10">


**Provisional Skill:**  
The trajectory confirms that the deliverable "complete_model" is achieved by sequentially applying tools to generate all required outputs (e.g., `wall_network`, `wall_solids`, `door_positions`, `walls_with_openings`) and finalizing with `publish`. The observations establish that:  
- **Confirmed Conditions:** All required artifacts (`floor_slabs`, `wall_solids`, `door_positions`, `walls_with_openings`, `room_boundaries`) are present in the inventory, enabling the final publication.  
- **Tested Possibility:** The workflow adheres to the rule that **processing steps must be ordered to avoid missing inputs** (e.g., `weld_endpoints` precedes `extrude_walls` to ensure wall connectivity).  
- **Untested Possibility:** An alternative sequence (e.g., `trace_rooms` before `extrude_walls`) could theoretically work, but the evidence only rules out **repeating completed processing** or using missing inputs.  

**Unresolved Case:**  
The trajectory does not explicitly confirm whether `split_axes` or `wall_axes` are critical for door positioning, leaving room for alternative interpretations of their role in the model.
</trajectory_skill>

<trajectory_skill id="R11">


**Skill:**  
The sequence of `weld_endpoints`, `trace_rooms`, and `build_floor_slabs` reliably produces `floor_slabs` when the wall network (`wall_network`) and room boundaries (`room_boundaries`) are already in the inventory.  

**Supported Rules:**  
- **Prerequisite Chain:** `weld_endpoints` (produces `wall_network`) and `trace_rooms` (produces `room_boundaries`) must precede `build_floor_slabs` to ensure the required inputs are available.  
- **Success Condition:** `build_floor_slabs` succeeds if `wall_network` and `room_boundaries` are present, as confirmed by the trajectory’s successful publication.  

**Untested Possibility:**  
Could `build_floor_slabs` fail if `wall_network` or `room_boundaries` are incomplete? The trajectory’s success does not rule this out, as the evidence only confirms a single case where the inputs were available.  

**Alternative Explanations:**  
- The `assemble_plan` or `metric_mosaic` might have indirectly enabled `build_floor_slabs`, but this is not explicitly validated in the trajectory.  
- The `split_axes` or `wall_axes` could have been used as alternatives to `wall_network` or `room_boundaries`, though they were not invoked in this case.  

**Citations:**  
- Trajectory `R11` (instance `FP04`) confirms `floor_slabs` is produced after `weld_endpoints`, `trace_rooms`, and `build_floor_slabs` are executed.  
- The `publish` tool was used only after `floor_slabs` was confirmed in the inventory, aligning with the task’s requirement.
</trajectory_skill>

<trajectory_skill id="R12">


**Provisional Skill:**  
**Systematic Construction of a Floor-Plan Model**  
The trajectory establishes that the work order requires sequential processing of architectural components (walls, floors, doors) using available outputs to build a complete model. The observed steps confirm that:  
- **Wall footprints** and **wall solids** are generated before resolving door positions.  
- **Floor slabs** are built after tracing room boundaries.  
- **Openings** are cut into walls after door positions are resolved.  
- **Final publication** occurs only when all required artifacts (e.g., `floor_slabs`, `walls_with_openings`, `door_positions`) are in the inventory.  

**Rules Supported:**  
1. **Order-Dependent Processing:** Tools like `extrude_walls` and `build_floor_slabs` must precede door-related steps (`resolve_door_positions`, `cut_openings`).  
2. **Reuse of Intermediate Outputs:** Outputs like `wall_network` and `split_axes` are reused across steps.  
3. **Publication Threshold:** `publish` is triggered only when all deliverable components are confirmed in `available_outputs`.  

**Untested Possibility:**  
Could `stitch_sheets` or `calibrate_mosaic` be omitted if `assembled_plan` is already present? The evidence rules out this possibility because `assembled_plan` is in `starting_stock`, but the trajectory explicitly includes `stitch_sheets` (produces `assembled_plan`) as a step, suggesting it is required for the deliverable.  

**Alternative Explanation:**  
The success of the trajectory may depend on the specific order of steps, but no rule prohibits alternative sequences—only the observed steps are confirmed as valid.
</trajectory_skill>

<trajectory_skill id="R13">


**Skill:**  
The trajectory for work order `floor-plan-FP04-training-R13` failed to produce `door_positions`, the required output for submission. The steps included `weld_endpoints`, `build_wall_footprints`, `extrude_walls`, and `trace_rooms`, but **`resolve_door_positions`** was omitted. This step is necessary to locate scheduled openings in model coordinates, as no other tool produces `door_positions`.  

**Supported Rules:**  
- **Missing Step Rule:** The required output `door_positions` must be generated via `resolve_door_positions`, as no other tool in the provided list produces it.  
- **Publication Dependency:** Submission (via `publish`) is only allowed when all required artifacts (including `door_positions`) are in the confirmed inventory.  

**Unresolved Cases:**  
- **Alternative Explanation:** Could `door_positions` be derived from existing outputs like `wall_solids` or `room_boundaries` without explicit `resolve_door_positions`? The evidence does not confirm this, as the trajectory’s failure hinges on the absence of `door_positions`, which is explicitly required.  
- **Tool Reuse:** The tools `weld_endpoints` and `trace_rooms` may have preparatory roles, but they do not directly address door positioning.  

**Citations:**  
- Trajectory `R13` ended with `publication_rejected` due to missing `door_positions`.  
- `resolve_door_positions` is the sole tool producing `door_positions` (per the provided tools).  

**Next Action:**  
Include `resolve_door_positions` after wall and room preparation to ensure `door_positions` is generated before submission.
</trajectory_skill>

<trajectory_skill id="R14">


**Skill Extracted:**  
The trajectory confirms that the sequence of operations `extrude_walls → trace_rooms → resolve_door_positions → cut_openings` reliably produces `walls_with_openings` as the required deliverable. This sequence is validated by the successful completion of the work order (task_success: true) and the inclusion of `walls_with_openings` in the final available_outputs.  

**Observed Rules:**  
1. **Dependency Chain:** `cut_openings` requires `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`). The trajectory explicitly uses these inputs, ensuring the tool’s validity.  
2. **Order of Operations:** `trace_rooms` (to identify room boundaries) and `resolve_door_positions` (to locate openings) must precede `cut_openings` to ensure spatial context for cutting.  

**Untested Possibility:**  
Could `resolve_door_positions` be replaced by an alternative method (e.g., direct measurement from `wall_axes`)? The trajectory does not test this, as `resolve_door_positions` was used, but the evidence does not rule out alternative approaches.  

**Evidence-Ruled-Out Possibility:**  
Reusing `wall_solids` without `door_positions` would fail, as `cut_openings` requires both wall solids and opening locations. The trajectory’s success confirms this dependency.  

**Alternative Explanations:**  
- `split_axes` or `weld_endpoints` might have been used to refine wall geometry, but their absence does not invalidate the outcome.  
- `stitch_sheets` or `calibrate_mosaic` were not needed here, as the assembled plan (`assembled_plan`) was already available in the starting stock.  

**Provisional Skill:**  
The skill to cut scheduled openings in walls requires first generating full-height walls (`extrude_walls`), identifying room boundaries (`trace_rooms`), locating door positions (`resolve_door_positions`), and then applying `cut_openings` to produce `walls_with_openings`. This sequence is validated by the trajectory’s successful completion.
</trajectory_skill>

<trajectory_skill id="R15">


**Provisional Skill:**  
The trajectory confirms that the required output `floor_slabs` was not produced, as the `build_floor_slabs` tool was never invoked. The final publication was rejected, indicating the missing artifact.  

**Established Conditions:**  
- The `build_floor_slabs` tool (required to generate `floor_slabs`) was not used in the steps, despite being in the starting stock.  
- The final inventory lacked `floor_slabs`, ruling out its production via the specified tool.  
- The `publish` action failed due to incomplete deliverables, aligning with the work order’s requirement for `floor_slabs`.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `floor_slabs` be derived indirectly (e.g., via `room_boundaries` or `wall_solids`)? The tools do not support this, but the trajectory does not explicitly test this path.  
- **Ruled Out:** The `build_floor_slabs` tool was not used, and no alternative tool in the inventory produces `floor_slabs`. The rejection of `publish` confirms `floor_slabs` remains unfulfilled.  

**Alternative Explanations:**  
- The process may have been incomplete, requiring additional steps (e.g., `build_floor_slabs`) to meet the deliverable.  
- The rejection could stem from a misalignment between the work order’s target and the inventory, not necessarily a tool failure.  

**Applicability:**  
This skill applies to instances where a required output is missing from the inventory, and the only tool to produce it was not executed. Future tasks must ensure all required tools are applied to avoid publication failures.
</trajectory_skill>

<trajectory_skill id="R16">


**Provisional Skill:**  
The sequence of building floor slabs, extruding walls, resolving door positions, and cutting openings, followed by publication, successfully completes the floor-plan model when starting stock includes `assembled_plan`, `metric_mosaic`, `room_boundaries`, `split_axes`, `wall_axes`, and `wall_network`.  

**Supported Rules:**  
1. **Order of Operations:**  
   - `build_floor_slabs` and `extrude_walls` must precede `resolve_door_positions` and `cut_openings` to ensure wall and floor structures are fully defined before openings are processed.  
   - `stitch_sheets` (implicit in `assembled_plan`) and `calibrate_mosaic` (implicit in `metric_mosaic`) are assumed to have already aligned fragments, enabling subsequent steps.  

2. **Final Publication:**  
   - `publish` is valid only when all required outputs (`floor_slabs`, `wall_solids`, `doors_with_openings`, `assembled_plan`) are confirmed in `available_outputs`.  

**Untested Possibility:**  
Could `split_intersections` (producing `split_axes`) be required before `extrude_walls` to ensure accurate wall alignment? The trajectory skips `split_intersections`, but this is not ruled out.  

**Evidence-Ruled-Out Cases:**  
- Missing inputs: All required tools (`build_floor_slabs`, `extrude_walls`, etc.) were applied in order, and starting stock included necessary preconditions.  
- Irreversible failures: No step had `irreversible_failure` in observations, confirming all actions were valid.  

**Alternative Explanations:**  
- `resolve_door_positions` could theoretically fail if `wall_solids` were incomplete, but the trajectory shows `walls_with_openings` was successfully generated.  
- `publish` could fail if `assembled_plan` was missing, but it was confirmed in `available_outputs`.  

**Trajectory ID:** R16 | **Observation:** All steps completed without failure, leading to `publication_accepted`.
</trajectory_skill>

<trajectory_skill id="R17">


**Provisional Skill:**  
The required output `walls_with_openings` was not generated because the `cut_openings` tool was never applied. The trajectory omitted this critical step, despite the required output being explicitly stated.  

**Observations:**  
- The final inventory (after step 7) included `wall_solids` but **not** `walls_with_openings`.  
- The `publish` action was rejected because `walls_with_openings` was missing from the confirmed inventory.  
- The steps taken (e.g., `extract_wall_axes`, `split_intersections`, `weld_endpoints`, etc.) did not include `cut_openings`, which is the only tool that produces `walls_with_openings`.  

**Untested Possibility vs. Evidence:**  
- **Untested possibility:** Could `walls_with_openings` be derived indirectly (e.g., via `wall_solids` and `split_axes`)?  
  - **Evidence rules this out:** `walls_with_openings` is explicitly produced only by `cut_openings`, and no other tool in the trajectory generates it.  
- **Confirmed exclusion:** The missing `cut_openings` step directly invalidates the required output, as no alternative pathway exists in the recorded tools.  

**Alternative Explanations:**  
- The `publish` rejection might have been due to other missing outputs (e.g., `door_positions`), but the trajectory’s final inventory did not include `walls_with_openings`, which is the **primary** required output.  
- The order’s rules mandate that `publish` occurs only when **all** required artifacts are confirmed, reinforcing the necessity of `cut_openings`.  

**Applicability:**  
This skill applies to work orders where `walls_with_openings` is required, and the trajectory omits the `cut_openings` tool. Future steps must include `cut_openings` to generate the required output.
</trajectory_skill>

<trajectory_skill id="R18">


**Provisional Skill:**  
The trajectory establishes a sequence of processing steps to construct a floor-plan model, including splitting axes, welding endpoints, building wall footprints, extruding walls, and tracing rooms. These steps are valid under the rules, as they reuse available outputs (e.g., `assembled_plan`, `wall_axes`) and follow the single-use processing constraint. However, the final `publish` action was rejected, indicating the required output `complete_model` was not fully generated.

**Supported Rules:**  
- **Step Order Validity:** The steps (split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → trace_rooms) are legally ordered and reuse available outputs, aligning with the "independent legal operations may be reordered" rule.  
- **Single-Use Processing:** All steps were applied once, avoiding irreversible failures.  

**Unresolved Cases:**  
- The `publish` rejection suggests the `complete_model` output was not explicitly generated, despite intermediate artifacts (e.g., `room_boundaries`, `wall_solids`). This may indicate an untested possibility that `complete_model` requires additional processing (e.g., combining `assembled_plan` with `wall_network` or `metric_mosaic`) not included in the trajectory.  

**Alternative Explanation:**  
The failure could stem from the `publish` tool’s criteria, which might require a specific artifact (e.g., `metric_mosaic` or `assembled_plan`) to be fully integrated into the model, which was not confirmed in the final inventory. The trajectory does not explicitly include `complete_model` in the available_outputs, ruling out its generation via the listed steps.
</trajectory_skill>

<trajectory_skill id="R19">


**Provisional Skill:**  
The trajectory establishes that the required output `walls_with_openings` is achieved by sequentially executing `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings`. These steps are necessary because:  
- `build_wall_footprints` and `extrude_walls` generate foundational wall structures (`wall_footprints`, `wall_solids`).  
- `resolve_door_positions` locates openings in model coordinates, enabling `cut_openings` to modify wall solids into the final output.  

**Observed Rules:**  
1. **Order Dependency:** `cut_openings` requires `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
2. **Single-Use Processing:** Repeating steps (e.g., `extrude_walls` after `wall_solids` is already present) voids the candidate.  
3. **Publish Finality:** `publish` is only valid when `walls_with_openings` is confirmed in `available_outputs`.  

**Untested Possibilities:**  
- Could `cut_openings` alternatively use `wall_network` (from `weld_endpoints`) instead of `wall_solids`? The trajectory does not test this path.  
- Could `resolve_door_positions` be skipped if `split_axes` (from `split_intersections`) directly defines openings? The evidence does not rule this out.  

**Unresolved Cases:**  
- The role of `stitch_sheets` or `calibrate_mosaic` in defining the coordinate system for `resolve_door_positions` is not explicitly addressed in the trajectory.  
- Whether `trace_rooms` (which produces `room_boundaries`) influences the placement of openings remains unverified.  

**Applicability:**  
This skill applies to work orders requiring wall modifications with scheduled openings, provided starting stock includes `wall_axes`, `split_axes`, and `wall_network`.
</trajectory_skill>

<trajectory_skill id="R20">


**Provisional Skill:**  
The required output `walls_with_openings` is achieved by first **extruding walls** to generate `wall_solids`, then **resolving door positions** to identify openings, and finally **cutting openings** in the wall solids. This sequence is supported by the trajectory where each step’s output is used in subsequent steps (e.g., `wall_solids` is required for `cut_openings`).  

**Established Conditions:**  
- The trajectory confirms that `extrude_walls` (step 1) produces `wall_solids`, which is a prerequisite for `cut_openings` (step 3).  
- `resolve_door_positions` (step 2) generates `door_positions`, which are used in `cut_openings` to locate openings.  
- The final `cut_openings` step produces the required `walls_with_openings`, validated by the `publish` action (step 4).  

**Untested Possibility:**  
Whether **cutting openings** could succeed without first resolving door positions (e.g., if `door_positions` were omitted) remains untested. The trajectory does not explore this alternative.  

**Ruled Out by Evidence:**  
The sequence **cutting openings before resolving door positions** is invalid, as the successful path requires `door_positions` to locate openings in `wall_solids`. Without this step, the tool `cut_openings` would lack critical input to define the openings.  

**Alternative Explanation:**  
The tool `cut_openings` may still execute if `wall_solids` is present, but the absence of `door_positions` would result in arbitrary or incorrect openings, which the trajectory’s success rules out. The evidence does not confirm or deny whether `cut_openings` could produce valid results without `door_positions`.
</trajectory_skill>