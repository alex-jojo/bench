<trajectory_skill id="R08">


### Provisional Skill: Wall Model Assembly Workflow

**Supported Rules:**
- **Stitching and Calibration First:** Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching them (`stitch_sheets`) is required to produce an `assembled_plan` before wall-axis extraction.
- **Axis Processing Order:** Extract wall axes (`extract_wall_axes`) → split intersections (`split_intersections`) → weld endpoints (`weld_endpoints`) to form a `wall_network` (Trajectory R08, Steps 3–6).
- **Critical Dependency:** `walls_with_openings` (target output) requires **both** `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`). These must be completed **before** `cut_openings`.

**Applicability:**
- The trajectory confirms that `build_wall_footprints` (Step 7) failed because it was executed **before** `extrude_walls` and `resolve_door_positions`, which are prerequisites for `cut_openings`. The evidence rules out using `build_wall_footprints` as a direct precursor to `walls_with_openings`.

**Untested Possibility:**
- Alternative paths involving `extrude_walls` → `resolve_door_positions` → `cut_openings` (without `build_wall_footprints`) remain untested in this instance but are logically required to satisfy the target output.

**Unresolved Cases:**
- The role of `wall_footprints` in this workflow is ambiguous. While the trajectory voids the candidate when using it, its necessity or redundancy cannot be confirmed without further testing.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Assemble Complete Floor-Plan Model

**Supported Rules**  
1. **Required Output Components**:  
   - `floor_slabs` (via `build_floor_slabs`)  
   - `walls_with_openings` (requires `extrude_walls` → `wall_solids`, then `cut_openings`)  
   - `door_positions` (via `resolve_door_positions`)  

2. **Dependency Chain**:  
   - `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions`  
   - **Critical Missing Step**: `extrude_walls` → `cut_openings` (needed for `walls_with_openings`)  

3. **Publication Conditions**:  
   - All required outputs (`floor_slabs`, `walls_with_openings`, `door_positions`) must be confirmed in inventory.  
   - **Observation**: Trajectory **R09** failed at step 6 (`publish`) because `walls_with_openings` was not generated (no `extrude_walls` or `cut_openings` executed).  

**Applicability**  
- This rule applies to work orders requiring `complete_model` with room floors and walls with openings.  
- **Untested Possibility**: Could `wall_footprints` (not in starting_stock) bypass `extrude_walls`? Unlikely, as `extrude_walls` explicitly produces `wall_solids`, a prerequisite for `cut_openings`.  

**Unresolved Cases**  
- No evidence confirms whether `wall_footprints` or alternative workflows could substitute for `extrude_walls` → `cut_openings`.  
- The trajectory does not test if `publish` would succeed after completing the missing wall-processing steps.  

**Cited Evidence**  
- Trajectory **R09** (steps 1–6): `walls_with_openings` absent despite `floor_slabs` and `door_positions` present.  
- `process_score` stagnated at 0.555 after step 5, indicating incomplete fulfillment of deliverable requirements.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Model Assembly

**Established Rules from Observations (Trajectory R10):**  
1. **Wall Footprint Construction → Wall Extrusion → Door Positioning → Opening Cut → Submission**  
   - `build_wall_footprints` (step 1) generates `wall_footprints`, a prerequisite for `extrude_walls` (step 2) to produce `wall_solids`.  
   - `resolve_door_positions` (step 3) must precede `cut_openings` (step 4) to define openings in `wall_solids`, yielding `walls_with_openings`.  
   - Submission via `publish` (step 5) succeeds only when `floor_slabs` (from starting_stock) and `walls_with_openings` are confirmed in inventory.  

2. **Irrelevance of Calibration/Fragment Stitching**  
   - `calibrate_east_sheet`, `calibrate_west_sheet`, and `stitch_sheets` were in starting_stock, indicating these steps are **not required** for this task.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `trace_rooms` or `build_floor_slabs` (already in starting_stock) could be reordered or omitted. The trajectory assumes `floor_slabs` is pre-supplied, but its role in the final model is unverified.  
- **Ruled Out:** No need for `split_intersections` or `weld_endpoints` (both in starting_stock), as the wall network and axes were already processed.  

**Alternative Explanations Preserved:**  
- The success of this trajectory does not confirm that `build_wall_footprints` is the **only** valid first step; other operations (e.g., `extract_wall_axes`) might enable alternative paths.  
- The absence of `metric_mosaic` in starting_stock suggests `calibrate_mosaic` might be required for other tasks, but not this one.  

**Applicability:**  
This skill applies to tasks requiring wall-and-floor delivery with openings, given pre-assembled plans and calibrated fragments. Adjustments may be needed if starting_stock differs.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Wall Model Construction Workflow

**Supported Rule**:  
To deliver `walls_with_openings`, execute the sequence:  
`build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  

**Applicability**:  
- **Observations from R16**:  
  - Starting stock included `assembled_plan`, `wall_network`, and `split_axes`, but `wall_footprints` were missing.  
  - `build_wall_footprints` was required to generate `wall_footprints`, which enabled `extrude_walls` to produce `wall_solids`.  
  - `resolve_door_positions` depended on `wall_solids` (via `extrude_walls`) to locate openings, which fed into `cut_openings` for final output.  
  - Submission via `publish` succeeded only after `walls_with_openings` was confirmed in inventory.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: Whether alternative sequences (e.g., reordering `split_intersections` or `trace_rooms`) could reduce calls.  
- **Ruled Out**:  
  - Reusing `wall_footprints` from starting_stock (not present here).  
  - Skipping `resolve_door_positions` (required for `cut_openings` input).  
  - Publishing before `walls_with_openings` was confirmed (would void the candidate).  

**Reservations**:  
This rule applies to this instance’s specific starting_stock and dependencies. Other cases may require different steps (e.g., if `wall_footprints` were pre-supplied). Always verify `required_output` dependencies via `inspect` before proceeding.  

**Cited Trajectory**: R16 (task_success: true).
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Wall Model Assembly

**Supported Rules**  
1. **Required Processing Chain for `walls_with_openings`**  
   - *Observations from Trajectory R17*:  
     - `walls_with_openings` requires `wall_solids` (via `extrude_walls`) and `door_positions` (via `resolve_door_positions`) as inputs to `cut_openings`.  
     - The trajectory failed to execute `extrude_walls` or `resolve_door_positions`, leaving `walls_with_openings` unproduced.  
   - *Applicability*:  
     - `extrude_walls` must precede `cut_openings` to generate wall solids with openings.  
     - `resolve_door_positions` is required to map openings to model coordinates before cutting.  

2. **Redundant Steps in Trajectory R17**  
   - *Observations*:  
     - `build_floor_slabs` (step 7) was executed but does not contribute to `walls_with_openings`.  
     - `trace_rooms` and `stitch_sheets` were completed but are unrelated to the final deliverable.  
   - *Applicability*:  
     - Steps unrelated to the target output (`walls_with_openings`) should be omitted to minimize calls.  

**Unresolved Cases**  
- *Untested Possibility*: Could `extrude_walls` be skipped if `wall_solids` are already in `starting_stock`?  
  - *Evidence*: The `starting_stock` for R17 included only `east_metric` and `source_sheets`, not `wall_solids`.  
- *Ruled-Out Possibility*: Can `walls_with_openings` be produced without `cut_openings`?  
  - *Evidence*: The task failed when `publish` was called before `cut_openings` was executed.  

**Trajectory Citations**  
- R17: `process_score` stagnated at 0.545 after step 7, indicating incomplete processing for the target.  
- R17: `publish` was rejected due to missing `walls_with_openings` in `available_outputs`.  

**Alternative Explanations**  
- If `wall_solids` were pre-existing in `starting_stock`, `extrude_walls` could be skipped.  
- If `resolve_door_positions` were unnecessary (e.g., openings were pre-defined), `cut_openings` might proceed directly from `wall_solids`.  

**Actionable Insight**  
To achieve `walls_with_openings`, prioritize:  
1. `extrude_walls` → `resolve_door_positions` → `cut_openings`  
2. Avoid redundant steps like `build_floor_slabs` unless required by a different deliverable.
</trajectory_skill>