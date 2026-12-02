<trajectory_skill id="R01">


**Provisional Skill:**  
Resolving door positions in model coordinates requires prior steps of extracting wall axes, splitting intersections, and welding endpoints to ensure accurate alignment of scheduled openings.  

**Observations:**  
- The trajectory confirms that `resolve_door_positions` (producing `door_positions`) was successfully applied after `split_intersections`, `weld_endpoints`, and `extract_wall_axes` were completed.  
- The final `publish` action succeeded, validating that `door_positions` is in the confirmed inventory.  

**Tested vs. Untested Possibilities:**  
- **Tested:** The sequence of steps (axis extraction → intersection splitting → endpoint welding → door resolution) is necessary for `resolve_door_positions` to generate valid `door_positions`.  
- **Untested:** Alternative methods (e.g., skipping `split_intersections` or using a different tool) could theoretically produce `door_positions`, but the trajectory rules out such possibilities because `resolve_door_positions` is the only tool explicitly designed for this output.  

**Alternative Explanations:**  
- The success of `resolve_door_positions` depends on the prior existence of `wall_axes` and `split_axes`, which are derived from the assembled plan.  
- The single-use nature of processing operations ensures that reversing steps (e.g., reapplying `split_intersections`) would void the candidate, aligning with the trajectory’s irreversible failure rules.  

**Applicability:**  
This skill applies to work orders requiring door position resolution in model coordinates, provided the prerequisite tools (axis extraction, intersection splitting, endpoint welding) are executed in sequence.
</trajectory_skill>

<trajectory_skill id="R05">


**Provisional Skill:**  
To produce `walls_with_openings`, first extrude walls to generate `wall_solids`, then resolve door positions to identify openings, and finally cut the openings in the wall solids. This sequence ensures the required output is achieved through validated processing steps.  

**Observations Establish:**  
- `extrude_walls` (step 1) generates `wall_solids`, a prerequisite for `cut_openings`.  
- `resolve_door_positions` (step 2) identifies openings in model coordinates, enabling precise cutting.  
- `cut_openings` (step 3) successfully produces `walls_with_openings`, the required deliverable.  
- The final `publish` action confirms acceptance of the output, validating the workflow.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could alternative tools (e.g., `split_intersections` or `weld_endpoints`) replace `resolve_door_positions`? The trajectory does not explore this, so it remains unverified.  
- **Ruled-Out:** Reversing the order (e.g., cutting openings before extruding walls) would fail, as `cut_openings` requires `wall_solids` as input. The trajectory’s success hinges on the correct sequence.  

**Alternative Explanations:**  
- `walls_with_openings` might result from other combinations (e.g., `stitch_sheets` + `cut_openings`), but the trajectory’s steps are the minimal valid path.  
- The success of `publish` depends on all required artifacts being in the inventory, which was satisfied by the sequence.  

**Applicability:**  
This skill applies to work orders requiring cutting scheduled openings in walls, provided `wall_solids` and door positions are precomputed. Resolved cases depend on the availability of starting stock and correct tool ordering.
</trajectory_skill>

<trajectory_skill id="R13">


**Provisional Skill:**  
The `cut_openings` tool is required to produce `walls_with_openings` when the required output is explicitly defined as such, provided that `wall_solids` and `door_positions` are already in the inventory.  

**Established Conditions:**  
- The trajectory confirms that `cut_openings` successfully generates `walls_with_openings` (required output) after prior steps (`extrude_walls`, `resolve_door_positions`) have completed.  
- `walls_with_openings` is explicitly listed in the final `available_outputs` after `cut_openings` is applied, validating its correctness in this context.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could another tool (e.g., `split_intersections` or `weld_endpoints`) indirectly produce `walls_with_openings` via alternative pathways? The evidence does not address this.  
- **Ruled-Out:** No other tool in the provided list produces `walls_with_openings` directly. The trajectory’s success depends on `cut_openings` being the sole valid method for this output.  

**Alternative Explanations Preserved:**  
- The sequence of steps (`build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, `cut_openings`) may not be strictly required in all cases, but the trajectory’s success confirms their efficacy here.  
- The `publish` tool’s acceptance of `walls_with_openings` does not exclude other potential outputs, but the task’s target explicitly mandates this result.
</trajectory_skill>

<trajectory_skill id="R18">


**Provisional Skill:**  
The sequence of actions `resolve_door_positions` followed by `cut_openings` is required to generate `walls_with_openings` when `door_positions` are needed to define openings in wall solids.  

**Observations:**  
- The trajectory successfully produced `walls_with_openings` via `cut_openings` after `resolve_door_positions` (step 4).  
- `door_positions` (from step 3) are explicitly required for `cut_openings` to function, as no alternative method for defining openings was used.  
- Starting stock included `wall_axes` and `split_axes`, but these were not used in the final steps, suggesting they are not directly required for this specific deliverable.  

**Tested vs. Untested:**  
- **Ruled out:** Using `split_intersections` or `weld_endpoints` before `cut_openings` would be invalid, as the trajectory did not attempt such steps.  
- **Untested:** Whether `wall_solids` could be directly modified to create openings without `resolve_door_positions` is unverified. The evidence only confirms that `resolve_door_positions` is sufficient, not that it is necessary.  

**Alternative Explanations:**  
- `walls_with_openings` could theoretically be achieved via other tools (e.g., `stitch_sheets`), but the trajectory’s success hinges on the specific sequence of `resolve_door_positions` → `cut_openings`.  
- The use of `extrude_walls` (step 2) to generate `wall_solids` is consistent with the workflow but not critical to the final output, as `walls_with_openings` was achieved independently.  

**Applicability:**  
This skill applies to work orders requiring precise opening definitions in walls, where `door_positions` must be resolved before cutting.
</trajectory_skill>

<trajectory_skill id="R19">


**Provisional Skill:**  
The trajectory establishes that the sequence of `extrude_walls`, `resolve_door_positions`, and `cut_openings` is sufficient to produce the required deliverable (`complete_model`) when starting inventory includes `assembled_plan`, `floor_slabs`, `metric_mosaic`, `room_boundaries`, `split_axes`, `wall_axes`, `wall_footprints`, and `wall_network`.  

**Supported Rules:**  
1. **Extrude walls** (`extrude_walls`) generates `wall_solids`, which are necessary for subsequent operations.  
2. **Resolve door positions** (`resolve_door_positions`) produces `door_positions`, enabling `cut_openings` to create `walls_with_openings`.  
3. **Publish** (`publish`) is valid when all required outputs (`assembled_plan`, `floor_slabs`, `walls_with_openings`, etc.) are confirmed in `available_outputs`.  

**Untested Possibility:**  
The calibration of fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) was not performed, even though `metric_mosaic` is in the starting stock. This suggests that calibrating fragments may not be required if the assembled plan (`assembled_plan`) is already available.  

**Ruled-Out Explanation:**  
The absence of `east_metric` or `west_metric` in `available_outputs` after `extrude_walls` indicates that calibrating individual sheets is unnecessary in this instance, as the assembled plan (`assembled_plan`) and `metric_mosaic` suffice for the deliverable.  

**Alternative Explanation:**  
The success of `publish` could alternatively depend on the presence of `wall_network` and `split_axes` (used in `stitch_sheets`), but the trajectory bypasses these tools, implying they are not required here.
</trajectory_skill>