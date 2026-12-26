<trajectory_skill id="R06">


**Provisional Skill:**  
The trajectory confirms that the required output `walls_with_openings` was achieved through a sequence of steps: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`. This sequence ensures that wall solids are prepared, axes are split, endpoints are welded, and openings are accurately cut.  

**Observations Establish:**  
- All steps in the sequence were completed without failure (`processing_completed` status).  
- The final output `walls_with_openings` was successfully generated, matching the work order’s target.  
- The `split_axes` and `wall_network` intermediates were critical for aligning walls and openings.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested possibility:** Could `cut_openings` have been bypassed by directly modifying `wall_solids` without resolving door positions? The trajectory did not test this, so it remains unverified.  
- **Ruled-out case:** The use of `calibrate_east_sheet` or `calibrate_west_sheet` was unnecessary, as `assembled_plan` was already available in the starting stock. Calibration tools were not invoked, and their absence does not invalidate the final result.  

**Alternative Explanations:**  
- The success of `cut_openings` depends on prior steps like `resolve_door_positions`, but the trajectory does not rule out alternative methods for locating openings (e.g., manual adjustments).  
- The absence of calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`) could have been due to pre-existing alignment in `assembled_plan`, but this is not confirmed by the evidence.  

**Key Rule:**  
The required output `walls_with_openings` is guaranteed when `cut_openings` is applied after a fully prepared wall network (`wall_network`) and door positions (`door_positions`).
</trajectory_skill>

<trajectory_skill id="R09">


**Skill:** Assembling a floor-plan model requires sequentially applying wall construction, door positioning, and floor slab generation using available outputs, followed by publication when all artifacts are confirmed.  

**Supported Rules:**  
- **Order of Operations:** `extrude_walls` (wall_solids) → `resolve_door_positions` (door_positions) → `cut_openings` (walls_with_openings) → `trace_rooms` (room_boundaries) → `build_floor_slabs` (floor_slabs) must be executed in sequence to ensure spatial coherence.  
- **Reuse of Inputs:** Starting outputs like `assembled_plan`, `split_axes`, and `wall_network` are leveraged to avoid redundant processing.  
- **Publication Condition:** `publish` is triggered only when all required artifacts (`floor_slabs`, `walls_with_openings`, `door_positions`, etc.) are confirmed in `available_outputs`.  

**Untested Possibility:** Calibration of fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) might be unnecessary if `assembled_plan` is already valid, though this is not explicitly ruled out by the trajectory.  

**Evidence-Ruled-Out Cases:**  
- `stitch_sheets` and `build_wall_footprints` were not used, indicating they are not required for this specific deliverable.  
- Repeating prior steps (e.g., `extrude_walls` again) would void the candidate, as confirmed by the single-use processing rule.  

**Unresolved Case:** Whether `calibrate_mosaic` is needed to finalize the assembled plan remains untested, as `assembled_plan` is already in the starting stock.
</trajectory_skill>

<trajectory_skill id="R14">


**Provisional Skill:**  
The required output `walls_with_openings` is achieved by sequentially applying `split_intersections`, `weld_endpoints`, `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings` in that order. This sequence ensures the wall network is properly constructed and openings are resolved before cutting.  

**Observations Establish:**  
- **Confirmed Conditions:**  
  - `split_intersections` (produces `split_axes`) is executed first, enabling axis splitting.  
  - `weld_endpoints` (produces `wall_network`) unifies wall endpoints.  
  - `build_wall_footprints` and `extrude_walls` generate foundational wall structures.  
  - `resolve_door_positions` (produces `door_positions`) locates openings in model coordinates.  
  - `cut_openings` (produces `walls_with_openings`) finalizes the deliverable.  
- **Resources:**  
  - Work units decrease by 1 per step, with no irreversible failures.  
  - `available_outputs` include all intermediate artifacts required for `cut_openings`.  

**Untested Possibility vs. Evidence:**  
- **Untested:** Alternative sequences (e.g., reordering `split_intersections` after `extrude_walls`) could theoretically work, but the trajectory’s success does not confirm this.  
- **Rules Out:** Skipping `resolve_door_positions` would prevent accurate opening placement, violating the `cut_openings` dependency.  

**Alternative Explanations:**  
- `split_intersections` might be redundant if `wall_network` already contains split axes.  
- `cut_openings` could theoretically use `wall_axes` directly, but the trajectory relies on `door_positions`.  

**Applicability:**  
This skill applies to work orders requiring wall openings to be cut, provided the starting stock includes `wall_axes` and `source_sheets`.
</trajectory_skill>

<trajectory_skill id="R18">


**Provisional Skill:**  
The sequence of tools `weld_endpoints`, `build_wall_footprints`, `trace_rooms`, and `build_floor_slabs` is required to generate `floor_slabs` as the deliverable.  

**Observations:**  
- The trajectory confirms that `weld_endpoints` (producing `wall_network`) and `build_wall_footprints` (producing `wall_footprints`) are executed before `trace_rooms` (producing `room_boundaries`), which are prerequisites for `build_floor_slabs` (producing `floor_slabs`).  
- The final `publish` action is triggered only after `floor_slabs` is confirmed in `available_outputs`, aligning with the work order’s target.  

**Tested vs. Untested:**  
- **Ruled out:** Alternative tools (e.g., `calibrate_mosaic`, `stitch_sheets`) are not used, as the deliverable (`floor_slabs`) is explicitly generated by `build_floor_slabs` after prerequisite steps.  
- **Untested:** Whether `floor_slabs` could be generated directly via a different tool (e.g., `extract_wall_axes` or `split_intersections`) without the sequential wall/room processing is unverified.  

**Alternative Explanations:**  
- The `assembled_plan` in starting stock might have precomputed room boundaries, but the trajectory relies on `trace_rooms` to ensure accuracy.  
- The `wall_network` from `weld_endpoints` is critical for defining wall continuity, though its necessity is not explicitly proven in this instance.
</trajectory_skill>

<trajectory_skill id="R20">


**Provisional Skill:**  
The sequence of actions `build_wall_footprints`, `extrude_walls`, and `cut_openings` reliably produces `walls_with_openings` when the starting inventory includes `assembled_plan`, `door_positions`, and `wall_network`.  

**Observations:**  
- The trajectory confirms that these three steps were executed successfully (no irreversible failures) and resulted in the required output `walls_with_openings` (step 3).  
- The starting inventory included `wall_network` (from `weld_endpoints`) and `split_axes`, which were not used in the steps, suggesting alternative pathways exist but were not tested.  

**Tested vs. Untested:**  
- **Ruled out:** Calibration of fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) was unnecessary for this task, as the required output was achieved without it.  
- **Untested:** Whether `stitch_sheets` or `calibrate_mosaic` could replace `build_wall_footprints` or `extrude_walls` to achieve the same result remains unverified.  

**Alternative Explanations:**  
- The success of `cut_openings` depends on prior `extrude_walls`, which is a necessary condition not contradicted by evidence.  
- The absence of calibration tools in the trajectory does not preclude their use in other scenarios, but this instance’s steps were valid.
</trajectory_skill>