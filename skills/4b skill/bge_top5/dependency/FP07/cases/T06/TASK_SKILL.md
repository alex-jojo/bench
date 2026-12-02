<trajectory_skill id="R03">


**Provisional Skill:**  
The required output `door_positions` is achieved by sequentially executing `split_intersections`, `weld_endpoints`, `build_wall_footprints`, `trace_rooms`, and `resolve_door_positions`, leveraging the starting stock (`assembled_plan`, `east_metric`, `source_sheets`, `wall_axes`, `west_metric`).  

**Observations Establish:**  
- **Confirmed Conditions:**  
  - `split_intersections` (produces `split_axes`) is required before `weld_endpoints` (produces `wall_network`).  
  - `build_wall_footprints` depends on `wall_network` and `wall_axes` (from starting stock).  
  - `trace_rooms` uses `wall_footprints` and `wall_axes` to generate `room_boundaries`.  
  - `resolve_door_positions` requires `room_boundaries` and `wall_axes` to produce the final output `door_positions`.  
  - All steps are single-use, and their outputs are critical for subsequent operations.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Alternative sequences (e.g., `trace_rooms` before `split_intersections`) could theoretically work, but the trajectory confirms the observed order as valid.  
- **Ruled-Out:** Skipping `split_intersections` or `weld_endpoints` would void the `wall_network`, making `build_wall_footprints` impossible.  

**Alternative Explanations:**  
- The starting stock includes `assembled_plan`, which may be used in conjunction with `stitch_sheets` (not executed here) for calibration, but this is not required for `door_positions`.  
- `calibrate_mosaic` (produces `metric_mosaic`) is not used in this trajectory, suggesting it is optional or irrelevant to the current deliverable.  

**Applicability:**  
This skill applies to work orders requiring door positions in model coordinates, where wall axes, footprints, and room boundaries must be explicitly constructed before resolving openings.
</trajectory_skill>

<trajectory_skill id="R07">


**Provisional Skill:**  
The required output `door_positions` must be explicitly generated using the `resolve_door_positions` tool, as no other tool produces this artifact. The trajectory failed because the `publish` action was rejected due to the absence of `door_positions`, which is mandated by the work order's target.  

**Observations:**  
- **Confirmed Outputs:** `assembled_plan`, `east_metric`, `source_sheets`, `split_axes`, `wall_axes`, `west_metric` (from steps 1–4).  
- **Missing Output:** `door_positions` (required for submission).  
- **Publication Rejection:** The `publish` action failed because `door_positions` was not in the confirmed inventory.  

**Untested Possibility:**  
Could `door_positions` be inferred from existing outputs (e.g., `wall_axes` or `split_axes`)? The evidence does not support this; no tool or rule in the trajectory links these artifacts to `door_positions`.  

**Evidence-Ruled-Out Case:**  
The `resolve_door_positions` tool is the only one that produces `door_positions`, and its absence in the trajectory confirms it was not executed. Other tools (e.g., `stitch_sheets`, `extract_wall_axes`) do not generate door-related data.  

**Alternative Explanation:**  
The failure could be due to insufficient inputs for `resolve_door_positions` (e.g., missing wall solids or openings), but the trajectory’s `available_outputs` include `wall_axes` and `split_axes`, which might be prerequisites. However, this remains unverified.  

**Applicability:**  
`resolve_door_positions` must be called after ensuring wall data (e.g., `wall_solids`, `openings`) is available, but this step was omitted in the trajectory.
</trajectory_skill>

<trajectory_skill id="R12">


**Provisional Skill:**  
**Resolving Door Positions** requires the wall axes, split axes, wall network, and room boundaries to locate scheduled openings in model coordinates.  

**Established Conditions:**  
- The trajectory confirms that `resolve_door_positions` was successfully applied (step 6), producing `door_positions` as the required output.  
- The availability of `wall_axes` (step 1), `split_axes` (step 2), `wall_network` (step 3), and `room_boundaries` (step 5) directly enables this tool’s execution.  
- The final `publish` step (step 7) validates that `door_positions` is in the confirmed inventory, satisfying the work order’s target.  

**Ruled-Out Possibility:**  
The door positions could not be determined without the wall network (`wall_network`) or room boundaries (`room_boundaries`), as these were prerequisites for `resolve_door_positions` (steps 3–5).  

**Untested Possibility:**  
It is untested whether `resolve_door_positions` could generate accurate results without the `split_axes` (step 2), which may be necessary for aligning wall intersections.  

**Alternative Explanations:**  
- The `door_positions` output could theoretically be derived from `assembled_plan` or `east_metric`/`west_metric`, but the trajectory explicitly uses `resolve_door_positions` to ensure alignment with the wall network.  
- The success of `publish` (step 7) depends on the full inventory, including `door_positions`, but no evidence rules out alternative methods for generating this output.  

**Trajectory ID:** R12  
**Key Observations:**  
- `wall_axes` and `split_axes` are critical for spatial alignment.  
- `weld_endpoints` (step 3) and `trace_rooms` (step 5) ensure the wall network and room boundaries are consistent.  
- The workflow is linear, with each step enabling the next.
</trajectory_skill>

<trajectory_skill id="R16">


**Provisional Skill:**  
The trajectory establishes that the successful completion of the floor-plan model requires a sequence of operations: `trace_rooms` to define room boundaries, followed by `build_floor_slabs` to generate floor slabs, `resolve_door_positions` to locate door openings, `cut_openings` to modify walls, and finally `publish` to deliver the complete model. The observed outputs confirm that each step’s output is added to the inventory, and the final `publish` succeeds when all required artifacts (e.g., `floor_slabs`, `walls_with_openings`, `door_positions`) are present.  

**Rules Established:**  
- **Order of Operations:** `trace_rooms` must precede `build_floor_slabs` to ensure room boundaries guide floor slab creation.  
- **Dependencies:** `resolve_door_positions` and `cut_openings` depend on prior steps (e.g., `wall_solids` from `extrude_walls`, though untested in this trajectory).  
- **Publish Condition:** `publish` is valid only when all required outputs (e.g., `complete_model`) are in the confirmed inventory.  

**Untested Possibility:**  
Could `split_intersections` or `weld_endpoints` be used to refine wall networks before `cut_openings`? The trajectory does not include these steps, so their applicability remains unverified.  

**Evidence-Ruled-Out Cases:**  
- Repeating completed operations (e.g., `build_floor_slabs` after step 2) would void the candidate, as per the rules.  
- Skipping `trace_rooms` would leave `room_boundaries` missing, invalidating `build_floor_slabs` (though this was not tested in the trajectory).  

**Alternative Explanations:**  
- The success of `publish` could theoretically rely on alternative artifacts (e.g., `assembled_plan` from `stitch_sheets`), but the trajectory’s steps explicitly use `trace_rooms` and `build_floor_slabs` to achieve the target.  
- The order of `resolve_door_positions` and `cut_openings` might be reversed, but the trajectory’s success suggests the current sequence is valid.
</trajectory_skill>

<trajectory_skill id="R20">


**Provisional Skill:**  
The tool `resolve_door_positions` is the correct choice to generate `door_positions` when `wall_network` and `room_boundaries` are available in the inventory. This is supported by the trajectory where `resolve_door_positions` was executed after `weld_endpoints` (producing `wall_network`) and `trace_rooms` (producing `room_boundaries`), directly yielding `door_positions` for submission.  

**Observations:**  
- The sequence of steps confirms that `resolve_door_positions` is applied after prerequisite outputs (`wall_network`, `room_boundaries`) are available.  
- The final `publish` action succeeded, validating that `door_positions` was correctly generated.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `calibrate_mosaic` (producing `metric_mosaic`) indirectly influence door positioning? The trajectory does not explore this, so it remains untested.  
- **Ruled-Out:** Tools like `build_wall_footprints` or `extrude_walls` do not produce `door_positions`, so they are irrelevant to this task.  

**Alternative Explanation:**  
While `resolve_door_positions` is the confirmed method, other tools (e.g., `split_intersections`) might theoretically refine axes for door placement if `split_axes` were critical. However, the trajectory’s success hinges on the direct use of `resolve_door_positions` with available prerequisites.
</trajectory_skill>