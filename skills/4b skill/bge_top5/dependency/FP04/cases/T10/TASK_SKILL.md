<trajectory_skill id="R01">


**Provisional Skill:**  
The trajectory establishes that resolving door positions (`resolve_door_positions`) is the required operation to generate the `door_positions` output, which is necessary for task success. The sequence of steps (calibrate_mosaic → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → resolve_door_positions → publish) confirms that preparatory operations (axial, structural, and spatial analysis) are prerequisites for locating door openings in model coordinates.  

**Observations:**  
- The `door_positions` output was successfully generated in **step 6** and validated in **step 7** via publication.  
- The `available_outputs` list in each step includes `door_positions` only after **step 6**, confirming its production.  
- The `process_score` reaches **1.0** upon submission, indicating all required operations were completed without voiding the candidate.  

**Distinguished Possibilities:**  
- **Tested:** The `resolve_door_positions` tool is the only method producing `door_positions`, as no other tool in the inventory generates this output. The successful publication confirms this pathway is valid.  
- **Untested:** Alternative methods (e.g., deriving door positions from `room_boundaries` directly) are not ruled out by the evidence. The trajectory does not explore such possibilities, leaving them open for future exploration.  

**Alternative Explanations:**  
- The `door_positions` could theoretically be inferred from `room_boundaries` or `wall_network`, but the trajectory explicitly uses `resolve_door_positions`, which is the designated tool for this task.  
- The success of the task does not preclude other valid workflows; the current path is one of many possible solutions.  

**Applicability:**  
This skill applies to work orders requiring door position data, where preparatory steps (axial, structural, and spatial analysis) must precede resolution. The `resolve_door_positions` tool is critical for tasks dependent on model-coordinate openings.
</trajectory_skill>

<trajectory_skill id="R05">


**Provisional Skill:**  
The sequence of steps `trace_rooms`, `resolve_door_positions`, and `cut_openings` is required to produce `walls_with_openings` for the deliverable "Deliver the walls with all scheduled openings cut."  

**Observed Conditions:**  
- `trace_rooms` (produces `room_boundaries`) is necessary to identify room boundaries, which are prerequisites for locating door openings.  
- `resolve_door_positions` (produces `door_positions`) is critical to map openings in model coordinates, enabling the next step.  
- `cut_openings` (produces `walls_with_openings`) directly fulfills the required output by modifying wall solids.  
- The final `publish` action succeeds only after all three steps are completed, confirming the deliverable is accepted.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could alternative tools (e.g., `split_intersections` or `weld_endpoints`) indirectly enable `cut_openings` without explicitly resolving door positions? The trajectory does not explore this.  
- **Ruled-Out:** `calibrate_east_sheet` or `calibrate_west_sheet` (producing `east_metric`/`west_metric`) are irrelevant here, as they pertain to fragment calibration, not wall modifications.  

**Alternative Explanations:**  
- `split_axes` (from `split_intersections`) might refine wall axes but is not used in this trajectory.  
- `stitch_sheets` (producing `assembled_plan`) is already in starting stock, so it does not contribute to the final output.  

**Key Rule:**  
The required output `walls_with_openings` depends on sequential processing of room boundaries, door positions, and wall modifications, with no overlap allowed between steps.
</trajectory_skill>

<trajectory_skill id="R12">


**Provisional Skill:**  
The trajectory confirms that the required deliverable ("complete_model") was achieved by sequentially executing **build_wall_footprints**, **extrude_walls**, **trace_rooms**, **build_floor_slabs**, **resolve_door_positions**, and **cut_openings**, followed by **publish**. These steps align with the necessary processing dependencies: wall footprints → wall solids → room boundaries → floor slabs → door positions → openings, culminating in the final publication.  

**Observed Conditions:**  
- All intermediate outputs (e.g., `wall_solids`, `room_boundaries`, `walls_with_openings`) were generated without failure.  
- The final `publish` action was accepted, validating that all artifacts (`floor_slabs`, `walls_with_openings`, `door_positions`, etc.) met the deliverable requirements.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could alternative calibrations (e.g., `calibrate_east_sheet` or `calibrate_west_sheet`) have been omitted without affecting the final model? The trajectory did not use these tools, but their absence does not rule out their necessity in other contexts.  
- **Ruled-Out:** The `stitch_sheets` or `calibrate_mosaic` tools were not required here, as the `assembled_plan` and `metric_mosaic` were already in the starting stock. This implies these steps are not critical for this specific work order.  

**Alternative Explanations:**  
- The order of `trace_rooms` and `resolve_door_positions` could theoretically be swapped, but the trajectory’s success suggests the current sequence is valid.  
- The use of `weld_endpoints` or `split_intersections` is untested here, as they were not executed, though they might be relevant in other scenarios.  

**Key Rule:**  
The sequence of operations must produce all required outputs (e.g., `floor_slabs`, `walls_with_openings`) before publication, as confirmed by the trajectory’s successful completion.
</trajectory_skill>

<trajectory_skill id="R14">


**Provisional Skill:**  
The trajectory establishes a validated sequence for producing `walls_with_openings` by first extruding walls (`extrude_walls`), tracing rooms (`trace_rooms`), resolving door positions (`resolve_door_positions`), and finally cutting openings (`cut_openings`). This sequence ensures the required output is generated with minimal calls, leveraging intermediate outputs like `wall_solids`, `room_boundaries`, and `door_positions`.  

**Observations:**  
- **Confirmed Rules:**  
  - `extrude_walls` → `wall_solids` (required for `cut_openings`).  
  - `trace_rooms` and `resolve_door_positions` are necessary to define openings in model coordinates.  
  - `cut_openings` directly produces the required output `walls_with_openings` when inputs are available.  
- **Tested Possibility:** The order of `extrude_walls` → `trace_rooms` → `resolve_door_positions` → `cut_openings` is validated as effective.  
- **Untested Possibility:** Alternative tool orders (e.g., using `split_intersections` or `weld_endpoints` before `extrude_walls`) could theoretically achieve the same result but are not ruled out.  
- **Alternative Explanations:** The success of `cut_openings` depends on prior outputs like `wall_solids` and `door_positions`, which are confirmed in the inventory. However, other tools (e.g., `stitch_sheets` or `calibrate_mosaic`) are not required here, as the task focuses on wall modifications, not assembly or calibration.  

**Key Inference:**  
The trajectory confirms that the required output is achieved through the specified steps, but other valid sequences may exist. The current method is efficient and compliant with the rules, but untested alternatives remain possible.
</trajectory_skill>

<trajectory_skill id="R16">


**Provisional Skill:**  
The sequence of processing operations—`build_floor_slabs`, `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, `cut_openings`, and `publish`—is required to generate the `complete_model` deliverable. The trajectory confirms that each step depends on prior outputs (e.g., `wall_solids` enables `cut_openings`), and the final `publish` action succeeds only when all required artifacts (`floor_slabs`, `walls_with_openings`, `door_positions`, etc.) are in the inventory.  

**Observations Establish:**  
- **Confirmed Dependencies:** `extrude_walls` (requires `wall_network`), `resolve_door_positions` (requires `wall_solids`), and `cut_openings` (requires `walls_with_openings`) are executed in order.  
- **Final Acceptance:** The `publish` tool is used only after all artifacts for `complete_model` are confirmed, as evidenced by the `task_success`:true outcome.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `split_intersections` or `stitch_sheets` be skipped if `assembled_plan` is already present? The trajectory does not test this, as `assembled_plan` is in the starting stock.  
- **Ruled-Out:** Missing `resolve_door_positions` would prevent `cut_openings` from producing `walls_with_openings`, which is critical for the final deliverable.  

**Alternative Explanations:**  
- The `metric_mosaic` and `assembled_plan` in the starting stock may have been pre-calibrated, avoiding the need for `calibrate_east_sheet` or `calibrate_west_sheet`.  
- The `wall_network` could have been derived from `split_axes` instead of `wall_axes`, but the trajectory uses `wall_axes` directly.  

**Key Rule:**  
The deliverable requires a fixed sequence of operations to generate all required outputs, with no overlap or substitution allowed without explicit evidence.
</trajectory_skill>