<trajectory_skill id="R01">


**Provisional Skill:**  
The sequence of calibrating fragments (east/west sheets), stitching them into an assembled plan, extracting wall axes, splitting intersections, welding endpoints into a wall network, tracing room boundaries, and finally building floor slabs is required to produce `floor_slabs` for all enclosed rooms.  

**Observed Conditions:**  
- Calibration of east/west sheets (`east_metric`, `west_metric`) and stitching fragments into `assembled_plan` are prerequisites for wall axis extraction and room tracing.  
- Splitting intersections (`split_axes`) and welding endpoints (`wall_network`) ensure coherent wall geometry for room boundary tracing (`room_boundaries`).  
- `build_floor_slabs` is the final step, confirmed by successful publication (`publication_accepted`) after all intermediate outputs (`floor_slabs`) are generated.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could alternative tools (e.g., `calibrate_mosaic`) replace `stitch_sheets` for assembling fragments? The trajectory uses `stitch_sheets`, but `calibrate_mosaic` (producing `metric_mosaic`) is not invoked, leaving this path unverified.  
- **Ruled-Out:** Reusing `wall_solids` or `walls_with_openings` before `wall_network` would violate rules, as `weld_endpoints` is explicitly required to form a connected wall network.  

**Alternative Explanations:**  
- The order of `split_intersections` before `weld_endpoints` ensures axes are split before merging endpoints, avoiding geometric conflicts.  
- `trace_rooms` depends on `wall_network` and `room_boundaries`, which are derived from earlier steps, confirming no shortcuts exist to bypass these intermediate outputs.  

**Applicability:**  
This skill applies to work orders requiring floor slab generation from fragmented drawings, ensuring all geometric and structural dependencies are resolved before final output.
</trajectory_skill>

<trajectory_skill id="R09">


**Provisional Skill:**  
The trajectory establishes that the sequence of processing operations—`extrude_walls`, `trace_rooms`, `build_floor_slabs`, `resolve_door_positions`, and `cut_openings`—successfully generates the required components (`wall_solids`, `room_boundaries`, `floor_slabs`, `door_positions`, `walls_with_openings`) to fulfill the deliverable `complete_model`. The final `publish` action confirms acceptance, validating that all artifacts are in the confirmed inventory.  

**Observed Conditions:**  
- **Confirmed Outputs:** `assembled_plan`, `east_metric`, `source_sheets`, `split_axes`, `wall_axes`, `wall_footprints`, `wall_network`, `wall_solids`, `west_metric`, and derived outputs (`floor_slabs`, `door_positions`, `walls_with_openings`).  
- **Work Units:** Reduced from 12 to 7 across 6 steps, with no irreversible failures.  
- **Submission:** Successful `publish` after all required artifacts are in the inventory.  

**Tested vs. Untested Possibilities:**  
- **Ruled Out:** No step failed (all operations were `processing_completed`). No missing inputs or invalid actions. The `assembled_plan` in the starting stock suggests prior calibration (e.g., `stitch_sheets` or `calibrate_mosaic`) may have been unnecessary for this instance.  
- **Untested:** The role of `split_intersections` or `weld_endpoints` in refining the wall network is unverified here. The presence of `wall_network` in the starting stock might imply these steps were already resolved, but their absence from the trajectory does not confirm or deny their necessity.  

**Alternative Explanations:**  
- The `assembled_plan` could have been generated via `stitch_sheets` (untested) or pre-existing calibration (e.g., `calibrate_mosaic`).  
- The `wall_network` in the starting stock might have been derived from earlier steps not recorded in this trajectory.  

**Applicability:**  
This skill applies to workflows where sequential processing of walls, rooms, and openings is required, and the starting inventory includes critical components (e.g., `assembled_plan`, `wall_network`). The success of `publish` depends on all artifacts being explicitly confirmed in the inventory, as per the rules.
</trajectory_skill>

<trajectory_skill id="R12">


**Provisional Skill:**  
When `room_boundaries` are available in the inventory, the tool `build_floor_slabs` can be used to generate `floor_slabs` as the required output for the work order.  

**Observations:**  
- The trajectory confirms that `trace_rooms` (producing `room_boundaries`) is executed before `build_floor_slabs`, ensuring the prerequisite for the final step.  
- `build_floor_slabs` is the only tool that directly produces `floor_slabs`, the target output.  
- The sequence of steps (split_intersections → weld_endpoints → trace_rooms → build_floor_slabs) is validated by the successful completion of the work order.  

**Untested Possibility:**  
Could `split_axes` or `wall_network` alone suffice to generate `floor_slabs` without `room_boundaries`? The evidence does not test this scenario, as the trajectory relies on `room_boundaries` for the final step.  

**Evidence-Ruled-Out Possibility:**  
No other tool (e.g., `calibrate_mosaic`, `stitch_sheets`) produces `floor_slabs`, ruling out alternative pathways for the required output.  

**Alternative Explanation:**  
The success of the work order depends on the ordered execution of tools that build upon prior outputs (e.g., `split_intersections` → `weld_endpoints` → `trace_rooms`), but the exact mechanics of how `room_boundaries` translate to `floor_slabs` remain unexplored.
</trajectory_skill>

<trajectory_skill id="R14">


**Provisional Skill:**  
The trajectory demonstrates a sequence of processing steps that generate the required artifacts for the "complete_model" deliverable. The supported rules include:  
- **Order of Operations:** Building wall footprints (`build_wall_footprints`), extruding walls (`extrude_walls`), tracing rooms (`trace_rooms`), and resolving door positions (`resolve_door_positions`) are performed in sequence to establish spatial relationships.  
- **Final Assembly:** The `publish` tool is used only after all required outputs (`floor_slabs`, `walls_with_openings`, `door_positions`, `room_boundaries`, etc.) are confirmed in the inventory.  

**Observations:**  
- The `assembled_plan` (from starting stock) and `split_axes` are reused, indicating that the final model leverages preprocessed fragments.  
- The `cut_openings` step directly modifies `wall_solids` to produce `walls_with_openings`, aligning with the target of "scheduled door openings."  

**Untested Possibility:**  
The order of `trace_rooms` before `extrude_walls` could theoretically affect wall alignment, but the trajectory’s success does not rule out alternative sequences.  

**Evidence-Ruled-Out Cases:**  
- No calibration (`calibrate_mosaic`, `calibrate_east_sheet`, `calibrate_west_sheet`) is performed, as the `assembled_plan` is already in the inventory.  
- Reusing `wall_network` (from starting stock) avoids redundant processing, confirming that preexisting outputs are prioritized.  

**Unresolved Cases:**  
- The role of `split_axes` in defining wall intersections remains unexplored in this instance.  
- The exact integration of `room_boundaries` with `walls_with_openings` is not explicitly documented.  

**Applicability:**  
This skill applies to work orders requiring sequential spatial construction, leveraging preprocessed fragments and validated outputs to minimize redundant processing.
</trajectory_skill>

<trajectory_skill id="R18">


**Provisional Skill:**  
The trajectory establishes that the successful completion of the floor-plan model requires sequential application of specific tools in a defined order: `build_floor_slabs`, `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, `cut_openings`, and final `publish`. This sequence ensures that all required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, `door_positions`) are generated and validated before submission.  

**Observations:**  
- **Confirmed Rules:**  
  1. **Single-Use Processing:** Each tool (e.g., `extrude_walls`) is applied once, with no repeats, as confirmed by the `work_units` decrement and `candidate_voided` status.  
  2. **Dependency Chain:** Outputs from earlier steps (e.g., `wall_solids` from `extrude_walls`) are reused by subsequent tools (e.g., `cut_openings` requires `wall_solids`).  
  3. **Publication Trigger:** `publish` is only called when all required artifacts (`complete_model`) are in the confirmed inventory, as seen in the final step.  

- **Untested Possibility:**  
  Could `calibrate_mosaic` or `stitch_sheets` be used earlier to refine the assembled plan before extruding walls? The trajectory does not include these steps, but their omission does not violate rules, as the final `assembled_plan` is already in the starting stock.  

- **Ruled-Out Possibility:**  
  Reordering `resolve_door_positions` before `extrude_walls` would fail, as `door_positions` depend on `wall_solids` (from `extrude_walls`). The trajectory’s success confirms this dependency.  

**Alternative Explanations:**  
- The absence of `calibrate_east_sheet` or `calibrate_west_sheet` in the trajectory does not invalidate the outcome, as `east_metric` and `west_metric` are already in the starting stock.  
- The `split_axes` and `wall_axes` could have been used earlier to refine wall networks, but their omission does not impact the final deliverable, as `wall_network` is already present.  

**Citation:**  
Trajectory `R18` (instance `FP03`) confirms the validated sequence of steps and resource usage. The final `publish` action validates that all required outputs (`floor_slabs`, `walls_with_openings`, `door_positions`) are present in the confirmed inventory.
</trajectory_skill>