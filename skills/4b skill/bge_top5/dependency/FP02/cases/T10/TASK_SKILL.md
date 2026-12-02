<trajectory_skill id="R01">


**Provisional Skill:**  
**`resolve_door_positions`** is used to generate `door_positions` when the required output is explicitly defined as `door_positions`, and the necessary inputs (e.g., `wall_axes`, `split_axes`, `wall_network`) are already derived from prior steps.  

**Observations:**  
- The trajectory confirms that `resolve_door_positions` was applied in step 5, producing `door_positions` (available in the final inventory).  
- The required output (`door_positions`) is directly tied to this tool, as no other tool in the provided list produces it.  
- The success of the task (`task_success`: `true`) depends on this step, as `publish` is only called after `door_positions` is confirmed.  

**Untested Possibility:**  
Could `door_positions` be derived from `assembled_plan` or `source_sheets` without using `resolve_door_positions`? The trajectory does not test this, as the tool is the only one explicitly designed for this purpose.  

**Evidence-Ruled-Out Possibility:**  
No other tool produces `door_positions`, so alternative paths (e.g., using `calibrate_mosaic` or `stitch_sheets`) are invalid for this specific deliverable.  

**Alternative Explanation:**  
The sequence of tools (`split_intersections`, `weld_endpoints`, `extract_wall_axes`) ensures `wall_network` and `wall_axes` are available, enabling `resolve_door_positions` to function. Without these intermediate steps, the tool would lack required inputs.
</trajectory_skill>

<trajectory_skill id="R06">


**Skill:**  
The required output `walls_with_openings` is achieved by sequentially applying `split_intersections`, `weld_endpoints`, `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings` in that order. The trajectory confirms that these steps, when executed with the starting inventory (`assembled_plan`, `metric_mosaic`, `source_sheets`, `wall_axes`), produce the final output without voiding candidates.  

**Supported Rules:**  
1. **Order Dependency:** `cut_openings` (producing `walls_with_openings`) is only valid after `resolve_door_positions` (providing door coordinates) and `extrude_walls` (generating wall solids).  
2. **Single-Use Processing:** Repeating completed tools (e.g., `split_intersections`) voids the candidate, as seen in the trajectory’s successful completion without retries.  
3. **Inventory Reuse:** Starting outputs (`assembled_plan`, `wall_axes`) are reused across steps, aligning with the rule that intermediate outputs are available for reuse.  

**Untested Possibility:**  
Could `split_intersections` or `weld_endpoints` be omitted if `wall_axes` already contain sufficient structural data? The trajectory rules out this alternative, as `walls_with_openings` requires explicit axis splitting and endpoint welding.  

**Unresolved Case:**  
The role of `metric_mosaic` in the starting inventory is unexplored. While it is used in calibration steps (e.g., `calibrate_mosaic`), its direct impact on `walls_with_openings` is not explicitly tied to the observed steps.
</trajectory_skill>

<trajectory_skill id="R09">


**Provisional Skill:**  
The trajectory establishes a sequence of processing steps that successfully generate the required deliverable (`complete_model`) by:  
1. **Extruding walls** (`extrude_walls`) to produce `wall_solids`.  
2. **Resolving door positions** (`resolve_door_positions`) to generate `door_positions`.  
3. **Cutting openings** (`cut_openings`) to create `walls_with_openings`.  
4. **Tracing rooms** (`trace_rooms`) to identify `room_boundaries`.  
5. **Building floor slabs** (`build_floor_slabs`) to add `floor_slabs`.  
6. **Publishing** (`publish`) to finalize the deliverable.  

**Observed Conditions:**  
- All steps were executed without failure (`processing_completed` status).  
- The final `complete_model` includes `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `door_positions`, aligning with the target deliverable.  
- Starting_stock (`assembled_plan`, `split_axes`, etc.) was reused, confirming no missing inputs.  

**Tested vs. Untested Possibilities:**  
- **Tested:** The sequence of steps (extrude → resolve → cut → trace → build → publish) is valid, as it produces all required outputs and ends with successful publication.  
- **Untested:** Alternative workflows (e.g., calibrating fragments via `calibrate_east_sheet`/`calibrate_west_sheet` before stitching) are not ruled out, though they are unnecessary here due to pre-existing `assembled_plan` in starting_stock.  

**Alternative Explanations:**  
- The success of `publish` depends on the presence of all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `door_positions`), which are confirmed in the final inventory.  
- The absence of calibration steps (`calibrate_mosaic`, etc.) does not invalidate the outcome, as the `assembled_plan` already satisfies the deliverable’s requirements.  

**Unresolved Cases:**  
- Whether `split_axes` or `wall_network` could replace some steps in alternative workflows remains unexplored.  
- The role of `metric_mosaic` in the final deliverable is not explicitly tied to the observed outcomes.
</trajectory_skill>

<trajectory_skill id="R12">


**Provisional Skill:**  
The sequence of operations `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, `cut_openings`, `trace_rooms`, and `build_floor_slabs` produces the required `complete_model` when applied in order, given the starting stock includes `assembled_plan`, `metric_mosaic`, and `split_axes`.  

**Observations Establish:**  
- All steps in the trajectory were successfully executed (`processing_completed` status).  
- The final `publish` action was accepted, confirming the presence of all required outputs (`door_positions`, `walls_with_openings`, `floor_slabs`, `room_boundaries`, etc.) in the inventory.  
- The `assembled_plan` and `metric_mosaic` from the starting stock were reused without requiring calibration of individual sheets (`calibrate_east_sheet`, `calibrate_west_sheet`).  

**Untested Possibility vs. Ruled Out:**  
- **Untested:** Using `calibrate_east_sheet` or `calibrate_west_sheet` to refine the `assembled_plan` (though the trajectory did not use them).  
- **Ruled Out:** Repeating completed operations (e.g., `extrude_walls` or `build_floor_slabs`) would void the candidate, as per the rules.  

**Alternative Explanations:**  
- The `split_axes` and `wall_axes` could have been used earlier to refine wall networks, but the trajectory relied on `weld_endpoints` and `trace_rooms` to achieve the final model.  
- The `door_positions` were resolved via `resolve_door_positions`, but alternative tools like `extract_wall_axes` might also identify openings if axes were explicitly aligned.  

**Applicability:**  
This skill applies to work orders where the `assembled_plan` and `metric_mosaic` are pre-existing, and the goal is to assemble walls, floors, and door openings via sequential processing. Unresolved cases include whether calibration tools are strictly unnecessary or if alternative axis-based methods could achieve the same result.
</trajectory_skill>

<trajectory_skill id="R17">


**Provisional Skill:**  
The sequence of operations `build_wall_footprints`, `extrude_walls`, `cut_openings`, `trace_rooms`, `build_floor_slabs`, and `publish` is sufficient to complete the floor-plan model when the starting stock includes `assembled_plan`, `door_positions`, and `metric_mosaic`.  

**Observed Conditions:**  
- All steps in the trajectory were executed without failure, confirming the validity of the sequence.  
- The final `publish` action succeeded, indicating all required artifacts (`floor_slabs`, `wall_solids`, `walls_with_openings`, `room_boundaries`) were present in the inventory.  
- The starting stock included `assembled_plan` and `metric_mosaic`, which may bypass the need for `stitch_sheets` or `calibrate_mosaic`.  

**Tested vs. Untested Possibilities:**  
- **Ruled Out:** Calibration of individual sheets (`calibrate_east_sheet`, `calibrate_west_sheet`) or the mosaic (`calibrate_mosaic`) is unnecessary because `assembled_plan` and `metric_mosaic` are already in the starting stock.  
- **Untested:** Whether `split_intersections` or `resolve_door_positions` are required. The trajectory omitted these tools, but `door_positions` is already present in the starting stock, suggesting they may not be needed.  

**Alternative Explanations:**  
- The presence of `assembled_plan` in the starting stock might imply that `stitch_sheets` was already completed, but this is not explicitly confirmed in the trajectory.  
- The use of `trace_rooms` and `build_floor_slabs` could be alternative paths to achieving `room_boundaries` and `floor_slabs`, but the trajectory’s steps are sufficient to meet the target.  

**Applicability:**  
This skill applies to instances where starting stock includes pre-processed artifacts (e.g., `assembled_plan`, `door_positions`) and the required deliverable can be completed via a standardized sequence of wall and floor operations.
</trajectory_skill>