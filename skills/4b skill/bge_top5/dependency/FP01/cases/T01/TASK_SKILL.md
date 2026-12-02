<trajectory_skill id="R05">


**Provisional Skill:**  
The sequence of tools `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings` reliably produces `walls_with_openings` when applied in order, given the starting stock includes `assembled_plan`, `split_axes`, `wall_axes`, and `wall_network`.  

**Observed Conditions:**  
- `build_wall_footprints` and `extrude_walls` are prerequisite steps for `cut_openings`, as their outputs (`wall_footprints`, `wall_solids`) are required for wall modeling.  
- `resolve_door_positions` is necessary to locate openings before cutting, as its output (`door_positions`) is a direct input to `cut_openings`.  
- The final `publish` action confirms `walls_with_openings` is in the confirmed inventory, satisfying the work order’s target.  

**Tested vs. Ruled-Out Possibilities:**  
- **Tested:** `cut_openings` is the only tool that produces `walls_with_openings`, ruling out alternatives like `split_intersections` or `weld_endpoints`.  
- **Ruled-Out:** Reusing `wall_solids` without `resolve_door_positions` would fail to account for scheduled openings, as evidenced by the necessity of `door_positions` as an intermediate step.  

**Alternative Explanations:**  
- The starting stock’s `assembled_plan` might have been used in unrecorded steps, but the trajectory’s success confirms the stated tools are sufficient.  
- `calibrate_east_sheet` or `calibrate_west_sheet` are not required here, as `east_metric` and `west_metric` are already in the inventory.  

**Unresolved Case:**  
The role of `split_axes` in the starting stock remains unexplored, as its absence from the final inventory suggests it may not be critical for this specific work order.
</trajectory_skill>

<trajectory_skill id="R06">


**Provisional Skill:**  
The trajectory establishes that calibrating fragments (e.g., `calibrate_west_sheet`, `stitch_sheets`) and extracting wall axes (`extract_wall_axes`) are insufficient to produce the required deliverable (`floor_slabs`). The `build_floor_slabs` tool must be explicitly used to generate the output, as its absence in this instance rules out alternative pathways like stitching or calibrating alone.  

**Supported Rules:**  
- **Calibration and stitching** (e.g., `calibrate_west_sheet`, `stitch_sheets`) produce intermediate outputs (e.g., `west_metric`, `assembled_plan`) but do not fulfill the target output (`floor_slabs`).  
- **Publication rejection** occurs when the required artifact (`floor_slabs`) is missing, even if other outputs are present.  
- **Tool specificity**: `build_floor_slabs` is the only tool that produces `floor_slabs`, and its omission voids the candidate.  

**Un-tested Possibility:**  
Could `trace_rooms` or `extrude_walls` indirectly enable `floor_slabs` via unrecorded dependencies? The evidence does not confirm or deny this, as the trajectory did not include these steps.  

**Alternative Explanations:**  
- The `publish` failure might stem from incomplete workflows (e.g., missing `wall_solids` or `door_positions`) rather than `floor_slabs` absence.  
- The `build_floor_slabs` tool might require additional inputs (e.g., `room_boundaries`) not explicitly used in this instance.  

**Trajectory ID:** R06  
**Observations:**  
- `floor_slabs` not produced.  
- `publish` rejected despite `assembled_plan` and `wall_axes` being available.  
- `build_floor_slabs` never called.
</trajectory_skill>

<trajectory_skill id="R09">


**Provisional Skill:**  
The workflow for constructing a complete floor-plan model involves sequentially building wall footprints, extruding walls, resolving door positions, cutting openings, tracing room boundaries, and finally building floor slabs, culminating in publication.  

**Observations:**  
- **Confirmed Outputs:** All required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) are generated in the specified order, confirming the validity of the sequence.  
- **Resource Usage:** Work units and calls decrease predictably with each step, aligning with single-use processing rules.  
- **Final Submission:** The `publish` tool is invoked only after all required outputs are confirmed in the inventory, adhering to the "submit only when complete" rule.  

**Tested vs. Untested Possibilities:**  
- **Tested:** The order of `trace_rooms` (step 5) before `build_floor_slabs` (step 6) is validated as effective, as it produces the required `room_boundaries` and `floor_slabs` without conflicts.  
- **Untested:** Alternative sequences (e.g., building floor slabs before tracing rooms) are not explored in this trajectory, leaving their validity unconfirmed.  

**Alternative Explanations:**  
- The success of the workflow could depend on the initial availability of `split_axes` and `wall_network` in the starting stock, which are reused without conflict.  
- The calibration of fragments (`east_metric`, `west_metric`) is implicitly handled by the `stitch_sheets` tool (not explicitly used here), though its role is not directly observed in this trajectory.  

**Rules Supported:**  
- Processing steps must be ordered to ensure dependencies (e.g., walls must exist before openings are cut).  
- Publication is permitted only when all required outputs are confirmed in the inventory.  
- Single-use processing prevents redundant operations, as seen in the decrement of work units and remaining calls.  

**Unresolved Cases:**  
- The role of `calibrate_mosaic` (producing `metric_mosaic`) is not explicitly used in this trajectory, leaving its necessity for the final model ambiguous.  
- The interaction between `trace_rooms` and `build_floor_slabs` could theoretically vary depending on the model’s geometry, but this is not tested here.
</trajectory_skill>

<trajectory_skill id="R10">


**Provisional Skill:**  
The trajectory establishes that the successful completion of the floor-plan model (deliverable `complete_model`) relies on the sequence: `extrude_walls → resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs`, followed by `publish`. These steps generate required outputs (`wall_solids`, `door_positions`, `walls_with_openings`, `room_boundaries`, `floor_slabs`) and align with the starting stock (`assembled_plan`, `split_axes`, `wall_axes`, etc.).  

**Observed Rules:**  
1. **Required Outputs:** `publish` is only valid when all artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`) are in the confirmed inventory.  
2. **Single-Use Processing:** Repeating operations (e.g., `extrude_walls` after `wall_solids` is already present) voids the candidate, but the trajectory avoids this.  
3. **Order Flexibility:** Independent operations (e.g., `trace_rooms` and `split_intersections`) can be reordered, as seen in the trajectory’s use of `split_axes` before `trace_rooms`.  

**Untested Possibility:**  
The absence of `calibrate_mosaic` (produces `metric_mosaic`) in the trajectory suggests that mosaic calibration may not be required for this instance, though the starting stock includes `assembled_plan` and calibrated fragments (`east_metric`, `west_metric`). This could imply that the assembled plan already satisfies metric consistency, but this remains unverified.  

**Alternative Explanation:**  
The success of `publish` might depend on the presence of `wall_network` (from `weld_endpoints`), which is in the starting stock. However, the trajectory does not explicitly use `weld_endpoints`, leaving open the possibility that the existing `wall_network` suffices without additional processing. This aligns with the rule that "independent legal operations may be reordered," but the trajectory’s steps are sufficient to meet the target.
</trajectory_skill>

<trajectory_skill id="R11">


**Provisional Skill:**  
The trajectory establishes that calibrating fragments (east/west sheets) and stitching them into an assembled plan is sufficient to generate `assembled_plan` and `source_sheets`, but **cutting openings** in wall solids is **required** to produce the critical output `walls_with_openings` for successful publication.  

**Observed Conditions:**  
- `calibrate_east_sheet` and `calibrate_west_sheet` were executed, producing `east_metric` and `west_metric`.  
- `stitch_sheets` was used to create `assembled_plan`, but `walls_with_openings` was not generated.  
- `publish` failed because `walls_with_openings` was missing from the inventory.  

**Tested Possibility:**  
The evidence rules out the possibility that `assembled_plan` alone satisfies the deliverable. The required output `walls_with_openings` depends on `cut_openings`, which was not performed in this trajectory.  

**Untested Possibility:**  
It is untested whether `trace_rooms` or `extract_wall_axes` could indirectly enable `cut_openings` without explicitly calling the tool. Alternative explanations include missing intermediate steps (e.g., `extrude_walls` before `cut_openings`).  

**Applicability:**  
The skill applies to workflows where `walls_with_openings` is required, necessitating `cut_openings` after `stitch_sheets`. This aligns with the task’s target of "Deliver the walls with all scheduled openings cut."  

**Unresolved Case:**  
The trajectory’s failure to execute `cut_openings` highlights a gap in the workflow, but the exact sequence of tools (e.g., `extrude_walls` → `cut_openings`) remains unverified in this instance.
</trajectory_skill>