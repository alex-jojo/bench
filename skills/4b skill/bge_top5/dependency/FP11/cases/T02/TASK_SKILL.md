<trajectory_skill id="R03">


**Provisional Skill:**  
The sequence of processing operations `calibrate_east_sheet`, `stitch_sheets`, `extract_wall_axes`, `split_intersections`, `weld_endpoints`, and `trace_rooms` establishes that resolving door positions (`resolve_door_positions`) is valid when wall axes and structural elements are properly configured. The successful completion of these steps (with no irreversible failures) confirms that `resolve_door_positions` produces the required output `door_positions` under the recorded conditions.  

**Observed Conditions:**  
- All prior steps (calibration, stitching, axis extraction, splitting, welding, and room tracing) were completed without failure, ensuring the structural and spatial data required for door positioning is available.  
- The final `publish` action was accepted, confirming `door_positions` was in the confirmed inventory.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could door positions be resolved without explicitly extracting wall axes (`extract_wall_axes`) or splitting intersections (`split_intersections`)? The trajectory assumes these steps are necessary, but their absence would not have been tested here.  
- **Ruled-Out:** Repeating completed operations (e.g., `calibrate_east_sheet` after `stitch_sheets`) is voided, as the inventory already includes `east_metric` and `assembled_plan` from earlier steps.  

**Alternative Explanations:**  
- The success of `resolve_door_positions` could depend on the specific alignment of wall_network and room_boundaries, which were generated via prior steps.  
- The final `publish` action’s acceptance relies on the presence of `door_positions` in the inventory, but no evidence rules out alternative methods for generating it (e.g., direct model coordinate input).
</trajectory_skill>

<trajectory_skill id="R10">


**Provisional Skill:**  
The trajectory confirms that the sequence of processing operations—`build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, `cut_openings`, and `publish`—successfully generates the required deliverable (`complete_model`) by leveraging existing outputs (e.g., `assembled_plan`, `wall_network`) and reusing intermediate artifacts (e.g., `wall_solids`, `walls_with_openings`).  

**Supported Rules:**  
1. **Order of Operations:** The steps must be executed in the specified order to ensure dependencies (e.g., wall footprints → wall solids → door positions → openings) are met.  
2. **Reuse of Inputs:** Starting outputs (e.g., `assembled_plan`, `wall_network`) are critical for downstream processing (e.g., `cut_openings`).  
3. **Final Submission:** `publish` is only valid when all required artifacts (`door_positions`, `walls_with_openings`, `assembled_plan`) are confirmed in the inventory.  

**Untested Possibility:**  
Could `stitch_sheets` or `calibrate_mosaic` replace `build_wall_footprints` or `extrude_walls` in some cases? The trajectory does not test this, as the existing steps already produce the required outputs.  

**Evidence-Ruled-Out Cases:**  
- Skipping `resolve_door_positions` would leave door openings unresolved, violating the target requirement.  
- Repeating completed operations (e.g., `extrude_walls` after `wall_solids` is already present) voids the candidate, as per the rules.  

**Alternative Explanations:**  
- The success of `publish` might depend on the exact alignment of `assembled_plan` and `split_axes`, which is not explicitly verified in the trajectory.  
- The use of `weld_endpoints` (not in the trajectory) could also refine the wall network, but its absence does not invalidate the current workflow.  

**Trajectory ID:** R10  
**Key Observations:**  
- All steps were processed without failure, reducing work units and calls as expected.  
- `publish` succeeded only after all required outputs (`door_positions`, `walls_with_openings`, `assembled_plan`) were confirmed.
</trajectory_skill>

<trajectory_skill id="R12">


**Provisional Skill:**  
**Resolving Door Positions Requires Preprocessing Wall Axes and Intersections**  
- **Supported Rule:** The `resolve_door_positions` tool produces `door_positions` only after `wall_axes` (from `extract_wall_axes`) and `split_axes` (from `split_intersections`) are available.  
- **Observations:**  
  - Trajectory `R12` confirms that `resolve_door_positions` was executed successfully (step 5), yielding `door_positions` in the final `available_outputs`.  
  - The sequence of `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` ensures wall axes and intersections are resolved before door positioning.  
- **Untested Possibility:** Could `door_positions` be derived from `room_boundaries` (produced by `trace_rooms`) without explicit `resolve_door_positions`?  
- **Evidence Rules Out:** No other tool in the trajectory produces `door_positions` directly. The required output is explicitly tied to `resolve_door_positions` in the work order.  
- **Alternative Explanation:** `door_positions` might still depend on unprocessed wall data (e.g., `wall_solids`), but the trajectory’s success implies that the current workflow is valid.  

**Applicability:** This skill applies to work orders requiring door positions in model coordinates, where wall axes and intersections must be resolved prior to door placement.
</trajectory_skill>

<trajectory_skill id="R16">


**Provisional Skill:**  
The sequence of steps `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings` reliably generates `walls_with_openings` when applied in order, given the starting stock includes `wall_axes`, `wall_network`, and `split_axes`.  

**Observations Establish:**  
- **Confirmed Rule:** `cut_openings` produces `walls_with_openings` (required output) when applied after `resolve_door_positions` (locating openings) and `extrude_walls` (generating wall solids).  
- **Applicability:** The workflow is valid in this instance, as the final `publish` action succeeds after `walls_with_openings` is in the inventory.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `split_intersections` or `stitch_sheets` indirectly enable `cut_openings` without explicit door position resolution?  
- **Ruled Out:** `resolve_door_positions` is necessary for `cut_openings` to function, as its output (`door_positions`) is a prerequisite for locating openings in the wall solids.  

**Alternative Explanations:**  
- The success of `publish` depends on `walls_with_openings` being in the inventory, but no other tool in the trajectory produces this output.  
- The order of `extrude_walls` before `resolve_door_positions` is critical, as wall solids must exist for openings to be cut.  

**Trajectory ID:** R16  
**Key Outputs:** `walls_with_openings` (step 4), `door_positions` (step 3), `wall_solids` (step 2).
</trajectory_skill>

<trajectory_skill id="R18">


**Provisional Skill:**  
The sequence of actions `build_floor_slabs`, `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, `cut_openings`, and `publish` successfully constructs the required deliverable (`complete_model`) by leveraging the starting inventory (`assembled_plan`, `east_metric`, `room_boundaries`, etc.) and completing all necessary processing steps without irreversible failures.  

**Observed Conditions:**  
- All steps in the trajectory completed successfully (`processing_completed` status).  
- The final `publish` action was accepted, confirming all artifacts (`floor_slabs`, `walls_with_openings`, `door_positions`, etc.) were in the confirmed inventory.  
- No irreversible failures or voided candidates occurred.  

**Tested Possibility:**  
The workflow validates that the ordered steps (building floors, walls, resolving doors, cutting openings) are sufficient to meet the deliverable’s requirements when executed in sequence.  

**Untested Possibility:**  
Alternative sequences (e.g., `split_intersections` before `extrude_walls` or `calibrate_mosaic` for assembly) might also achieve the goal, but the evidence does not confirm or rule them out. The success of the trajectory does not preclude other valid paths.  

**Unresolved Case:**  
The role of `stitch_sheets` (which produces `assembled_plan`) in the starting inventory remains unexplored in this instance. Its absence in the trajectory does not necessarily invalidate its potential utility in other scenarios.
</trajectory_skill>