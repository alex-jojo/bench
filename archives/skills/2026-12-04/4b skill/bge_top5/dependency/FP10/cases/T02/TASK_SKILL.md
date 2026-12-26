<trajectory_skill id="R01">


**Provisional Skill:**  
The trajectory establishes that resolving door positions (`resolve_door_positions`) is the correct final step for delivering scheduled door positions in model coordinates, given the prior preparation of wall axes, split intersections, and welded endpoints. The success of the work order confirms that this tool produces the required output (`door_positions`) when applied after the necessary preparatory steps.  

**Observed Conditions:**  
- The `resolve_door_positions` tool directly generates the `door_positions` output, which is the target of the work order.  
- All prior steps (calibrate_mosaic, extract_wall_axes, split_intersections, weld_endpoints) are completed without failure, ensuring the input for `resolve_door_positions` is valid.  
- The final `publish` action is executed successfully, validating that `door_positions` meets the deliverable requirements.  

**Untested Possibility vs. Ruled Out:**  
- **Untested:** Could an alternative tool (e.g., `cut_openings`) produce `door_positions` without explicitly resolving door positions? The trajectory does not explore this, leaving it untested.  
- **Ruled Out:** The `calibrate_mosaic` step (producing `metric_mosaic`) is not directly tied to door positions, as the required output is achieved via `resolve_door_positions`, not through calibration.  

**Alternative Explanations:**  
- The success of `resolve_door_positions` could depend on the accuracy of earlier steps (e.g., `split_intersections` or `weld_endpoints`), but the trajectory confirms these were completed without error.  
- The `assembled_plan` (from `stitch_sheets`) is part of the starting stock, but its role in door positioning is not explicitly demonstrated here.  

**Rules Supported:**  
- The required output (`door_positions`) is only achievable via `resolve_door_positions` when preceded by wall-axis preparation and structural alignment.  
- Processing steps are irreversible and must be completed in a validated sequence to avoid voiding the candidate.
</trajectory_skill>

<trajectory_skill id="R10">


**Provisional Skill:**  
The trajectory establishes that the complete floor-plan model is achieved by sequentially resolving door positions, tracing rooms, building floor slabs and wall footprints, extruding walls, cutting openings, and publishing. The required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) are generated through this ordered sequence, confirming that all artifacts are present for submission.  

**Supported Rules:**  
- **Order of Processing:** Door positions must be resolved before tracing rooms and building walls, as `door_positions` is a prerequisite for `cut_openings`.  
- **Dependency on Starting Stock:** `split_axes` and `wall_axes` from the starting stock enable wall network and axis processing without requiring additional steps.  
- **Final Submission:** Publishing is valid only when all required outputs (`complete_model`) are confirmed in the inventory.  

**Untested Possibility:**  
The use of `split_intersections` (to split axes at junctions) is not required here, as `split_axes` from the starting stock already provides the necessary split axes. This suggests that axis splitting may be optional depending on the input state, though the trajectory did not test this alternative.  

**Alternative Explanation:**  
The absence of `split_intersections` in the trajectory could be due to the availability of pre-splitted axes (`split_axes`) from the starting stock, rather than a failure to split axes. This preserves the possibility that axis splitting is context-dependent.
</trajectory_skill>

<trajectory_skill id="R12">


**Provisional Skill:**  
The sequence of operations `trace_rooms`, `build_wall_footprints`, `extrude_walls`, and `cut_openings` reliably produces `walls_with_openings` when executed in order, given the starting inventory includes `assembled_plan`, `door_positions`, and `split_axes`.  

**Observed Conditions:**  
- `trace_rooms` identifies room boundaries, enabling accurate wall placement.  
- `build_wall_footprints` and `extrude_walls` generate wall solids, which are prerequisites for `cut_openings`.  
- `cut_openings` successfully modifies wall solids using scheduled openings (from `door_positions`), yielding the required output `walls_with_openings`.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Could `split_axes` or `wall_axes` be used to directly define openings instead of `door_positions`? The trajectory relies on `door_positions`, but no evidence confirms or denies alternative axis-based methods.  
- **Ruled Out:** Repeating `extrude_walls` after `cut_openings` is invalid (per rules), as processing is single-use. Similarly, omitting `trace_rooms` would leave room boundaries undefined, invalidating subsequent wall placement.  

**Alternative Explanations:**  
- `stitch_sheets` or `calibrate_mosaic` were not used, but the required output was achieved via standard wall processing.  
- `weld_endpoints` or `resolve_door_positions` could have been interleaved, but the trajectory’s order was sufficient.  

**Applicability:**  
This skill applies to work orders requiring wall solids with scheduled openings, provided the starting inventory includes room boundaries and door positions.
</trajectory_skill>

<trajectory_skill id="R18">


**Provisional Skill:**  
The sequence of tools `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings` reliably produces `walls_with_openings` when applied in order, given the starting stock includes `wall_axes`, `split_axes`, and `wall_network`.  

**Observed Conditions:**  
- `build_wall_footprints` (step 1) and `extrude_walls` (step 2) generate foundational wall structures (`wall_footprints`, `wall_solids`).  
- `resolve_door_positions` (step 3) maps openings to model coordinates, enabling `cut_openings` (step 4) to modify `wall_solids` into `walls_with_openings`.  
- The final `publish` (step 5) confirms `walls_with_openings` is in the inventory, satisfying the deliverable.  

**Tested vs. Untested Possibilities:**  
- **Ruled out:** Alternative tools (e.g., `split_intersections` or `weld_endpoints`) are unnecessary here, as the required output is achieved via the direct sequence.  
- **Untested:** Could `cut_openings` operate without `resolve_door_positions`? The trajectory confirms `resolve_door_positions` is required for successful `cut_openings`, but this dependency is not explicitly validated in other trajectories.  

**Alternative Explanations:**  
- The success of `cut_openings` depends on prior wall construction (`wall_solids`) and door positioning, which are explicitly provided in the starting stock.  
- The single-use nature of tools ensures no redundant steps, aligning with the "fewest calls" constraint.
</trajectory_skill>

<trajectory_skill id="R20">


**Provisional Skill:**  
The work order for "Complete floor-plan model" is successfully completed by sequentially applying `build_floor_slabs`, `build_wall_footprints`, `extrude_walls`, `cut_openings`, and `publish`. The required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, and `complete_model`) are generated and validated through the trajectory.  

**Observations Establish:**  
- The final `publish` action confirms the deliverable (`complete_model`) is accepted, indicating all required artifacts (`floor_slabs`, `wall_solids`, `walls_with_openings`, `door_positions`, etc.) are in the confirmed inventory.  
- The starting stock (`assembled_plan`, `metric_mosaic`, `room_boundaries`, etc.) and intermediate steps (`wall_network`, `split_axes`) are reused, aligning with the rule that processing is single-use and must avoid redundant operations.  

**Untested Possibility vs. Ruled Out:**  
- **Untested:** Whether calibrating individual fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) was necessary. The trajectory skips these steps, but the starting stock includes `metric_mosaic`, which may imply calibration was already completed.  
- **Ruled Out:** The need for `split_intersections` (to generate `split_axes`) is unnecessary here, as `split_axes` is already in the starting stock. The trajectory’s use of `wall_axes` and `wall_network` suggests axis splitting was preprocessed.  

**Alternative Explanations:**  
- The absence of `split_intersections` could reflect a different workflow where `split_axes` was pre-generated, or the task’s requirements did not demand axis splitting.  
- The success of `publish` hinges on the presence of `door_positions` and `walls_with_openings`, which are explicitly generated in the trajectory, but alternative workflows might rely on different outputs (e.g., `wall_solids` alone).  

**Applicability:**  
This skill applies to instances where the deliverable requires floor slabs, walls, and door openings, and where starting stock includes key intermediate outputs like `assembled_plan` and `metric_mosaic`.
</trajectory_skill>