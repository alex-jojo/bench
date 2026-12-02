<trajectory_skill id="R01">


**Skill:** Resolving door positions requires pre-established wall axes and a connected wall network.  

**Observations:**  
- The trajectory successfully generated `door_positions` (step 6) after sequentially producing `wall_axes` (step 3), `split_axes` (step 4), `wall_network` (step 5), and `assembled_plan` (step 2).  
- The required output (`door_positions`) was confirmed in the final inventory, validating the process.  

**Tested vs. Ruled-Out:**  
- **Tested:** `resolve_door_positions` succeeded when wall axes and endpoints were resolved (steps 3–5).  
- **Ruled-Out:** Alternative methods (e.g., bypassing `wall_axes` or `wall_network`) are invalid, as the trajectory’s success depends on these steps.  

**Unresolved Cases:**  
- Whether `door_positions` could be derived from `assembled_plan` alone (untested).  
- If `split_axes` is redundant when `wall_network` is already formed (unverified).  

**Alternative Explanations:**  
- `door_positions` might rely on `source_sheets` or `east_metric`, but the trajectory’s success hinges on the wall-based workflow.  
- `stitch_sheets` could have been skipped if `assembled_plan` was pre-existing, but the trajectory’s steps are legally valid.
</trajectory_skill>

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

<trajectory_skill id="R11">


**Provisional Skill:**  
The `resolve_door_positions` tool is applicable when wall axes (`wall_axes`) and split axes (`split_axes`) are available, as demonstrated in trajectory `R11`. This tool directly produces `door_positions` by locating scheduled openings in model coordinates, fulfilling the work order’s target.  

**Observations:**  
- **Confirmed Applicability:** The tool was executed in step 4 of `R11`, producing `door_positions` after prior steps (e.g., `extract_wall_axes`, `split_intersections`, `weld_endpoints`) provided necessary inputs.  
- **Inventory State:** After step 4, `door_positions` was in `available_outputs`, enabling successful `publish` in step 5.  

**Tested vs. Untested Possibilities:**  
- **Tested:** `resolve_door_positions` is the only tool that produces `door_positions`, confirming its necessity for this task.  
- **Untested:** Alternative methods (e.g., deriving door positions from `assembled_plan` or `wall_network` directly) are not ruled out but lack evidence in this trajectory.  

**Alternative Explanations:**  
- `door_positions` could theoretically be inferred from `wall_network` or `assembled_plan`, but the trajectory explicitly uses `resolve_door_positions`, which is the designated tool for this output.  
- The success of `publish` depends on `door_positions` being in `available_outputs`, which was achieved via the tested workflow.  

**Rules Preserved:**  
- `resolve_door_positions` requires `wall_axes` and `split_axes` (confirmed in `R11`).  
- `publish` is only valid when all required outputs (e.g., `door_positions`) are confirmed in `available_outputs`.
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