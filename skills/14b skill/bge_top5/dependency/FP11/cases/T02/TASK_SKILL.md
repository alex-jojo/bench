<trajectory_skill id="R03">


### Provisional Skill: Door Position Calibration Workflow  
**Applicable when**: The deliverable requires `door_positions` from a fragmented plan with pre-existing `west_metric` and `source_sheets`.  

**Observed dependencies**:  
1. **Calibrate east fragment** (`calibrate_east_sheet`) to produce `east_metric` (required for stitching).  
2. **Stitch fragments** (`stitch_sheets`) to create `assembled_plan` (combines `east_metric` and `west_metric`).  
3. **Extract wall axes** (`extract_wall_axes`) → **Split intersections** (`split_intersections`) → **Weld endpoints** (`weld_endpoints`) to form `wall_network`.  
4. **Trace rooms** (`trace_rooms`) to define `room_boundaries` (context for door placement).  
5. **Resolve door positions** (`resolve_door_positions`) to finalize `door_positions`.  

**Evidence rules out**:  
- Reusing `west_metric` alone without calibrating the east fragment (`calibrate_east_sheet`) is insufficient for `assembled_plan`.  
- Skipping `split_intersections` or `weld_endpoints` voids the wall network required for room tracing.  

**Untested possibilities**:  
- Alternative paths using pre-calibrated `metric_mosaic` (if `calibrate_mosaic` were available).  
- Direct use of `source_sheets` for door positioning (not validated here).  

**Trajectory ID**: R03  
**Key observation**: All steps from `calibrate_east_sheet` to `publish` were executed in sequence, confirming the necessity of intermediate geometric assembly (`assembled_plan`, `wall_network`) before resolving door positions.  

**Note**: This sequence assumes `west_metric` is already present in `starting_stock`. If both fragments require calibration, additional steps would be needed.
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

<trajectory_skill id="R12">


### Provisional Skill: Door Position Workflow

**Supported Rule:**  
When the target deliverable is *door_positions* and the starting inventory includes `assembled_plan`, `east_metric`, and `west_metric`, the required processing sequence is:  
1. `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `resolve_door_positions` → `publish`.  

**Applicability:**  
- This sequence was confirmed in trajectory **R12** (observed in steps 1–6).  
- The `assembled_plan` and metric data (`east_metric`, `west_metric`) were pre-existing, so wall-axis extraction and room boundary identification were prerequisites for resolving door positions.  
- `resolve_door_positions` depends on `wall_network` (from `weld_endpoints`) and `room_boundaries` (from `trace_rooms`), which were explicitly generated in the trajectory.  

**Unresolved Cases:**  
- No evidence rules out alternative paths (e.g., skipping `split_intersections` or reordering `trace_rooms`/`weld_endpoints`).  
- The necessity of `extract_wall_axes` and `split_intersections` is inferred from the dependency chain but not tested in isolation.  

**Observations from R12:**  
- All intermediate outputs (`wall_axes`, `split_axes`, `wall_network`, `room_boundaries`) were required to trigger `resolve_door_positions`.  
- Submission via `publish` was only valid after `door_positions` was confirmed in the inventory (step 5).  

**Alternative Explanations Preserved:**  
- The dependency graph might vary if `assembled_plan` or metric data were missing or incomplete.  
- Other tools (e.g., `build_wall_footprints`, `cut_openings`) were not tested in this context.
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