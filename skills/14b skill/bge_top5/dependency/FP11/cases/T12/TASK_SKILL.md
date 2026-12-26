<trajectory_skill id="R07">


### Provisional Skill: Room Floor Slab Delivery Workflow

**Established Rules:**  
- To generate `floor_slabs`, **`room_boundaries`** must first be derived via **`trace_rooms`** (observed in trajectory R07: publication failed due to missing `floor_slabs`, which depends on unexecuted `trace_rooms`).  
- **`stitch_sheets`** and **`extract_wall_axes`** alone are insufficient for publication (trajectory R07: `publish` rejected after these steps).  

**Untested Possibilities:**  
- Whether **`build_wall_footprints`** or **`extrude_walls`** are required prerequisites for `trace_rooms` (not addressed in R07).  

**Evidence-Ruled-Out Cases:**  
- The assumption that **`assembled_plan`** + **`wall_axes`** alone suffice for `floor_slabs` (trajectory R07 explicitly failed publication without `room_boundaries`).  

**Alternative Explanations Preserved:**  
- The necessity of **`calibrate_mosaic`** (metric calibration of assembled plan) might still be untested, though not required in R07’s partial workflow.  

**Trajectory Reference:**  
- R07: `publish` failed at step 4 with available outputs `[assembled_plan, wall_axes]` but missing `room_boundaries` and `floor_slabs`.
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

<trajectory_skill id="R14">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Room Boundaries First**: `trace_rooms` must precede `build_floor_slabs` (Observed in R14: `room_boundaries` was required to generate `floor_slabs`).  
2. **Wall Footprints → Solids**: `build_wall_footprints` → `extrude_walls` (Observed in R14: `wall_footprints` enabled `wall_solids` creation).  
3. **Door Positions Precede Cuts**: `resolve_door_positions` → `cut_openings` (Observed in R14: `door_positions` were required to cut openings into `wall_solids`).  
4. **Publish When Complete**: Submission (`publish`) is valid only when `floor_slabs` and `walls_with_openings` are confirmed (Observed in R14: Final `publish` succeeded after all required outputs were present).  

**Applicability**  
- Starting from `assembled_plan`, `trace_rooms` and `build_floor_slabs` are mandatory for floor delivery.  
- Wall assembly requires `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
- Independent steps (e.g., `inspect`, `stitch_sheets`) are unnecessary here, as `assembled_plan` was already in starting_stock.  

**Unresolved Cases**  
- **Untested Flexibility**: Could `extrude_walls` be deferred until after `cut_openings`? Evidence does not rule this out, but R14 followed the sequence above.  
- **Alternative Calibrations**: `calibrate_mosaic` was unused here, but its necessity depends on whether `metric_mosaic` is required for publication (not confirmed in this case).  

**Trajectory Evidence**  
- R14 confirmed the sequence: `trace_rooms` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
- No evidence supports skipping `trace_rooms` or `build_wall_footprints` for this deliverable.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules & Applicability**  
1. **Floor Slab Construction**:  
   - *Observation*: `build_floor_slabs` succeeded when `room_boundaries` (from starting_stock) were available.  
   - *Dependency*: Requires `room_boundaries` to define spatial extents.  
   - *Applicability*: Valid for this case; untested if `room_boundaries` could be derived from other sources.  

2. **Wall Footprint to Solid Workflow**:  
   - *Observation*: `build_wall_footprints` → `extrude_walls` → `cut_openings` chain completed successfully.  
   - *Dependency*: `extrude_walls` requires `wall_footprints` (produced by `build_wall_footprints`).  
   - *Applicability*: Confirmed for this trajectory; alternative paths (e.g., using `wall_network` directly) remain untested.  

3. **Door Positioning & Opening Integration**:  
   - *Observation*: `resolve_door_positions` (requires `wall_solids`) → `cut_openings` (requires `door_positions`) was valid.  
   - *Dependency*: `cut_openings` depends on both `wall_solids` and `door_positions`.  
   - *Applicability*: Confirmed here; no evidence rules out reordering `resolve_door_positions` earlier if `wall_solids` were precomputed.  

4. **Publication Conditions**:  
   - *Observation*: `publish` succeeded only after `floor_slabs`, `walls_with_openings`, and all starting_stock artifacts were confirmed.  
   - *Dependency*: Final submission requires `complete_model` (implicit in `walls_with_openings` and `floor_slabs`).  
   - *Applicability*: Valid for this case; unresolved if partial outputs (e.g., `floor_slabs` alone) could suffice.  

**Untested Possibilities**  
- Whether `split_axes` or `trace_rooms` could replace `room_boundaries` for floor slab alignment.  
- If `calibrate_mosaic` (unused here) could substitute for `assembled_plan` in workflows requiring metric calibration.  

**Evidence-Ruled-Out Cases**  
- Repeating operations (e.g., `build_floor_slabs` again) would void the candidate, as confirmed by trajectory R18’s irreversible failure rules.  
- Submitting before `walls_with_openings` was completed (observed in step 5: submission at step 6 was valid only after all dependencies were met).  

**Trajectory Reference**  
- *ID*: R18  
- *Key Observations*: Steps 1–6 confirmed sequential dependencies; `process_score` incremented with each required operation.
</trajectory_skill>