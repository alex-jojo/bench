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

<trajectory_skill id="R10">


**Provisional Skill:** The required output `walls_with_openings` was not generated, as the `cut_openings` tool was never invoked in the trajectory. The available outputs after step 4 include `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`, but `walls_with_openings` is missing.  

**Observations:**  
- The `publish` action failed because `walls_with_openings` was not in the confirmed inventory.  
- The trajectory completed steps like `stitch_sheets`, `calibrate_mosaic`, `extract_wall_axes`, and `split_intersections`, but skipped `cut_openings`, which is the only tool that produces `walls_with_openings`.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** Could `walls_with_openings` be derived from other outputs (e.g., `wall_solids` or `wall_network`) without explicitly using `cut_openings`?  
- **Ruled-Out:** The tools explicitly state that `cut_openings` is the only process that generates `walls_with_openings`, and no alternative paths were explored in the trajectory.  

**Unresolved Case:** The workflow missed the critical step `cut_openings`, which is necessary to fulfill the deliverable. The failure to invoke this tool directly violates the requirement to "cut the scheduled openings in the wall solids."
</trajectory_skill>

<trajectory_skill id="R11">


**Provisional Skill:**  
The sequence of tools `extract_wall_axes`, `split_intersections`, `weld_endpoints`, `trace_rooms`, and `build_floor_slabs` is required to generate `floor_slabs` when `assembled_plan` and `metric_mosaic` are available. This sequence ensures wall axes are extracted, intersections are split, endpoints are welded, rooms are traced, and slabs are built in order to meet the deliverable’s requirements.  

**Observations:**  
- **Confirmed Conditions:**  
  - `assembled_plan` and `metric_mosaic` are in the inventory (starting_stock).  
  - `wall_axes`, `split_axes`, `wall_network`, and `room_boundaries` are generated via the specified tools.  
  - `build_floor_slabs` produces `floor_slabs`, which is the required output.  
  - `publish` is called successfully after all artifacts are confirmed.  

- **Tested Possibility:**  
  The workflow successfully completes the task using the stated tools, confirming that the sequence is valid when `assembled_plan` and `metric_mosaic` are available.  

- **Untested Possibility:**  
  Alternative tools (e.g., `calibrate_east_sheet` or `calibrate_west_sheet`) are not required here, as the task depends on `assembled_plan` rather than individual fragments. This suggests that calibrating fragments may not be necessary in this instance, though it remains untested.  

**Alternative Explanations:**  
- The success of `build_floor_slabs` could depend on `room_boundaries` (from `trace_rooms`) or `wall_network` (from `weld_endpoints`), but the trajectory confirms both are used.  
- The absence of `east_metric` or `west_metric` does not invalidate the workflow, as the task relies on `assembled_plan` rather than individual fragments.  

**Rule:**  
If `assembled_plan` and `metric_mosaic` are available, the sequence `extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` is sufficient to produce `floor_slabs`.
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