<trajectory_skill id="R01">


**Skill:** Resolving door positions requires the wall network and assembled plan to map openings to model coordinates.  

**Supported Rules:**  
- **Wall network availability:** The `weld_endpoints` tool produces `wall_network`, which is a prerequisite for `resolve_door_positions` (step 6).  
- **Assembled plan integration:** The `stitch_sheets` output (`assembled_plan`) is available in the inventory when `resolve_door_positions` is executed (step 6).  
- **Required output validation:** The `resolve_door_positions` tool directly produces `door_positions`, which is the target output for the work order (step 6).  

**Unresolved Cases:**  
- **Alternative pathways:** The trajectory does not test whether `resolve_door_positions` could bypass `wall_network` (e.g., using `wall_axes` or `split_axes` directly).  
- **Resource constraints:** The work order has 12 work units, but the trajectory uses 6 (step 6), leaving 6 unused—no evidence rules out alternative resource allocations.  

**Evidence Cited:**  
- Trajectory ID: `R01` (steps 1–7).  
- Key observations: `wall_network` and `assembled_plan` are in `available_outputs` when `resolve_door_positions` is called (step 6).  
- Final outcome: `door_positions` is published, confirming success.  

**Alternative Explanation:**  
The `resolve_door_positions` tool might rely on `wall_solids` or `wall_footprints` instead of `wall_network`, but the trajectory explicitly uses `weld_endpoints` to generate `wall_network` before calling `resolve_door_positions`, making this pathway the validated sequence.
</trajectory_skill>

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

<trajectory_skill id="R16">


**Provisional Skill:**  
The tool `resolve_door_positions` is the correct method to generate `door_positions` when `split_axes` and `wall_network` are available in the inventory.  

**Observations Establish:**  
- The sequence `split_intersections → weld_endpoints → resolve_door_positions` produces `door_positions` (step 3) and confirms its validity via successful publication (step 4).  
- `split_axes` (from step 1) and `wall_network` (from step 2) are prerequisites for `resolve_door_positions`, as they are included in the available outputs before its execution.  
- The required output `door_positions` is explicitly achieved through this workflow, aligning with the work order’s target.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `calibrate_mosaic` or `stitch_sheets` indirectly contribute to door positioning? The trajectory does not explore this, and no evidence links these tools to `door_positions`.  
- **Ruled Out:** Tools like `build_floor_slabs` or `extrude_walls` do not produce `door_positions` and are irrelevant to this task.  

**Alternative Explanations:**  
- The success of `resolve_door_positions` depends on prior steps (`split_intersections`, `weld_endpoints`) being completed, which are validated in the trajectory.  
- The absence of conflicts (e.g., missing inputs) ensures the workflow’s validity, but no alternative pathways (e.g., skipping `split_intersections`) are tested.  

**Applicability:**  
This skill applies to work orders requiring `door_positions` as the deliverable, provided `split_axes` and `wall_network` are available post-processing.
</trajectory_skill>

<trajectory_skill id="R19">


**Provisional Skill:**  
The trajectory establishes that the `complete_model` requires both `floor_slabs` and `door_positions` to be generated, as their absence led to the rejection of the publication. The steps taken (calibrate sheets, stitch, extract axes, split intersections, weld endpoints) produce `assembled_plan`, `wall_network`, and intermediate axes but fail to include floor slabs or door positions, which are critical for the deliverable.

**Observations:**  
- **Confirmed:** `assembled_plan`, `east_metric`, `source_sheets`, `split_axes`, `wall_axes`, `wall_network`, `west_metric` are available.  
- **Missing:** `floor_slabs` (required for floors) and `door_positions` (required for openings) are not in the final inventory.  

**Untested Possibility vs. Ruled Out:**  
- **Ruled Out:** The `complete_model` is not achievable without `floor_slabs` and `door_positions`, as evidenced by the publication rejection.  
- **Untested:** Whether reordering steps (e.g., `build_floor_slabs` before `stitch_sheets` or `resolve_door_positions` after `weld_endpoints`) could resolve the rejection.  

**Alternative Explanations:**  
- The rejection might also stem from incomplete calibration of the mosaic (`metric_mosaic`) or unresolved intersections in `split_axes`, though these are not explicitly flagged in the observations.  
- The `resolve_door_positions` tool was not used, leaving door openings unlocalized, which could be a root cause.  

**Applicability:**  
The skill applies to workflows where `floor_slabs` and `door_positions` are mandatory outputs for the `complete_model`, requiring explicit generation via `build_floor_slabs` and `resolve_door_positions` before publication.
</trajectory_skill>