<trajectory_skill id="R01">


**Provisional Skill: Sequential Assembly of Floor Slabs via Integrated Drawing Processing**  

**Supported Rules:**  
1. **Stitching Fragments First:** The `stitch_sheets` tool must be executed before extracting wall axes (`extract_wall_axes`) to generate the `assembled_plan`, which is a prerequisite for subsequent steps.  
2. **Wall Axes and Network Construction:** `extract_wall_axes` and `split_intersections` must precede `weld_endpoints` to create the `wall_network`, which is required for accurate wall footprint and room boundary definitions.  
3. **Room Boundaries as Precondition:** `trace_rooms` depends on the `assembled_plan` and `wall_network` to generate `room_boundaries`, which are necessary for `build_floor_slabs`.  
4. **Final Output Dependency:** `build_floor_slabs` requires `room_boundaries` and `wall_footprints` (from `build_wall_footprints`) to produce the final output `floor_slabs`.  

**Applicability:**  
- The trajectory confirms that all tools in the sequence (`stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs`) were applied in order, leading to the successful publication of `floor_slabs`.  
- The `assembled_plan` (from `stitch_sheets`) is explicitly required for `trace_rooms` and `build_floor_slabs`.  

**Un-tested Possibility:**  
- Could `trace_rooms` be executed before `extract_wall_axes` without requiring the `assembled_plan`? The trajectory does not test this alternative path, as the required `assembled_plan` is only generated via `stitch_sheets`.  

**Evidence Rules Out:**  
- Repeating completed tools (e.g., `build_floor_slabs` after `floor_slabs` is already produced) voids the candidate, as seen in the trajectory’s strict single-use processing rules.  

**Alternative Explanations:**  
- The order of `split_intersections` and `weld_endpoints` could theoretically be swapped, but the trajectory’s success implies that the current sequence (split → weld) is functionally valid.  
- The `calibrate_east_sheet` and `calibrate_west_sheet` tools are not used here, but their absence does not invalidate the process, as the `assembled_plan` is already available in the starting stock.  

**Trajectory ID:** R01  
**Observations:** All steps in the sequence were completed without failure, and the final `floor_slabs` output was accepted via `publish`.
</trajectory_skill>

<trajectory_skill id="R10">


**Provisional Skill:**  
The sequence of tools `extrude_walls`, `trace_rooms`, `build_floor_slabs`, `resolve_door_positions`, and `cut_openings` in that order, followed by `publish`, is sufficient to produce the required `complete_model` when starting with `assembled_plan`, `east_metric`, `source_sheets`, `split_axes`, `wall_axes`, `wall_footprints`, `wall_network`, and `west_metric`.  

**Observed Conditions:**  
- The trajectory confirms that all required outputs (`floor_slabs`, `door_positions`, `walls_with_openings`, etc.) are generated through the specified steps.  
- The final `publish` action succeeds, indicating the inventory meets the deliverable criteria.  

**Tested vs. Untested:**  
- **Ruled Out:** Repeating prior steps (e.g., reapplying `extrude_walls`) is invalid, as the inventory already includes `wall_solids` from earlier steps.  
- **Untested:** Alternative sequences (e.g., `stitch_sheets` before `extrude_walls`) could theoretically achieve the same result but are not validated here.  

**Alternative Explanations:**  
- The success of `publish` depends on the presence of `assembled_plan` and `walls_with_openings`, which are explicitly generated in the trajectory.  
- The order of `trace_rooms` and `build_floor_slabs` could be swapped without affecting the final outcome, though this is not tested.  

**Rule Applicability:**  
- The tools are applied in a logically coherent order: structural elements (`extrude_walls`, `cut_openings`) precede spatial analysis (`trace_rooms`, `resolve_door_positions`), and final outputs are assembled via `publish`.  
- The inventory constraints (e.g., no repeated processing) are respected, as all steps use newly generated outputs.
</trajectory_skill>

<trajectory_skill id="R13">


**Provisional Skill:**  
The sequence of operations `weld_endpoints`, `build_wall_footprints`, `trace_rooms`, and `build_floor_slabs` is required to produce `floor_slabs` when `assembled_plan` and `wall_network` are available.  

**Observations Establish:**  
- The trajectory confirms that `weld_endpoints` (producing `wall_network`) and `build_wall_footprints` (producing `wall_footprints`) are used to prepare the wall structure.  
- `trace_rooms` (producing `room_boundaries`) identifies room boundaries, which are prerequisites for `build_floor_slabs` (producing `floor_slabs`).  
- The final `publish` action succeeds only after `floor_slabs` is in the inventory, validating that this sequence meets the deliverable requirement.  

**Untested Possibility:**  
Could `build_floor_slabs` be bypassed by directly using `assembled_plan` or `wall_axes` to generate floor slabs without tracing rooms? The evidence does not rule this out, as the trajectory relies on `trace_rooms` for room boundaries.  

**Evidence Rules Out:**  
- Reusing `wall_solids` or `walls_with_openings` (not in the inventory) would violate the single-use processing rule.  
- Skipping `weld_endpoints` (needed for `wall_network`) would prevent the creation of `wall_footprints` or `room_boundaries`, which are critical for `build_floor_slabs`.  

**Alternative Explanations:**  
- The success of `publish` could hypothetically depend on `metric_mosaic` or `split_axes`, but the trajectory does not include these in the final inventory.  
- The order of `weld_endpoints` and `trace_rooms` might be reversed, but the trajectory’s success suggests the current sequence is valid.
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

<trajectory_skill id="R18">


**Provisional Skill:**  
The sequence of processing operations `split_intersections`, `weld_endpoints`, `build_wall_footprints`, `trace_rooms`, and `build_floor_slabs` is sufficient to generate the required output `floor_slabs` for the deliverable, given the initial inventory includes `assembled_plan`, `east_metric`, and `west_metric`.  

**Observations Establish:**  
- The trajectory successfully produces `floor_slabs` (step 5) after completing preparatory steps (splitting axes, welding endpoints, tracing rooms).  
- The final `publish` action is accepted, confirming `floor_slabs` meets the deliverable’s requirements.  

**Tested vs. Untested Possibilities:**  
- **Tested:** The workflow relying on `split_intersections` and `trace_rooms` to generate `floor_slabs` is valid, as it aligns with the successful trajectory.  
- **Untested:** Whether alternative methods (e.g., bypassing `trace_rooms` or using `calibrate_mosaic`) could produce `floor_slabs` without prior axis/room processing remains unverified.  

**Alternative Explanations:**  
- The success of `build_floor_slabs` depends on the presence of `room_boundaries` (from `trace_rooms`) and `wall_network` (from `weld_endpoints`), which are explicitly used in the trajectory.  
- The initial inventory’s `assembled_plan` may enable direct calibration (e.g., `calibrate_mosaic`) as an alternative, but this path was not explored in the recorded steps.  

**Applicability:**  
This skill applies to work orders requiring floor slabs when preparatory operations (axis splitting, room tracing) are completed, and the initial inventory includes calibrated fragments (`east_metric`, `west_metric`).
</trajectory_skill>