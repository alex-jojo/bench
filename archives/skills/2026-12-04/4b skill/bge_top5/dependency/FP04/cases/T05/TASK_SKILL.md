<trajectory_skill id="R05">


**Provisional Skill:**  
The sequence of `trace_rooms`, `resolve_door_positions`, and `cut_openings` is required to generate `walls_with_openings` when the target is to deliver walls with scheduled openings cut.  

**Observations Establish:**  
- `trace_rooms` produces `room_boundaries`, which is used to identify room boundaries.  
- `resolve_door_positions` locates openings in model coordinates, providing input for `cut_openings`.  
- `cut_openings` directly produces `walls_with_openings`, the required output, after resolving door positions.  
- The final `publish` action succeeds only when `walls_with_openings` is in the confirmed inventory.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `walls_with_openings` be generated without `cut_openings` (e.g., via a different tool)?  
- **Ruled-Out:** No tool other than `cut_openings` produces `walls_with_openings` (as per the tools list).  

**Alternative Explanations:**  
- `walls_with_openings` might depend on `wall_solids` (from `extrude_walls`), but this is not explicitly confirmed in the trajectory.  
- The success of `publish` could theoretically depend on other outputs (e.g., `assembled_plan`), but the trajectory confirms `walls_with_openings` is the key artifact.  

**Applicability:**  
This skill applies to work orders requiring `walls_with_openings` as the deliverable, assuming `room_boundaries` and `door_positions` are already resolved.
</trajectory_skill>

<trajectory_skill id="R12">


**Provisional Skill:**  
The trajectory establishes a validated sequence of processing steps to complete the floor-plan model, leveraging tool outputs in a specific order to generate required artifacts (e.g., `wall_footprints`, `wall_solids`, `room_boundaries`, `door_positions`, `walls_with_openings`) and finalize the model via `publish`.  

**Observations Establish:**  
- **Confirmed Applicability:** The tools `build_wall_footprints`, `extrude_walls`, `trace_rooms`, `build_floor_slabs`, `resolve_door_positions`, and `cut_openings` were successfully applied in sequence, producing all required intermediate outputs (`wall_footprints`, `wall_solids`, `room_boundaries`, `floor_slabs`, `door_positions`, `walls_with_openings`).  
- **Final Acceptance:** The `publish` tool was invoked successfully, confirming that all artifacts (`assembled_plan`, `door_positions`, `floor_slabs`, etc.) were present in the inventory, satisfying the deliverable criteria.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Whether alternative tools (e.g., `calibrate_east_sheet` or `calibrate_west_sheet`) could replace calibration steps in the workflow without compromising the final output. The trajectory did not include these tools, so their applicability remains unproven.  
- **Ruled-Out:** The use of `split_intersections` or `weld_endpoints` is unnecessary here, as the existing workflow already generates `split_axes` and `wall_network` outputs, which are sufficient for the deliverable.  

**Alternative Explanations:**  
- The success of the trajectory does not preclude other valid sequences (e.g., reordering `trace_rooms` and `build_floor_slabs`).  
- The absence of calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`) does not invalidate the outcome, as the `assembled_plan` and `metric_mosaic` were already in the starting stock.  

**Rule:**  
The validated workflow ensures that all required artifacts are generated through a specific sequence of tool applications, but alternative paths may exist if other tools or orders are legally permissible.
</trajectory_skill>

<trajectory_skill id="R14">


**Provisional Skill:**  
To generate `walls_with_openings`, first extrude walls (`extrude_walls`) to create `wall_solids`, then trace rooms (`trace_rooms`) to identify room boundaries, resolve door positions (`resolve_door_positions`) to locate openings, and finally cut openings (`cut_openings`) to produce the required output.  

**Observations Establish:**  
- The sequence of steps (`extrude_walls → trace_rooms → resolve_door_positions → cut_openings`) successfully produces `walls_with_openings` (step 4) with no irreversible failures.  
- `cut_openings` is the only tool that directly produces `walls_with_openings`, confirming its necessity in this workflow.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could alternative tools (e.g., `split_intersections` or `weld_endpoints`) indirectly enable `cut_openings` without explicitly resolving door positions?  
- **Ruled Out:** The tools list confirms `cut_openings` is the sole producer of `walls_with_openings`, eliminating other pathways.  

**Alternative Explanations:**  
- The success of `cut_openings` depends on prior steps (e.g., `wall_solids` and `door_positions`), but no evidence rules out hypothetical dependencies on untested tools like `stitch_sheets` or `calibrate_mosaic`.  
- The workflow assumes `trace_rooms` and `resolve_door_positions` are redundant, but their inclusion may be required for compatibility with the model’s coordinate system.  

**Applicability:**  
This skill applies to work orders requiring `walls_with_openings` as the deliverable, provided `wall_solids` and `door_positions` are already available.
</trajectory_skill>

<trajectory_skill id="R19">


**Provisional Skill:**  
The sequence of steps `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings` is required to generate `walls_with_openings` as the deliverable.  

**Observations Establish:**  
- The trajectory confirms that `cut_openings` (step 4) produces `walls_with_openings` when preceded by `extrude_walls` (step 2), `resolve_door_positions` (step 3), and `build_wall_footprints` (step 1).  
- The final `publish` action succeeds only after `walls_with_openings` is in the inventory, validating its correctness for the deliverable.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `split_intersections` or `weld_endpoints` indirectly enable `cut_openings` without resolving door positions? The evidence does not address this.  
- **Ruled-Out:** No other tool (e.g., `calibrate_east_sheet`, `stitch_sheets`) produces `walls_with_openings`. The required output is uniquely generated by `cut_openings` when its inputs are satisfied.  

**Alternative Explanations Preserved:**  
- The success of `cut_openings` might depend on unobserved factors (e.g., hidden dependencies in `wall_solids` or `split_axes` not explicitly logged).  
- The order of `resolve_door_positions` before `cut_openings` could be a design choice, not a strict rule, though the trajectory confirms it works.  

**Applicability:**  
This skill applies to work orders requiring `walls_with_openings` as a deliverable, assuming the starting stock includes `wall_network`, `split_axes`, and `room_boundaries` (as in this instance).
</trajectory_skill>

<trajectory_skill id="R20">


**Provisional Skill:**  
The sequence of actions `extrude_walls`, `resolve_door_positions`, and `cut_openings` reliably produces the required output `walls_with_openings` when executed in order, given the starting inventory includes `wall_axes`, `wall_network`, and `room_boundaries`.  

**Observations Establish:**  
- **Confirmed Applicability:** `cut_openings` directly generates `walls_with_openings` (step 3) when `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) are available.  
- **Resource Usage:** Each step consumes one work unit, with remaining calls and work units tracked accurately.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Ruled Out:** Alternative tools (e.g., `split_intersections` or `stitch_sheets`) cannot produce `walls_with_openings` directly, as no such output is generated in the trajectory.  
- **Untested:** Whether `resolve_door_positions` is strictly necessary for `cut_openings` to function (e.g., if openings could be cut without resolving door positions). The trajectory assumes dependency, but this remains unproven.  

**Alternative Explanations:**  
- `walls_with_openings` might be derived from `wall_solids` and `split_axes` without `door_positions`, though the trajectory does not test this.  
- The success of `publish` depends on the presence of `walls_with_openings`, but no other outputs are required for acceptance.  

**Key Rule:**  
`cut_openings` produces `walls_with_openings` only when `wall_solids` and `door_positions` are available, aligning with the workflow in this instance.
</trajectory_skill>