<trajectory_skill id="R01">


**Provisional Skill:**  
The trajectory demonstrates a sequence of operations to resolve door positions in model coordinates, leveraging calibrated assemblies, wall axes, and networked walls. Key steps include calibrating the mosaic (`calibrate_mosaic`), extracting wall axes (`extract_wall_axes`), splitting intersections (`split_intersections`), welding endpoints (`weld_endpoints`), and resolving door positions (`resolve_door_positions`). These steps are necessary to generate the required output `door_positions` and validate the final publication.  

**Observed Rules:**  
1. **Calibration of the mosaic** (`calibrate_mosaic`) is required to align fragments (e.g., `assembled_plan` and `metric_mosaic`) before resolving door positions.  
2. **Wall axes and split axes** (`split_intersections`, `extract_wall_axes`) are prerequisites for resolving door positions, as they define the structural framework.  
3. **Welding endpoints** (`weld_endpoints`) ensures coherent wall networks, which are critical for accurate door placement.  

**Tested Possibility:**  
The use of `calibrate_mosaic` (rather than `calibrate_east_sheet` or `calibrate_west_sheet`) is supported by the trajectory, as `assembled_plan` and `metric_mosaic` are available in the inventory, confirming that mosaic calibration suffices for this task.  

**Untested Possibility:**  
An alternative calibration method (e.g., isolating east/west sheets) could theoretically achieve the same result, but the evidence does not confirm or rule this out. The trajectory assumes mosaic calibration is sufficient, leaving open the possibility that fragment-specific calibrations might also work.  

**Alternative Explanation:**  
The success of `resolve_door_positions` depends on the availability of `wall_axes`, `split_axes`, and `wall_network`, which are derived from prior steps. The process score (1.0) and `task_success` (true) validate that these dependencies are met, but no evidence directly tests alternative pathways (e.g., bypassing wall axes).  

**Trajectory ID:** R01  
**Observations:** All steps completed without failure, and the final publication was accepted.
</trajectory_skill>

<trajectory_skill id="R07">


**Provisional Skill:**  
The required output `door_positions` must be explicitly generated via the `resolve_door_positions` tool to satisfy the work order's target. The trajectory's failure to include this step rules out alternative pathways for producing door positions, as no other tool in the provided inventory produces this output.  

**Observations:**  
- The trajectory executed `split_intersections`, `weld_endpoints`, and `build_wall_footprints`, but none of these steps produce `door_positions`.  
- The `publish` action was rejected because `door_positions` was missing from the confirmed inventory, despite other outputs (e.g., `split_axes`, `wall_network`) being available.  
- The starting_stock included `assembled_plan`, `metric_mosaic`, and `wall_axes`, but `door_positions` was not among them.  

**Untested Possibility vs. Evidence:**  
- **Untested:** Could `door_positions` be inferred from existing outputs (e.g., `wall_axes` or `split_axes`) without explicit processing?  
- **Evidence Rules Out:** No tool besides `resolve_door_positions` produces `door_positions`, and the work order’s target explicitly requires this output. Thus, reliance on indirect methods is invalid under the given rules.  

**Alternative Explanations:**  
- The failure could result from a missing tool step (i.e., `resolve_door_positions` was not called) rather than an inherent impossibility.  
- The `publish` rejection might stem from incomplete processing of wall openings (e.g., `cut_openings` not being executed) instead of a direct failure to generate `door_positions`.  

**Applicability:**  
The skill `resolve_door_positions` is critical for this work order, but its omission in the trajectory led to a failed submission. Future instances must include this step to meet the required output.
</trajectory_skill>

<trajectory_skill id="R09">


**Provisional Skill:**  
The sequence of processing operations `extrude_walls`, `resolve_door_positions`, `cut_openings`, `trace_rooms`, and `build_floor_slabs` is required to generate the `complete_model` deliverable when starting with `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, `wall_footprints`, and `wall_network`.  

**Observations Establish:**  
- **Confirmed Dependencies:**  
  - `extrude_walls` (produces `wall_solids`) is executed before `cut_openings` (produces `walls_with_openings`), ensuring wall solids exist for opening cuts.  
  - `resolve_door_positions` (produces `door_positions`) is applied after wall extrusion to align openings with model coordinates.  
  - `trace_rooms` (produces `room_boundaries`) is completed after door positioning, confirming room boundaries are derived from walls and openings.  
  - `build_floor_slabs` (produces `floor_slabs`) is the final step before publication, integrating floor elements with walls and openings.  

- **Evidence-Ruled-Out Possibility:**  
  The calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`) are unnecessary in this trajectory because the `metric_mosaic` (from starting stock) already satisfies the calibration requirement for the assembled plan.  

- **Untested Possibility:**  
  The order of `split_intersections` (produces `split_axes`) or `weld_endpoints` (produces `wall_network`) could alternatively prepare wall axes or networks, but their absence in this trajectory does not invalidate the success of the final deliverable. The `split_axes` from starting stock may have already resolved intersection splits, making these steps redundant in this case.  

**Alternative Explanations Preserved:**  
- The `wall_network` (from starting stock) may have been precomputed, obviating the need for `weld_endpoints`.  
- The `metric_mosaic` (from starting stock) might have bypassed the need for individual sheet calibrations (`calibrate_east_sheet`, `calibrate_west_sheet`).  

**Rule Applicability:**  
- **Single-Use Processing:** All steps in the trajectory were executed once, with no repeated or missing inputs, ensuring validity.  
- **Publication Condition:** The `publish` tool was used only after all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `door_positions`, etc.) were confirmed in the inventory.  

**Trajectory ID:** R09  
**Key Outputs:** `complete_model` (accepted via `publish`).
</trajectory_skill>

<trajectory_skill id="R13">


**Provisional Skill:**  
The trajectory confirms that the required output `door_positions` was not generated, as no step explicitly called `resolve_door_positions` (the only tool producing this output). The available outputs after step 4 include `wall_network`, `wall_footprints`, and `wall_solids`, but not `door_positions`, establishing that the required artifact was missing.  

**Supported Rules:**  
1. **Missing Output Rule:** The required output `door_positions` must be explicitly generated by `resolve_door_positions` to satisfy the work order.  
2. **Single-Use Processing Rule:** Repeating or omitting required processing (e.g., `resolve_door_positions`) voids the candidate, as seen in the failed submission.  

**Un-tested Possibility:**  
The untested possibility is whether `resolve_door_positions` could have been applied earlier (e.g., before `weld_endpoints` or `build_wall_footprints`) to generate `door_positions` without conflicting with subsequent steps.  

**Evidence-Ruled-Out Case:**  
The evidence rules out the possibility that `door_positions` was derived indirectly from other outputs (e.g., `wall_solids` or `wall_network`), as no tool in the trajectory produces `door_positions` except `resolve_door_positions`.  

**Alternative Explanation:**  
The rejection could also stem from incomplete processing (e.g., missing calibration steps like `calibrate_mosaic`), but the trajectory explicitly skips such steps, leaving `door_positions` ungenerated.  

**Trajectory ID:** R13  
**Observations:**  
- `door_positions` not in `available_outputs` after step 4.  
- `publish` rejected the deliverable due to missing `door_positions`.
</trajectory_skill>

<trajectory_skill id="R14">


**Provisional Skill:**  
The sequence of operations `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` reliably produces `walls_with_openings` when starting with `assembled_plan`, `metric_mosaic`, `room_boundaries`, `split_axes`, and `wall_axes`. This path is validated by the trajectory’s successful completion (task_success: true) and the final publication of `walls_with_openings`.  

**Observed Conditions:**  
- `walls_with_openings` is generated via the specified steps, confirming the dependency chain:  
  - `build_wall_footprints` (step 1) provides foundational wall data.  
  - `extrude_walls` (step 2) creates full-height wall solids.  
  - `resolve_door_positions` (step 3) maps openings to model coordinates.  
  - `cut_openings` (step 4) applies these positions to the walls.  
- The final `publish` (step 5) is triggered only after all required artifacts are confirmed in the inventory.  

**Untested Possibility:**  
Could `cut_openings` be applied before `resolve_door_positions`? The trajectory does not test this alternative order, and the evidence does not rule it out. However, the success of the recorded steps suggests that resolving door positions first is a validated prerequisite for accurate cutting.  

**Ruled-Out Explanation:**  
Repeating completed operations (e.g., `build_wall_footprints` after step 1) or omitting `resolve_door_positions` would void the candidate, as seen in the rules. The trajectory’s success hinges on executing only the missing operations in the correct order.  

**Alternative Explanations:**  
- The `split_axes` or `wall_network` might influence the cutting process, but the trajectory does not test this.  
- `metric_mosaic` or `source_sheets` could affect calibration, but their role is not explicitly confirmed here.  

**Key Rule:**  
The required output `walls_with_openings` is only achievable via the specific sequence of steps that aligns with the starting inventory and the tool’s defined dependencies.
</trajectory_skill>