<trajectory_skill id="R09">


**Provisional Skill:**  
The trajectory establishes that **cut_openings** is a required step to generate **walls_with_openings**, which is necessary for completing the model with scheduled door openings. The evidence rules out the possibility of achieving the target deliverable without this step, as the final `publish` action was rejected, likely due to missing `walls_with_openings`.  

**Observed Conditions:**  
- **Confirmed Outputs:** `assembled_plan`, `door_positions`, `floor_slabs`, `metric_mosaic`, `room_boundaries`, `split_axes`, `wall_axes`, `wall_footprints`, `wall_network`.  
- **Missing Output:** `walls_with_openings` (required for integrating door openings into walls).  
- **Untested Possibility:** Could `door_positions` alone suffice to validate door openings without modifying walls?  
- **Ruled Out:** The absence of `cut_openings` (and thus `walls_with_openings`) directly contradicts the target of "deliver the room floors and walls with all scheduled door openings."  

**Alternative Explanations:**  
- The rejection could also stem from incomplete validation of `room_boundaries` or `wall_network`, but the trajectory explicitly includes `room_boundaries` and `wall_network` in available outputs.  
- The `metric_mosaic` and `assembled_plan` may already incorporate door positions, but the missing `walls_with_openings` suggests a disconnect between door placements and wall structures.  

**Applicability:**  
This skill applies to workflows where door openings must be physically integrated into wall solids (`walls_with_openings`) for model completeness, as seen in the rejection of the final submission.
</trajectory_skill>

<trajectory_skill id="R11">


**Provisional Skill:**  
**Sequence of Wall Preparation and Opening Cutting**  
The trajectory establishes that the required output `walls_with_openings` is achieved through a specific sequence of operations:  
1. **`split_intersections`** (produces `split_axes`)  
2. **`weld_endpoints`** (produces `wall_network`)  
3. **`build_wall_footprints`** (produces `wall_footprints`)  
4. **`extrude_walls`** (produces `wall_solids`)  
5. **`resolve_door_positions`** (produces `door_positions`)  
6. **`cut_openings`** (produces `walls_with_openings`).  

**Observations Establish:**  
- The required output `walls_with_openings` is confirmed in the final step (step 6).  
- All intermediate outputs (`split_axes`, `wall_network`, `wall_footprints`, `wall_solids`, `door_positions`) are generated in the correct order.  
- The `cut_openings` tool is the only one that directly produces the target output, validated by the successful publication (step 7).  

**Tested vs. Untested Possibilities:**  
- **Tested:** The sequence of steps above is valid and effective, as it leads to the required output without irreversible failures.  
- **Untested:** Alternative sequences (e.g., omitting `split_intersections` or using a different tool for door positioning) are not ruled out. The evidence does not confirm or deny whether other tool orders could also achieve `walls_with_openings`.  

**Unresolved Cases:**  
- The role of `assembled_plan` and `metric_mosaic` in the workflow is not explicitly tied to the final output, leaving open alternative explanations for their inclusion in the inventory.  
- The use of `resolve_door_positions` could theoretically be replaced by another method (e.g., manual adjustment), but this is unverified.  

**Trajectory ID:** R11  
**Key Rule:** The required output `walls_with_openings` is only produced by `cut_openings` when preceded by the full chain of preparatory steps.
</trajectory_skill>

<trajectory_skill id="R14">


**Provisional Skill:**  
The trajectory R14 demonstrates a validated sequence for constructing a complete floor-plan model, leveraging existing outputs and sequential processing. Key supported rules include:  
- **Wall Network Foundation:** `weld_endpoints` is first applied to create `wall_network`, enabling subsequent wall-related operations (e.g., `build_wall_footprints`, `extrude_walls`).  
- **Door Positioning:** `resolve_door_positions` is used to map openings to model coordinates before `cut_openings`, ensuring alignment with wall solids.  
- **Room Boundaries:** `trace_rooms` is applied after wall construction to define room boundaries, which are then integrated with floor slabs (`build_floor_slabs`).  
- **Final Assembly:** `publish` is triggered only after all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are confirmed in the inventory.  

**Untested Possibilities:**  
- **Calibration Omission:** The trajectory does not use `calibrate_east_sheet`, `calibrate_west_sheet`, or `calibrate_mosaic`, despite their potential to refine fragment alignment. This suggests these steps may be optional in this instance but could be required in others.  
- **Alternative Splitting:** `split_intersections` (to split axes) was not used, as `split_axes` from the starting stock sufficed. This rules out the necessity of splitting axes in this case but does not preclude its use in scenarios requiring explicit axis splitting.  

**Alternative Explanations:**  
- The absence of calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`) may reflect pre-existing alignment in the `assembled_plan` or `metric_mosaic`, which were already in the starting stock.  
- The success of `publish` without `split_intersections` indicates that `split_axes` from the inventory may have been sufficient for the task, though this is not universally applicable.  

**Applicability:**  
The validated steps (welding, wall construction, door resolution, room tracing, floor slabs) are applicable when the starting inventory includes `split_axes`, `wall_axes`, and `assembled_plan`. However, calibration and axis-splitting tools may be context-dependent.
</trajectory_skill>

<trajectory_skill id="R16">


**Provisional Skill:**  
The successful completion of the floor-plan model requires a sequence of processing steps: `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs`, followed by `publish`. This sequence ensures that wall solids, door positions, and room boundaries are established before finalizing the model.  

**Observations:**  
- **Confirmed Applicability:**  
  - `extrude_walls` (produces `wall_solids`) was applied first, aligning with the starting stock’s `wall_axes` and `wall_footprints`.  
  - `resolve_door_positions` (produces `door_positions`) correctly locates openings in model coordinates.  
  - `cut_openings` (produces `walls_with_openings`) modifies wall solids to include door placements.  
  - `trace_rooms` (produces `room_boundaries`) identifies enclosed spaces, validated by the presence of `room_boundaries` in the final inventory.  
  - `build_floor_slabs` (produces `floor_slabs`) completes the floor model, integrating with existing `assembled_plan` and `metric_mosaic`.  
  - `publish` was executed successfully after all artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) were confirmed.  

- **Untested Possibilities:**  
  - The use of `calibrate_east_sheet` or `calibrate_west_sheet` (to produce `east_metric` or `west_metric`) is untested here. The starting stock already includes `assembled_plan` and `metric_mosaic`, suggesting calibration may not be required for this instance.  
  - Alternative orders (e.g., `split_intersections` before `extrude_walls`) are not ruled out but were not executed in this trajectory.  

**Unresolved Cases:**  
- The necessity of `calibrate_east_sheet`/`calibrate_west_sheet` depends on whether the starting stock’s `metric_mosaic` fully satisfies the calibration requirements.  
- The sequence of `split_intersections` (produces `split_axes`) and `weld_endpoints` (produces `wall_network`) was not explicitly tested, though `split_axes` was present in the inventory.  

**Key Rule:**  
The deliverable `complete_model` is validated when `floor_slabs`, `walls_with_openings`, and `room_boundaries` are confirmed in the inventory, aligning with the required outputs specified in the work order.
</trajectory_skill>

<trajectory_skill id="R20">


**Provisional Skill:**  
The sequence of processing steps—`build_wall_footprints`, `extrude_walls`, `cut_openings`, `trace_rooms`, `build_floor_slabs`—is sufficient to generate the `complete_model` deliverable when starting with `assembled_plan`, `door_positions`, and `metric_mosaic`.  

**Observations:**  
- **Confirmed Conditions:** All steps in the trajectory completed without failure, and the final `publish` action succeeded, indicating the `complete_model` (including `floor_slabs`, `wall_solids`, `walls_with_openings`, and `room_boundaries`) met the target.  
- **Tested Possibility:** The order of `trace_rooms` (step 4) and `build_floor_slabs` (step 5) is validated as effective, as their combined outputs (`room_boundaries` and `floor_slabs`) are part of the final deliverable.  
- **Untested Possibility:** Whether alternative tools (e.g., `split_intersections` or `weld_endpoints`) could replace some steps without affecting the final outcome remains unexplored.  
- **Alternative Explanation:** The success of `publish` could depend on the presence of `assembled_plan` and `door_positions` in the starting stock, which are not modified during the trajectory.  

**Applicability:**  
This skill applies to work orders where the deliverable requires integrating wall footprints, room boundaries, and floor slabs into a unified model, starting with pre-existing fragments (`assembled_plan`, `metric_mosaic`). Resolved door positions (`door_positions`) are critical for aligning openings.  

**Unresolved Case:**  
The role of `split_axes` or `wall_axes` in the final model’s accuracy is not explicitly confirmed, as these outputs were not directly used in the trajectory’s steps.
</trajectory_skill>