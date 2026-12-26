<trajectory_skill id="R01">


**Provisional Skill:**  
The tool `resolve_door_positions` is applicable when wall axes (`wall_axes`) and split axes (`split_axes`) are available, and the wall network (`wall_network`) is fully constructed. This allows locating scheduled openings in model coordinates to generate `door_positions`.  

**Supported Rules:**  
1. **Sequence Dependency:** `resolve_door_positions` requires `wall_axes`, `split_axes`, and `wall_network` to be present in the inventory (observed in trajectory R01, step 6).  
2. **Final Output Requirement:** `door_positions` must be explicitly generated via `resolve_door_positions` to trigger `publish` (observed in R01, step 7).  

**Untested Possibility:**  
Alternative tools (e.g., `cut_openings` or `trace_rooms`) could theoretically infer door positions from raw geometry, but the trajectory confirms `resolve_door_positions` is the validated method.  

**Evidence-Ruled-Out Cases:**  
- Reusing `wall_solids` or `floor_slabs` without wall axes/split axes would fail (no such steps in R01).  
- Skipping `split_intersections` or `weld_endpoints` would leave incomplete wall networks, invalidating `resolve_door_positions` (observed in R01, steps 4–5).  

**Alternative Explanations:**  
- `door_positions` could theoretically derive from `assembled_plan` directly, but the trajectory explicitly uses `resolve_door_positions`, which aligns with the required output (`door_positions`).  
- The success of `publish` (R01, step 7) confirms `door_positions` is the only valid output for this work order.
</trajectory_skill>

<trajectory_skill id="R02">


**Provisional Skill:**  
The trajectory establishes a validated sequence of operations to generate `floor_slabs` by first assembling the plan (`stitch_sheets`), extracting and splitting wall axes (`extract_wall_axes`, `split_intersections`), welding endpoints into a coherent wall network (`weld_endpoints`), building wall footprints (`build_wall_footprints`), tracing room boundaries (`trace_rooms`), and finally constructing floor slabs (`build_floor_slabs`). The successful publication (`publish`) confirms that all required outputs (`floor_slabs`) are in the inventory, satisfying the work order’s target.  

**Observed Rules:**  
- **Sequential Dependency:** `stitch_sheets` must precede `extract_wall_axes` to provide a unified plan for axis extraction.  
- **Single-Use Processing:** Each tool (e.g., `weld_endpoints`, `build_wall_footprints`) is applied once, aligning with the "single-use" constraint.  
- **Final Submission:** `publish` is only invoked when all required artifacts (`floor_slabs`) are confirmed in the inventory.  

**Untested Possibility:**  
An alternative path could involve calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) before stitching, though the trajectory bypasses this. Calibration might refine measurements but is not required for the successful outcome here.  

**Evidence-Ruled-Out Case:**  
Repeating completed processing (e.g., `weld_endpoints` after `split_intersections`) would void the candidate, as the trajectory shows no such reuse.  

**Alternative Explanation:**  
The order of `trace_rooms` before `build_floor_slabs` might be reversed in other cases, but the current sequence aligns with the inventory’s final state, ensuring `room_boundaries` are available for slab generation.
</trajectory_skill>

<trajectory_skill id="R03">


**Provisional Skill:**  
The trajectory confirms that the `build_floor_slabs` tool was not executed, leaving `floor_slabs` absent from the inventory. The observed outputs include `walls_with_openings`, `door_positions`, and `assembled_plan`, but `floor_slabs` are missing, which is required for the `complete_model` deliverable.  

**Supported Rules:**  
- **Missing Output Rule:** The absence of `floor_slabs` in the final inventory (not present in `available_outputs`) rules out the possibility that it was already generated or reused.  
- **Publication Rejection Rule:** The `publish` action was rejected because the required artifact `complete_model` (dependent on `floor_slabs`) was not fully realized.  

**Untested Possibility:**  
Could `floor_slabs` have been implicitly generated via an unrecorded processing step (e.g., a tool not explicitly called in the trajectory)? The evidence rules this out because `floor_slabs` are not in the starting_stock or any step’s `produces` list, and no tool in the trajectory produces it.  

**Unresolved Case:**  
The trajectory omits `build_floor_slabs`, but the work order’s target explicitly requires floor slabs. Whether this omission was intentional (e.g., a tool not needed) or an error (e.g., a missing step) remains unresolved.
</trajectory_skill>

<trajectory_skill id="R04">


**Provisional Skill:**  
The required output `walls_with_openings` was not generated in the trajectory, indicating that the `cut_openings` processing operation was not executed. The available outputs after step 3 (`door_positions`, `room_boundaries`, `floor_slabs`, etc.) do not include `walls_with_openings`, which is necessary for the `publish` action to succeed.  

**Supported Rules:**  
1. **`cut_openings` is required to produce `walls_with_openings`**: The trajectory’s failure to include `cut_openings` (which directly produces `walls_with_openings`) rules out its use as a valid path to the required output.  
2. **Publish rejection depends on required outputs**: The `publish` action was rejected because `walls_with_openings` was missing, confirming that all artifacts in `required_output` must be present for submission.  

**Untested Possibility:**  
Could `walls_with_openings` be derived indirectly (e.g., through `extrude_walls` or `stitch_sheets`)? The tools do not indicate such a pathway, and the available outputs after step 3 do not include `walls_with_openings`, ruling out alternative explanations.  

**Unresolved Case:**  
The trajectory skipped `cut_openings`, but the tools do not specify that `walls_with_openings` can be generated via other means. This suggests a missing step in the workflow, though the rules do not explicitly prohibit omitting `cut_openings` in this instance.  

**Trajectory ID:** `R04`  
**Observations:**  
- `cut_openings` was not called.  
- `walls_with_openings` was absent in final available outputs.  
- `publish` failed due to missing `walls_with_openings`.
</trajectory_skill>

<trajectory_skill id="R05">


**Provisional Skill:**  
The required output `door_positions` must be generated by the `resolve_door_positions` tool, which locates scheduled openings in model coordinates. The trajectory failed to apply this tool, leading to the rejection of the publication.  

**Observations:**  
- The trajectory included calibration, stitching, and axis extraction but skipped `resolve_door_positions`, the only tool that produces `door_positions`.  
- The `publish` action was rejected because `door_positions` was not in the confirmed inventory.  
- The `starting_stock` included `west_metric` but not `door_positions`, indicating this output is not pre-existing.  

**Untested Possibility vs. Evidence:**  
- **Untested:** Could `door_positions` be derived from other outputs (e.g., `wall_axes` or `assembled_plan`) without `resolve_door_positions`?  
- **Evidence Rules Out:** No tool besides `resolve_door_positions` produces `door_positions`, and the trajectory’s steps did not include this tool.  

**Alternative Explanations:**  
- The failure may stem from missing inputs for `resolve_door_positions` (e.g., `wall_axes` or `assembled_plan`), but these were present in the inventory.  
- The rejection could also reflect a rule requiring `door_positions` to be explicitly resolved, not inferred.  

**Applicability:**  
`resolve_door_positions` must be applied after `extract_wall_axes` and `stitch_sheets` to generate `door_positions`, ensuring the publication passes.
</trajectory_skill>

<trajectory_skill id="R06">


**Provisional Skill:**  
The sequence of operations `extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` reliably produces `walls_with_openings` when applied in order, given the starting inventory `assembled_plan, east_metric, source_sheets, west_metric`.  

**Observations Establish:**  
- All steps in the trajectory completed without failure, confirming the validity of the workflow.  
- `walls_with_openings` was generated as the final output, aligning with the work order’s target.  
- The inventory after step 7 included `walls_with_openings`, validating its correctness.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `cut_openings` produce `walls_with_openings` without `resolve_door_positions`? The trajectory’s success depends on `resolve_door_positions`, but this step’s necessity is not proven by this single case.  
- **Ruled Out:** Repeating `extrude_walls` after `walls_with_openings` is invalid, as processing is single-use and voids the candidate.  

**Alternative Explanations:**  
- The workflow’s success may depend on the specific layout of `assembled_plan` and `source_sheets`, which are not fully described.  
- `cut_openings` could theoretically use alternative inputs (e.g., `wall_solids` directly), but the trajectory’s steps are the only confirmed method.  

**Applicability:**  
This skill applies to work orders requiring `walls_with_openings` when the starting inventory includes `assembled_plan, east_metric, source_sheets, west_metric`. Further testing is needed to confirm alternative workflows.
</trajectory_skill>

<trajectory_skill id="R07">


**Provisional Skill:**  
The required output `floor_slabs` is missing from the final inventory, indicating that the `build_floor_slabs` tool was not executed in the trajectory. The observations confirm that the steps taken (calibrate west sheet, stitch sheets, extract wall axes) do not generate `floor_slabs`, which is critical for the deliverable.  

**Established Conditions:**  
- The `build_floor_slabs` tool is the only process that produces `floor_slabs` (as per the tools list).  
- The final `publish` attempt failed because `floor_slabs` was not in the confirmed inventory.  
- The starting stock (`east_metric`, `source_sheets`) does not include `floor_slabs`.  

**Tested vs. Untested Possibilities:**  
- **Rules out:** `floor_slabs` could not have been generated without explicitly using `build_floor_slabs` (no alternative tool produces it).  
- **Untested:** Whether `floor_slabs` might be inferred from other outputs (e.g., `assembled_plan` or `wall_axes`) is unresolved. The trajectory did not attempt to derive it, leaving this as an open possibility.  

**Alternative Explanations:**  
- The failure could be due to an unmet dependency (e.g., missing inputs for `build_floor_slabs`), but the trajectory did not include this step.  
- The `publish` rejection might also depend on other artifacts (e.g., `room_boundaries` or `wall_network`), which were not confirmed in this instance.  

**Applicability:**  
This skill applies to instances where `floor_slabs` is required but not generated by the workflow, emphasizing the necessity of explicitly using `build_floor_slabs` when `floor_slabs` is a target output.
</trajectory_skill>

<trajectory_skill id="R08">


**Provisional Skill:**  
The required output `complete_model` is not explicitly generated by the tools or confirmed in the final inventory, leading to the rejection of the `publish` action. The available outputs include `assembled_plan`, `floor_slabs`, `room_boundaries`, and `door_positions`, but `complete_model` is absent, suggesting a missing step or unmet requirement for final validation.

**Observed Conditions:**  
- The final inventory (after step 6) includes `floor_slabs`, `room_boundaries`, `door_positions`, and `assembled_plan`, but not `complete_model`.  
- The `publish` tool was called but rejected, indicating that the deliverable `complete_model` was not fully realized.  
- The `assembled_plan` (from starting_stock) is present, but its integration with other outputs (e.g., `floor_slabs`, `walls_with_openings`) may not meet the required criteria for `complete_model`.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** The `complete_model` might be a composite of `assembled_plan` and other outputs (e.g., `walls_with_openings`, `door_positions`) that were not explicitly combined in the trajectory.  
- **Ruled-Out:** The `complete_model` is not produced by any tool in the trajectory, and the `publish` rejection confirms that it is not present in the final inventory.  

**Alternative Explanations:**  
- The `complete_model` could require additional processing (e.g., `stitch_sheets`, `calibrate_mosaic`) not executed in this trajectory.  
- The rejection may stem from a system rule requiring `complete_model` to be explicitly generated, not just assembled from existing outputs.  

**Applicability:**  
This skill applies to instances where a final deliverable depends on a composite output not explicitly generated by tools, necessitating further steps or validation.
</trajectory_skill>

<trajectory_skill id="R09">


**Provisional Skill:**  
The trajectory establishes that the required deliverable (`complete_model`) is achieved by sequentially applying `extrude_walls`, `resolve_door_positions`, `cut_openings`, `trace_rooms`, and `build_floor_slabs`, producing the necessary outputs (`wall_solids`, `door_positions`, `walls_with_openings`, `room_boundaries`, `floor_slabs`). These steps are validated by their successful completion (no irreversible failures) and the final `publish` action, which confirms all artifacts are in the confirmed inventory.  

**Supported Rules:**  
- **Order of Processing:** The steps follow a logical flow: walls → doors → openings → rooms → floors, aligning with the target of "Deliver the room floors and walls with all scheduled door openings."  
- **Single-Use Processing:** Each tool was applied once, avoiding repetition of completed operations.  
- **Inventory Reuse:** Intermediate outputs (e.g., `wall_solids`, `door_positions`) were reused to generate final artifacts.  

**Untested Possibility:**  
An alternative path could involve `stitch_sheets` or `calibrate_mosaic` to integrate fragments, but these were not executed in this trajectory. The success of the current path rules out the necessity of such steps for this instance, though they might be relevant in other contexts.  

**Alternative Explanations:**  
- The absence of `stitch_sheets` or `calibrate_mosaic` does not preclude their use in other work orders.  
- The final `publish` depends on the presence of all required outputs, which were met through the executed steps.  

**Unconfirmed Case:**  
Whether `split_intersections` or `weld_endpoints` could replace some steps (e.g., `extrude_walls`) remains untested and is not ruled out by this trajectory.
</trajectory_skill>

<trajectory_skill id="R10">


**Provisional Skill:**  
The required output `walls_with_openings` is not produced in the trajectory, indicating that the `cut_openings` tool was not executed. The available outputs after the failed step include `assembled_plan`, `east_metric`, `source_sheets`, `split_axes`, `wall_axes`, `wall_network`, and `west_metric`, but `walls_with_openings` is missing.  

**Established Conditions:**  
- The `cut_openings` tool (which produces `walls_with_openings`) was not applied in the trajectory.  
- The failure to trace rooms (`trace_rooms`) led to a candidate void, but this does not resolve the missing required output.  
- The inventory includes intermediate steps like `wall_network` and `split_axes`, but these do not directly enable `cut_openings` without explicit execution.  

**Untested Possibility vs. Evidence:**  
- **Untested:** Could `walls_with_openings` be derived indirectly from existing outputs (e.g., `wall_network` or `split_axes`) without explicitly calling `cut_openings`?  
- **Evidence Rules Out:** The trajectory’s failure to produce `walls_with_openings` confirms that `cut_openings` must be explicitly applied, as no other tool produces this output.  

**Alternative Explanation:**  
The failure to trace rooms (`trace_rooms`) may have been a separate issue, but the absence of `walls_with_openings` definitively indicates that `cut_openings` was not executed, even if other steps were completed.
</trajectory_skill>

<trajectory_skill id="R11">


**Provisional Skill:**  
The sequence of operations `extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions` is required to generate `door_positions` in model coordinates, given the availability of `assembled_plan`, `east_metric`, and `west_metric`.  

**Observed Conditions:**  
- The trajectory confirms that `wall_axes`, `split_axes`, and `wall_network` are produced as intermediates, enabling `resolve_door_positions` to generate the required `door_positions`.  
- The final `publish` action succeeds only after `door_positions` is in the inventory, validating its correctness.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** Could `door_positions` be derived directly from `assembled_plan` without resolving wall axes? The trajectory does not test this, as `resolve_door_positions` is the only tool producing `door_positions`.  
- **Ruled Out:** `calibrate_mosaic` or `stitch_sheets` cannot generate `door_positions` (no such output in the trajectory).  

**Alternative Explanations:**  
- `resolve_door_positions` might rely on `wall_network` (produced by `weld_endpoints`) rather than `split_axes` or `wall_axes`, but the trajectory’s success does not confirm or reject this dependency.  
- The use of `assembled_plan` as input to `resolve_door_positions` is untested but plausible, as it is part of the starting stock.
</trajectory_skill>

<trajectory_skill id="R12">


**Provisional Skill:**  
The trajectory confirms that `build_floor_slabs` is valid when preceded by `split_intersections`, `weld_endpoints`, `build_wall_footprints`, and `trace_rooms`. These steps ensure the availability of `split_axes`, `wall_network`, `wall_footprints`, and `room_boundaries`, respectively, which are critical for generating accurate floor slabs.  

**Observations:**  
- **Confirmed Conditions:**  
  - `split_intersections` (step 1) produces `split_axes`, enabling wall axis splitting.  
  - `weld_endpoints` (step 2) creates `wall_network`, resolving coincident endpoints.  
  - `build_wall_footprints` (step 3) generates `wall_footprints`, essential for room boundaries.  
  - `trace_rooms` (step 4) identifies `room_boundaries`, directly informing floor slab placement.  
  - `build_floor_slabs` (step 5) is executed after all prior steps, producing `floor_slabs` as the required output.  

- **Untested Possibility:**  
  Could `build_floor_slabs` succeed without `trace_rooms`? The trajectory assumes `room_boundaries` is necessary, but no evidence rules out alternative methods (e.g., using `wall_network` alone).  

**Alternative Explanations:**  
- `trace_rooms` might not be strictly required if `wall_network` already defines room boundaries.  
- `split_intersections` could theoretically be bypassed if `wall_axes` are pre-splitted, though the trajectory explicitly uses it.  

**Applicability:**  
This skill applies to work orders requiring floor slabs where wall axes, network, and room boundaries must be explicitly defined. The sequence is validated by the trajectory’s success, but dependencies on `trace_rooms` remain unproven.
</trajectory_skill>

<trajectory_skill id="R13">


**Provisional Skill:**  
The required output `floor_slabs` must be explicitly generated by the `build_floor_slabs` tool, as no other tool in the inventory produces this output. The trajectory’s failure to execute `build_floor_slabs` (steps 1–4) and subsequent rejection of `publish` confirms that `floor_slabs` was not available in the inventory, even though intermediate steps like `stitch_sheets` and `extract_wall_axes` were completed.  

**Supported Rules:**  
1. **Necessity of `build_floor_slabs`:** The `floor_slabs` output is exclusively produced by `build_floor_slabs`, ruling out alternative methods (e.g., derived from `wall_solids` or `assembled_plan`).  
2. **Publication Requirements:** `publish` is only valid when all required artifacts (including `floor_slabs`) are in the confirmed inventory.  

**Untested Possibility:**  
Could `floor_slabs` be inferred from other outputs (e.g., `wall_solids` or `assembled_plan`) without explicitly calling `build_floor_slabs`? The trajectory’s failure to generate `floor_slabs` suggests this is not possible, but the tool’s single-use rule prevents confirmation.  

**Alternative Explanations:**  
- The `publish` rejection might stem from incomplete processing (e.g., missing `extrude_walls` or `resolve_door_positions`), but the trajectory’s steps do not include these.  
- The `starting_stock` may have included `floor_slabs` implicitly, but the trajectory’s observations show it was not present in the final inventory.
</trajectory_skill>

<trajectory_skill id="R14">


**Provisional Skill:**  
The sequence of processing steps `split_intersections`, `weld_endpoints`, `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings` reliably produces the required output `walls_with_openings` when the starting inventory includes `assembled_plan`, `east_metric`, `source_sheets`, `wall_axes`, and `west_metric`.  

**Observed Conditions:**  
- **Confirmed:** The trajectory successfully completes `cut_openings` (step 6), yielding `walls_with_openings` in the available outputs.  
- **Inventory Trace:** All intermediate outputs (e.g., `split_axes`, `wall_network`, `wall_solids`, `door_positions`) are generated and validated before the final step.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could alternative tools (e.g., `stitch_sheets` or `calibrate_mosaic`) interfere with the wall model? The trajectory avoids them, but their absence does not rule out their potential role in edge cases.  
- **Ruled-Out:** Repeating `extrude_walls` or `weld_endpoints` is invalid, as these operations are single-use and already completed.  

**Alternative Explanations:**  
- The success of `cut_openings` depends on prior steps (e.g., `resolve_door_positions`), but no evidence confirms or denies whether `door_positions` could be derived differently.  
- The final `publish` step is valid only when all artifacts (including `walls_with_openings`) are confirmed, which aligns with the observed outcome.  

**Unresolved Cases:**  
- Whether `split_intersections` is strictly necessary for `cut_openings` remains untested.  
- The role of `assembled_plan` in validating `walls_with_openings` is not explicitly documented in the trajectory.
</trajectory_skill>

<trajectory_skill id="R15">


**Provisional Skill:**  
The trajectory confirms that `resolve_door_positions` (required to generate `door_positions`) was not executed in the sequence leading to the failed submission. The available outputs after step 3 include `wall_network`, `wall_footprints`, and `split_axes`, but `door_positions` is absent, indicating the missing processing step.  

**Supported Rules:**  
- **Missing Output Rule:** The required output `door_positions` is not present in the confirmed inventory, necessitating the use of `resolve_door_positions` to fulfill the work order.  
- **Single-Use Processing:** Repeating已完成的 processing (e.g., `split_intersections`, `weld_endpoints`) is invalid, as the inventory reflects only completed operations.  

**Unresolved Cases:**  
- **Alternative Explanation:** The absence of `door_positions` could imply that the scheduled openings were not properly identified, but the trajectory does not include evidence of this (e.g., unprocessed `wall_solids` or `cut_openings`).  
- **Publication Rejection:** The failed submission (`publication_rejected`) directly ties to the missing `door_positions`, but the trajectory does not clarify whether the rejection was due to incomplete processing or invalid formatting.  

**Cited Trajectory:**  
- **Trajectory ID:** `R15`  
- **Key Observation:** `door_positions` is not in `available_outputs` after step 3, and `publish` was rejected without further diagnostic details.  

**Next Action:**  
Execute `resolve_door_positions` to generate `door_positions` and reattempt submission.
</trajectory_skill>

<trajectory_skill id="R16">


**Skill:**  
The trajectory establishes a provisional skill for completing a floor-plan model by sequentially applying specific processing steps to generate required outputs and finalize the deliverable.  

**Supported Rules:**  
1. **Order of Processing:** The steps `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, `cut_openings`, `trace_rooms`, and `build_floor_slabs` must be executed in sequence to produce the required artifacts (`wall_footprints`, `wall_solids`, `door_positions`, `walls_with_openings`, `room_boundaries`, `floor_slabs`).  
2. **Final Publication:** The `publish` tool is triggered only when all required outputs (`complete_model`) are confirmed in the inventory, as evidenced by the terminal `publication_accepted` state.  
3. **Inventory Dependency:** Each step reuses previously generated outputs (e.g., `wall_axes`, `split_axes`) and adds new ones (e.g., `wall_solids`, `floor_slabs`) to the available_outputs list.  

**Untested Possibility:**  
An alternative order of processing (e.g., building floor slabs before walls) might still yield the deliverable, but the trajectory does not test this.  

**Evidence-Ruled-Out Cases:**  
- Repeating completed processing (e.g., `extrude_walls` after `wall_solids`) is voided, as seen in the irreversible failure flag for invalid actions.  
- Skipping steps (e.g., `resolve_door_positions` before `cut_openings`) would leave door openings unaddressed, but this is not observed in the trajectory.  

**Unresolved Cases:**  
- The role of `stitch_sheets` or `calibrate_mosaic` in the final deliverable is not tested, as these tools are not used in the trajectory.  
- The exact relationship between `assembled_plan` and the final `complete_model` is not explicitly defined in the trajectory.  

**Trajectory ID:** R16  
**Observations:** All steps completed successfully, with no irreversible failures, and the final `publish` action confirmed the presence of all required outputs.
</trajectory_skill>

<trajectory_skill id="R17">


**Provisional Skill:**  
The required output `walls_with_openings` was not generated because the `cut_openings` tool was never applied. The workflow included steps like `extrude_walls` (producing `wall_solids`), `split_intersections`, `weld_endpoints`, and `build_wall_footprints`, but none of these directly or indirectly triggered the cutting of scheduled openings.  

**Observations:**  
- **Confirmed Outputs:** `assembled_plan`, `east_metric`, `source_sheets`, `split_axes`, `wall_axes`, `wall_network`, `wall_footprints`, `west_metric`.  
- **Missing Output:** `walls_with_openings` (required for submission).  
- **Final Action:** `publish` was rejected because `walls_with_openings` was not in the confirmed inventory.  

**Untested Possibility:**  
Could `walls_with_openings` have been generated through an unrecorded or alternative process (e.g., modifying `wall_solids` without explicit `cut_openings`)?  

**Evidence-Ruled-Out Explanation:**  
The `cut_openings` tool is the only process that produces `walls_with_openings` (as per the tools' `produces` fields). Since this tool was not invoked in the trajectory, the output could not have been generated through any other means.  

**Alternative Explanation:**  
The workflow may have omitted `cut_openings` due to a procedural oversight, but the rules require that all missing processing steps be explicitly called to avoid voiding the candidate.
</trajectory_skill>

<trajectory_skill id="R18">


**Provisional Skill:**  
The sequence of steps `weld_endpoints`, `build_wall_footprints`, `trace_rooms`, and `build_floor_slabs` reliably produces `floor_slabs` as the required output for the "Room floors" work order, given the starting inventory includes `assembled_plan`, `east_metric`, `source_sheets`, `split_axes`, `wall_axes`, and `west_metric`.  

**Observations Establish:**  
- `weld_endpoints` (step 1) creates `wall_network`, enabling subsequent wall-related operations.  
- `build_wall_footprints` (step 2) and `trace_rooms` (step 3) generate `wall_footprints` and `room_boundaries`, respectively, which are prerequisites for `build_floor_slabs` (step 4).  
- `build_floor_slabs` (step 4) successfully produces `floor_slabs`, confirmed by its inclusion in `available_outputs` before `publish` (step 5).  

**Tested vs. Untested:**  
- **Ruled Out:** The possibility that `build_floor_slabs` would fail without prior steps (e.g., `weld_endpoints` or `trace_rooms`) is invalid, as the trajectory shows these dependencies are explicitly fulfilled.  
- **Untested:** Whether alternative tools (e.g., `stitch_sheets` or `calibrate_mosaic`) could indirectly enable `floor_slabs` is unexplored, though the tools list confirms `build_floor_slabs` is the sole producer of `floor_slabs`.  

**Alternative Explanations:**  
- `floor_slabs` might have been generated via an unlisted process, but the starting inventory and tool outputs explicitly exclude this.  
- The success of `publish` (step 5) depends on `floor_slabs` being in `available_outputs`, which is directly tied to `build_floor_slabs` completing without irreversible failure.
</trajectory_skill>

<trajectory_skill id="R19">


**Provisional Skill:**  
The trajectory establishes that the required artifacts for the `complete_model` (e.g., `floor_slabs`, `wall_solids`, `walls_with_openings`, `door_positions`) were not generated. The available outputs after step 5 include only `assembled_plan`, `wall_axes`, `split_axes`, and calibrated metrics, but not the structural or door-related components needed for the deliverable.  

**Observations:**  
- The `publish` step was rejected because the `complete_model` artifacts were missing.  
- The `stitch_sheets` and `extract_wall_axes` steps were completed, but they do not produce the necessary structural elements (e.g., `floor_slabs`, `wall_solids`).  
- The `resolve_door_positions` tool was not used, ruling out the possibility of scheduled door openings being resolved.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could the `build_floor_slabs` or `extrude_walls` tools have been applied in an alternative sequence to generate missing components?  
- **Ruled Out:** The `complete_model` requires `walls_with_openings` (from `cut_openings`) and `door_positions` (from `resolve_door_positions`), which were not executed in this trajectory.  

**Alternative Explanations:**  
- The rejection might stem from incomplete processing of the model’s structural and door components, not a failure in the tools themselves.  
- The `assembled_plan` may lack integration with floor and wall data, necessitating additional steps like `build_floor_slabs` or `extrude_walls`.  

**Applicability:**  
This skill applies to instances where the required deliverable depends on unexecuted processing steps (e.g., structural generation or door positioning) that are critical for validation.
</trajectory_skill>

<trajectory_skill id="R20">


**Provisional Skill:**  
The sequence of actions `build_wall_footprints`, `extrude_walls`, and `cut_openings` reliably produces `walls_with_openings` when applied in order, given the starting stock includes `wall_axes`, `wall_network`, and `door_positions`. This sequence is confirmed by the successful publication in trajectory `R20` (steps 1–4).  

**Observed Rules:**  
1. **Required Output Flow:** `walls_with_openings` is generated by first creating wall solids (`extrude_walls`) and then cutting openings (`cut_openings`).  
2. **Single-Use Processing:** Repeating prior steps (e.g., `build_wall_footprints` again) is invalid, as seen in the trajectory’s irreversible failure handling.  
3. **Publication Condition:** `publish` is triggered only when all artifacts (including `walls_with_openings`) are confirmed in `available_outputs`.  

**Tested Possibility:**  
The trajectory confirms that `cut_openings` directly produces `walls_with_openings` without requiring intermediate calibration (e.g., `calibrate_east_sheet` or `calibrate_west_sheet`), which are present in the starting stock but unused here.  

**Untested Possibility:**  
Calibration of fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) might be necessary in other cases where `assembled_plan` is not already available, but this instance’s success does not rule out such a requirement.  

**Alternative Explanations:**  
- `stitch_sheets` or `trace_rooms` could theoretically be used to prepare the plan, but their absence does not invalidate the current workflow.  
- `split_intersections` or `weld_endpoints` are not required here, as `wall_network` is already present.  

**Unresolved Cases:**  
- Whether calibration steps are universally required when `assembled_plan` is missing.  
- Whether `door_positions` must be explicitly resolved before `cut_openings` in all scenarios.
</trajectory_skill>