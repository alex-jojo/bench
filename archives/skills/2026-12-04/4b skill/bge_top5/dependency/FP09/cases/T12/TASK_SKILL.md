<trajectory_skill id="R02">


**Provisional Skill:**  
The sequence of calibrating fragments (east/west), stitching sheets, extracting/splitting wall axes, welding endpoints, tracing rooms, and building floor slabs is required to produce `floor_slabs` for all enclosed rooms.  

**Established Conditions:**  
- `floor_slabs` (target output) is confirmed in `available_outputs` after step 7.  
- All intermediate steps (e.g., `assembled_plan`, `wall_network`, `room_boundaries`) are validated as part of the workflow.  
- The `build_floor_slabs` tool is applied only after wall and room data are fully processed, ensuring dependencies are met.  

**Tested vs. Untested Possibilities:**  
- **Tested:** The workflow explicitly includes calibrating fragments, stitching, axis processing, and room tracing before floor slab generation. No alternative paths (e.g., skipping `stitch_sheets` or `trace_rooms`) are shown.  
- **Untested:** A direct `build_floor_slabs` without prior wall/room processing could theoretically fail, but this scenario is not explored in the trajectory.  

**Alternative Explanations:**  
- The success of `floor_slabs` might depend on the specific alignment of `assembled_plan` and `room_boundaries`, which are not independently verified here.  
- The `build_floor_slabs` tool’s output could rely on implicit assumptions about room geometry not explicitly documented in the trajectory.  

**Key Rule:**  
`floor_slabs` are only valid when `assembled_plan`, `wall_network`, and `room_boundaries` are confirmed in `available_outputs`.
</trajectory_skill>

<trajectory_skill id="R11">


**Provisional Skill:**  
The sequence of operations `stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` reliably generates the required output `floor_slabs` when the assembled plan (`assembled_plan`) and wall axes (`wall_axes`) are available. This pathway is validated by the successful publication of the deliverable in trajectory `R11`, confirming that `floor_slabs` were produced without voiding the candidate.  

**Observations Establish:**  
- The required output `floor_slabs` is explicitly produced in step 6 of the trajectory.  
- The work order ends with `publication_accepted`, indicating all artifacts (including `floor_slabs`) are confirmed in the inventory.  
- The `assembled_plan` (from `stitch_sheets`) and `wall_axes` (from `extract_wall_axes`) are critical prerequisites for `build_floor_slabs`.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `floor_slabs` be generated via an alternate tool (e.g., `calibrate_mosaic`) without relying on `trace_rooms`? The trajectory does not explore this, so it remains unverified.  
- **Ruled Out:** Reusing previously completed operations (e.g., `extrude_walls` or `cut_openings`) is invalid here, as these outputs are not required for `floor_slabs` and would void the candidate if attempted.  

**Alternative Explanations:**  
- The success of `build_floor_slabs` might depend on the `room_boundaries` (from `trace_rooms`) being correctly inferred, though this is not explicitly confirmed in observations.  
- The `assembled_plan` could have been derived from `stitch_sheets` without `split_intersections`, but the trajectory’s success suggests both are redundant in this case.
</trajectory_skill>

<trajectory_skill id="R16">


**Provisional Skill:**  
The trajectory establishes that the sequence of processing operations (weld_endpoints → resolve_door_positions → trace_rooms → build_floor_slabs → build_wall_footprints → extrude_walls → cut_openings → publish) is necessary to produce the `complete_model` deliverable. The final `publish` action confirms that all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `wall_network`, etc.) are in the inventory, satisfying the work order's target.  

**Observed Rules:**  
1. **Sequential Dependency:** `weld_endpoints` (producing `wall_network`) must precede `resolve_door_positions` (needing `wall_network` for door positioning).  
2. **Required Outputs:** `assembled_plan` (from starting_stock) and `split_axes`, `wall_axes` (from starting_stock) are reused to enable subsequent steps.  
3. **Final Validation:** `publish` is only triggered when all artifacts (e.g., `floor_slabs`, `walls_with_openings`) are confirmed in `available_outputs`.  

**Untested Possibility:**  
Could `calibrate_mosaic` (producing `metric_mosaic`) be used instead of `stitch_sheets` (producing `assembled_plan`) to achieve the final deliverable? The trajectory uses `assembled_plan` from starting_stock, but the evidence does not rule out alternative calibration workflows.  

**Ruled Out:**  
The need to calibrate the mosaic (`calibrate_mosaic`) is unnecessary here, as `assembled_plan` is already available in the starting_stock, eliminating the requirement to register fragments via `stitch_sheets`.  

**Alternative Explanations:**  
- The order of `trace_rooms` and `build_floor_slabs` could theoretically be reversed, but the trajectory’s success implies the current sequence is valid.  
- `cut_openings` depends on `wall_solids` (from `extrude_walls`), which is explicitly produced in the trajectory.
</trajectory_skill>

<trajectory_skill id="R18">


**Provisional Skill:**  
The work order successfully completes the floor-plan model by sequentially executing `build_floor_slabs`, `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings`, followed by `publish`. The trajectory confirms that all required outputs (`floor_slabs`, `wall_solids`, `door_positions`, `walls_with_openings`, and `assembled_plan`) are present in the inventory at the time of submission, satisfying the deliverable criteria.

**Observed Conditions:**  
- **Confirmed Operations:** All steps in the sequence were completed without failure, with no irreversible voids.  
- **Resource Usage:** 7 work units consumed, leaving 5 remaining.  
- **Final State:** `publish` was accepted, indicating all artifacts for the `complete_model` are confirmed.  

**Tested vs. Untested Possibilities:**  
- **Rules Out:** Missing steps (e.g., `calibrate_mosaic` or `stitch_sheets`) are unnecessary here, as the `assembled_plan` is already in starting_stock.  
- **Untested:** The correctness of door positions (`door_positions`) relative to the final model is not independently verified; the success of `publish` assumes their validity.  

**Alternative Explanations:**  
- The `assembled_plan` in starting_stock might have been precomputed, bypassing `stitch_sheets`.  
- The `split_axes` and `wall_axes` could have been used to infer wall network connections, though `weld_endpoints` was not executed.  

**Applicability:**  
This sequence works for this instance but may vary if starting_stock differs or if calibration steps (e.g., `calibrate_mosaic`) are required.
</trajectory_skill>

<trajectory_skill id="R20">


**Provisional Skill:**  
The sequence of `weld_endpoints`, `trace_rooms`, and `build_floor_slabs` is required to generate `floor_slabs` when `room_boundaries` and `wall_network` are available.  

**Observations Establish:**  
- `weld_endpoints` creates `wall_network`, which is necessary for `trace_rooms` to produce `room_boundaries`.  
- `build_floor_slabs` depends on `room_boundaries` (from `trace_rooms`) and `wall_network` (from `weld_endpoints`) to generate `floor_slabs`.  
- The `publish` tool succeeds only after `floor_slabs` is confirmed in `available_outputs`.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `floor_slabs` be generated directly from `wall_axes` (available in starting_stock) without `trace_rooms` or `weld_endpoints`?  
- **Ruled-Out:** The trajectory explicitly uses `weld_endpoints` and `trace_rooms` to produce `wall_network` and `room_boundaries`, which are prerequisites for `build_floor_slabs` (as confirmed by the successful `publish` step).  

**Alternative Explanations:**  
- `split_axes` or `calibrate_mosaic` might be redundant in this instance, but their absence does not invalidate the skill.  
- `assembled_plan` and `east_metric`/`west_metric` are unused but do not interfere with the confirmed workflow.
</trajectory_skill>