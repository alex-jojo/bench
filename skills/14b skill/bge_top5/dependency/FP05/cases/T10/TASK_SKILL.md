<trajectory_skill id="R01">


### Provisional Skill: Door Position Calibration Workflow

**Established Rules**  
1. **Calibration Prerequisite**: If `east_metric` is not in starting_stock, calibrate the east sheet (`calibrate_east_sheet`) before stitching. This trajectory confirmed `west_metric` was needed but `east_metric` was already present.  
2. **Sheet Assembly**: Stitch fragments (`stitch_sheets`) to produce `assembled_plan` as a prerequisite for wall-axis extraction.  
3. **Wall Network Construction**:  
   - Extract wall axes (`extract_wall_axes`) → split intersections (`split_intersections`) → weld endpoints (`weld_endpoints`) to form `wall_network`.  
   - These steps are required to resolve door positions in model coordinates.  
4. **Door Position Resolution**: Use `resolve_door_positions` on the completed `wall_network` to generate `door_positions`, the target output.  

**Observations from Trajectory R01**  
- `east_metric` was available in starting_stock, so `calibrate_east_sheet` was unneeded here.  
- The sequence `stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions` was valid and sufficient for publication.  

**Untested Possibilities**  
- Could `split_intersections` and `weld_endpoints` be reordered? (Not ruled out; dependency order is inferred but not strictly enforced by the system.)  
- Could `resolve_door_positions` bypass wall-network steps if door data is directly derivable from `assembled_plan`? (Ruled out by this trajectory’s success; wall-network steps were required.)  

**Submission Requirement**  
Publish only when `door_positions` is confirmed in available_outputs, as it was in step 7 of R01.  

**Alternative Explanations**  
- If `east_metric` were missing, calibration would be mandatory.  
- Other paths (e.g., skipping `split_intersections`) might fail silently unless tested.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Door Position Calibration Workflow

**Established Rules**  
- To deliver `door_positions`, the `resolve_door_positions` tool must be executed.  
- This requires prior completion of `wall_solids` (via `extrude_walls`) and `assembled_plan` (via `stitch_sheets`).  
- `resolve_door_positions` depends on wall geometry and scheduled openings, which are not automatically inferred from `split_axes` or `wall_axes` alone.  

**Observations from Trajectory R05**  
- The attempt to `publish` failed because `door_positions` was not in the confirmed inventory.  
- The trajectory included `stitch_sheets`, `extract_wall_axes`, and `split_intersections`, but skipped `extrude_walls` and `resolve_door_positions`.  
- The evidence rules out that `door_positions` can be generated without explicitly calling `resolve_door_positions`.  

**Untested Possibilities**  
- Whether `resolve_door_positions` could use alternative inputs (e.g., `wall_network` from `weld_endpoints`) instead of `wall_solids`.  
- If `cut_openings` (requiring `wall_solids`) is optional for door-positioning tasks.  

**Constraints**  
- A single example (R05) cannot confirm that `resolve_door_positions` is *always* required or *never* sufficient. Alternative paths remain plausible but unvalidated.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Wall Model Construction Workflow

**Supported Rules:**
- To deliver `walls_with_openings`, the sequence **extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings** is required.  
- `cut_openings` depends on `door_positions` (from `resolve_door_positions`) and `wall_solids` (from `extrude_walls`).  
- `extrude_walls` requires `wall_footprints` (from `build_wall_footprints`), which depends on `wall_network` (from `weld_endpoints`).  
- `weld_endpoints` requires `split_axes` (from `split_intersections`) and `wall_axes` (from `extract_wall_axes`).  

**Applicability:**  
This workflow applies when starting with `assembled_plan`, `east_metric`, `west_metric`, and `source_sheets` (as in trajectory R06). It assumes no need for `stitch_sheets` or `calibrate_mosaic` since the required fragments are already calibrated.  

**Unresolved Cases:**  
- Untested: Could `resolve_door_positions` or `build_wall_footprints` be reordered? The evidence does not rule this out.  
- Untested: Are intermediate outputs like `wall_network` or `split_axes` reusable in alternative workflows? Not confirmed here.  

**Observations from R06:**  
- All steps in the sequence completed successfully, confirming dependency order.  
- `publish` was valid after `walls_with_openings` was confirmed in inventory.  

**Evidence-Ruled-Out Possibilities:**  
- Repeating completed steps (e.g., re-running `extract_wall_axes`) would void the candidate.  
- Skipping steps like `split_intersections` or `weld_endpoints` would leave dependencies unmet for `extrude_walls`.  

**Alternative Explanations:**  
- If `assembled_plan` were missing, `stitch_sheets` might be required first.  
- If `door_positions` were precomputed, `resolve_door_positions` could be skipped.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Assemble Floor-Plan Model with Door Openings

**Supported Rules & Applicability**  
1. **Extrude walls** (`extrude_walls`) must precede **cutting openings** (`cut_openings`) to generate `wall_solids` as a prerequisite for scheduled openings.  
   - Observed in trajectory R09: `extrude_walls` (step 1) → `resolve_door_positions` (step 2) → `cut_openings` (step 3).  
   - Confirmed by inventory progression: `wall_solids` (produced by `extrude_walls`) was required for `cut_openings` to operate on wall solids.  

2. **Trace rooms** (`trace_rooms`) and **build floor slabs** (`build_floor_slabs`) are independent of wall-opening operations but required for final publication.  
   - Observed in R09: `trace_rooms` (step 4) and `build_floor_slabs` (step 5) were executed after wall-opening steps but before submission.  
   - Inventory confirmed `room_boundaries` and `floor_slabs` as mandatory for `complete_model` deliverable.  

3. **Publication** (`publish`) requires all of:  
   - `walls_with_openings` (from `cut_openings`),  
   - `floor_slabs` (from `build_floor_slabs`),  
   - `room_boundaries` (from `trace_rooms`).  
   - Trajectory R09 validated this via successful `publish` (step 6) after all three were in inventory.  

**Unresolved Cases**  
- **Alternative ordering**: Could `trace_rooms` or `build_floor_slabs` be deferred until after publication?  
  - *Untested*: The evidence does not rule this out, but the successful outcome in R09 assumes they are completed before submission.  
- **Redundancy**: Are `split_axes` or `wall_network` from starting_stock necessary for the deliverable?  
  - *Unconfirmed*: The trajectory did not reuse these, but their presence in starting_stock suggests they might be prerequisites for other steps (e.g., `extrude_walls`).  

**Cited Evidence**  
- Trajectory R09 steps 1–6, with `process_score` progression confirming dependency fulfillment.  
- Final `publish` observation confirmed all required outputs (`walls_with_openings`, `floor_slabs`, `room_boundaries`) were present.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Door Position Workflow

**Supported Rule:**  
To deliver scheduled door positions in model coordinates (target `door_positions`), the following processing sequence is required:  
1. **Extract wall axes** (`extract_wall_axes`) from the assembled plan to define structural boundaries.  
2. **Split axes at intersections** (`split_intersections`) to resolve wall segment junctions.  
3. **Weld coincident endpoints** (`weld_endpoints`) to form a continuous wall network.  
4. **Resolve door positions** (`resolve_door_positions`) using the finalized wall network.  

**Applicability:**  
This sequence was validated in trajectory **R11** where `assembled_plan` was already present in `starting_stock`. The steps were executed in order, producing `door_positions` and enabling successful publication.  

**Unresolved Cases:**  
- No evidence confirms whether alternative sequences (e.g., reordering `split_intersections` and `weld_endpoints`) would also work.  
- The rule does not exclude dependencies on untested tools like `trace_rooms` or `cut_openings` in this specific context.  

**Observations from R11:**  
- `extract_wall_axes` → `split_axes` → `wall_network` → `door_positions` was confirmed.  
- `assembled_plan` (from `starting_stock`) was sufficient to initiate the workflow.  

**Alternative Explanations:**  
- If `wall_network` could be derived via other means (e.g., `build_wall_footprints` + `extrude_walls`), this might bypass `split_intersections`/`weld_endpoints`. However, this remains untested.
</trajectory_skill>