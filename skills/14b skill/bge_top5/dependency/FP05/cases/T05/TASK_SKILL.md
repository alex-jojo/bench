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

<trajectory_skill id="R10">


### Provisional Skill: Wall Model Assembly Workflow

**Supported Rule**:  
To deliver `walls_with_openings`, the required sequence is:  
1. **Extrude walls** (`extrude_walls`) to generate `wall_solids` from `wall_footprints` (not present in starting_stock).  
2. **Resolve door positions** (`resolve_door_positions`) to produce `door_positions`.  
3. **Cut openings** (`cut_openings`) using `wall_solids` and `door_positions` to yield `walls_with_openings`.  

**Observations from Trajectory R10**:  
- The attempt failed at `trace_rooms` (step 5), which likely required `room_boundaries` derived from `wall_footprints` (unavailable).  
- The inventory after step 4 included `wall_network` but no `wall_solids` or `door_positions`, confirming missing dependencies for `walls_with_openings`.  

**Untested Possibility**:  
Whether `wall_network` could bypass `extrude_walls` to generate `wall_solids` directly (e.g., via implicit geometry inference).  

**Evidence-Ruled-Out Cases**:  
- Reusing `wall_network` as a substitute for `wall_solids` in `cut_openings` (tool `cut_openings` explicitly requires `wall_solids`).  
- Skipping `resolve_door_positions` (tool `cut_openings` depends on `door_positions`).  

**Alternative Explanations**:  
- The starting_stock lacked `wall_footprints`, necessitating prior generation via `build_wall_footprints` (untested in this trajectory).  
- The failure at `trace_rooms` might have been unrelated to the main goal, but the task success depends on `walls_with_openings`, not room tracing.  

**Applicability**:  
This rule applies to work orders requiring `walls_with_openings` when `wall_footprints` are not pre-supplied. Trajectory R10 confirms the necessity of `extrude_walls` and `resolve_door_positions` as unskippable steps.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Wall Model Construction Workflow

**Supported Rule**:  
To deliver `walls_with_openings`, the following sequence is required:  
1. **Split axes** (`split_intersections`) and **weld endpoints** (`weld_endpoints`) to form a coherent wall network.  
2. **Build wall footprints** (`build_wall_footprints`) to define structural boundaries.  
3. **Extrude walls** (`extrude_walls`) to create full-height solids.  
4. **Resolve door positions** (`resolve_door_positions`) to locate openings in model coordinates.  
5. **Cut openings** (`cut_openings`) to finalize the wall geometry.  

**Applicability**:  
- Confirmed by trajectory **R14**, where these steps succeeded with no irreversible failures.  
- All intermediate outputs (`wall_network`, `wall_solids`, `door_positions`) were prerequisites for `cut_openings`.  
- Submission via `publish` was valid only after `walls_with_openings` was confirmed in `available_outputs`.  

**Unresolved Cases**:  
- **Untested possibility**: Could `split_intersections` and `weld_endpoints` be skipped if `wall_axes` already form a network? (Not ruled out; trajectory R14 did not test this.)  
- **Evidence rules out**: Reusing incomplete `wall_axes` (e.g., unsplit or unwelded) to extrude walls, as this would fail `cut_openings` dependency.  

**Alternative Explanations**:  
- Other sequences (e.g., reordering `resolve_door_positions` before `extrude_walls`) might work if `door_positions` depend only on `assembled_plan` (not tested here).  
- The role of `stitch_sheets` or `calibrate_mosaic` is unclear in this instance, as they were not used in R14.  

**Trajectory Reference**:  
- R14 steps 1–6 demonstrate the validated path to `walls_with_openings`.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Floor-Plan Assembly Workflow

**Supported Rules**  
- **Wall Assembly Sequence**: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` is required to generate `walls_with_openings`.  
- **Floor Slab Dependency**: `trace_rooms` must precede `build_floor_slabs` to define room boundaries for slab placement.  
- **Publication Readiness**: Submission via `publish` requires confirmed presence of `floor_slabs` and `walls_with_openings` in inventory.  

**Applicability**  
- Starting stock included `wall_network`, `split_axes`, and `assembled_plan`, enabling direct wall footprint construction.  
- Trajectory R16 validated that `calibrate_east_sheet`/`calibrate_west_sheet` were unnecessary here (already provided in starting_stock).  

**Unresolved Cases**  
- Alternative paths (e.g., using `stitch_sheets` or `calibrate_mosaic`) were not tested but not ruled out.  
- No evidence confirms whether `build_wall_footprints` is strictly required if `wall_network` already exists.  

**Observations**  
- Trajectory R16 succeeded by reusing `wall_network` and completing missing steps (`build_wall_footprints`, `trace_rooms`) to satisfy `complete_model` requirements.  
- `process_score` progression confirmed incremental validation of required outputs before submission.
</trajectory_skill>