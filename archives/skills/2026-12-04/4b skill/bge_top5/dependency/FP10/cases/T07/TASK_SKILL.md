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

<trajectory_skill id="R14">


**Provisional Skill:**  
The trajectory establishes that the required deliverable (`complete_model`) is achieved by sequentially applying tools to generate floor slabs, wall solids, and openings, culminating in publication. The observed success confirms that the sequence of `trace_rooms`, `build_floor_slabs`, `build_wall_footprints`, `extrude_walls`, and `cut_openings` suffices to produce the final output, given the starting stock includes `assembled_plan`, `door_positions`, and `metric_mosaic`.  

**Observed Conditions:**  
- All steps were completed without failure, confirming the availability of intermediate outputs (e.g., `room_boundaries`, `wall_solids`, `walls_with_openings`).  
- The final `publish` action was accepted, validating that all required artifacts (`floor_slabs`, `wall_solids`, `walls_with_openings`, etc.) are present in the inventory.  

**Tested vs. Untested Possibilities:**  
- **Tested:** The use of `trace_rooms` to generate `room_boundaries` and `build_floor_slabs` to create `floor_slabs` is confirmed as effective, as these outputs are included in the final inventory.  
- **Untested:** The calibration of individual sheets (`calibrate_east_sheet`, `calibrate_west_sheet`) or the use of `split_axes` without `split_intersections` remains unexplored. The presence of `metric_mosaic` in the starting stock suggests that calibration may not be required, but this is not definitively ruled out by the trajectory.  

**Alternative Explanations:**  
- The success of the task could alternatively rely on the pre-existing `assembled_plan` and `wall_network` without explicitly using `extrude_walls` or `cut_openings`, though the trajectory explicitly includes these steps.  
- The final publication might depend on `metric_mosaic` rather than `assembled_plan`, but the trajectory confirms both are present.  

**Applicability:**  
This skill applies to work orders requiring the assembly of floor and wall structures with scheduled openings, provided the starting stock includes foundational outputs like `assembled_plan` and `door_positions`.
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

<trajectory_skill id="R19">


**Provisional Skill:**  
The trajectory establishes a sequence of processing steps that successfully generate the required `complete_model` by building floor slabs, extruding walls, resolving door positions, and cutting openings. The skill is grounded in the rule that **processing steps must be ordered to produce intermediate outputs** (e.g., `floor_slabs`, `wall_solids`, `walls_with_openings`) and that **final submission requires all artifacts to be in the confirmed inventory** (e.g., `door_positions`, `walls_with_openings`).  

**Observations:**  
- **Confirmed Outputs:** `floor_slabs`, `wall_footprints`, `wall_solids`, `door_positions`, `walls_with_openings`, and `assembled_plan` are all in the inventory, satisfying the target deliverable.  
- **Resources:** 7 work units and 8 remaining calls were used, consistent with single-use processing constraints.  

**Tested vs. Untested Possibilities:**  
- **Rules Out:** Calibration of fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) is unnecessary here, as `assembled_plan` and `metric_mosaic` were already in the starting stock.  
- **Untested:** Whether `split_intersections` or `stitch_sheets` could replace `extrude_walls` or `resolve_door_positions` to achieve the same result remains unverified.  

**Alternative Explanations:**  
- The absence of `split_axes` in the final inventory might be due to its redundancy if `wall_axes` and `wall_network` already define the necessary geometry.  
- The success of `publish` depends on the completeness of the inventory, which is confirmed by the terminal `publication_accepted` status.  

**Applicability:**  
This skill applies to scenarios where the starting stock includes an assembled plan and wall axes, and the deliverable requires floor slabs, walls, and door openings.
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