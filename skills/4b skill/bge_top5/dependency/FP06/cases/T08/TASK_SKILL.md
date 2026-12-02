<trajectory_skill id="R02">


**Provisional Skill:**  
The trajectory demonstrates a validated sequence of operations to generate `floor_slabs` by sequentially processing wall axes, intersections, and room boundaries. The skill involves:  
1. **Extracting wall axes** (`extract_wall_axes`) to define structural alignment.  
2. **Splitting intersections** (`split_intersections`) to refine axis connections.  
3. **Welding endpoints** (`weld_endpoints`) to form a coherent wall network.  
4. **Building wall footprints** (`build_wall_footprints`) to establish base geometry.  
5. **Tracing rooms** (`trace_rooms`) to identify enclosed spaces.  
6. **Building floor slabs** (`build_floor_slabs`) as the final output.  

**Observed Conditions:**  
- All steps in the trajectory completed without failure, confirming the validity of the sequence.  
- `floor_slabs` was successfully generated (step 6) and published (step 7).  
- Intermediate outputs (`wall_axes`, `split_axes`, `wall_network`, `room_boundaries`) were confirmed in observations.  

**Tested vs. Untested Possibilities:**  
- **Tested:** The use of `split_intersections` and `weld_endpoints` is validated by the trajectory’s success. Alternative paths (e.g., skipping `split_intersections`) are not explored here.  
- **Untested:** Whether `build_floor_slabs` could bypass earlier steps (e.g., using only `room_boundaries`) remains unconfirmed.  

**Unresolved Cases:**  
- The trajectory assumes `wall_axes` and `split_axes` are sufficient for wall network construction, but alternative methods (e.g., direct `wall_solids` input) are not evaluated.  
- The success of `build_floor_slabs` depends on `room_boundaries`, but the derivation of these boundaries from `trace_rooms` is not explicitly questioned.  

**Applicability:**  
This skill applies to work orders requiring floor slab generation from structural and spatial data, provided the necessary intermediate outputs (`wall_axes`, `room_boundaries`, etc.) are available.
</trajectory_skill>

<trajectory_skill id="R10">


**Provisional Skill:**  
The trajectory demonstrates a process to complete the floor-plan model by resolving door positions, cutting openings in walls, tracing room boundaries, building floor slabs, and publishing the final output.  

**Observations:**  
- **Available Outputs:** After each step, the workflow adds new artifacts (e.g., `door_positions`, `walls_with_openings`, `room_boundaries`, `floor_slabs`) to the inventory, confirming successful execution of tools.  
- **Resource Usage:** Work units and calls decrease predictably, aligning with the single-use processing rules.  
- **Final Submission:** The `publish` tool is invoked successfully, indicating all required artifacts (`complete_model`) are in the inventory.  

**Untested Possibility vs. Evidence:**  
- **Untested:** Could alternative tools (e.g., `calibrate_east_sheet` or `stitch_sheets`) be used to assemble the plan instead of `stitch_sheets`? The trajectory uses `stitch_sheets` (producing `assembled_plan`), but no evidence rules out other calibration steps.  
- **Ruled Out:** The `calibrate_mosaic` tool (producing `metric_mosaic`) is already in the starting stock, so no calibration steps are needed beyond `stitch_sheets`.  

**Alternative Explanations:**  
- The order of `trace_rooms` (step 3) before `cut_openings` (step 2) might be context-dependent, but the trajectory’s success suggests it is valid.  
- The absence of `split_intersections` or `weld_endpoints` in the steps does not invalidate the workflow, as their outputs are not required for the final deliverable.  

**Applicability:**  
This skill applies to workflows requiring door positioning, wall modification, room identification, and final assembly, adhering to single-use processing and resource constraints. Unresolved cases include potential alternative tool sequences or untested calibration steps.
</trajectory_skill>

<trajectory_skill id="R12">


**Provisional Skill:**  
The sequence of steps `weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs` reliably produces the required output `floor_slabs` when the initial inventory includes `assembled_plan`, `metric_mosaic`, `split_axes`, and `wall_axes`.  

**Observed Conditions:**  
- `weld_endpoints` (producing `wall_network`) is executed first, enabling wall network connectivity.  
- `build_wall_footprints` (producing `wall_footprints`) and `trace_rooms` (producing `room_boundaries`) establish geometric foundations for floor slab placement.  
- `build_floor_slabs` directly generates the target output `floor_slabs` after these preparatory steps.  

**Tested vs. Untested Possibilities:**  
- **Ruled Out:** Skipping `weld_endpoints` or `trace_rooms` would void `build_floor_slabs` (as the trajectory’s success depends on these steps).  
- **Untested:** Could `build_floor_slabs` produce valid results without `trace_rooms` (e.g., if room boundaries are inferred differently)? The evidence does not address this.  

**Alternative Explanations:**  
- The order of `build_wall_footprints` and `trace_rooms` could be reversed, though the trajectory’s success suggests their current sequence is valid.  
- `split_axes` or `calibrate_mosaic` might contribute to floor slab accuracy, but their absence in the trajectory does not invalidate the skill.  

**Applicability:**  
This skill applies to work orders requiring floor slabs when the initial inventory includes plan fragments and wall axes, and when preparatory steps (wall network, footprints, room boundaries) are completed.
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