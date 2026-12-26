<trajectory_skill id="R03">


### Provisional Skill: Room Floor Slab Construction Workflow

**Supported Rules:**  
1. **Split Axes First**  
   - `split_intersections` must precede `weld_endpoints` to process wall axes into a network.  
   - *Observation R03*: `split_axes` was required to generate `wall_network` for room boundary detection.  

2. **Wall Network → Room Boundaries**  
   - `weld_endpoints` (producing `wall_network`) is a prerequisite for `trace_rooms` (producing `room_boundaries`).  
   - *Observation R03*: `wall_network` was explicitly needed to identify enclosed rooms.  

3. **Direct Floor Slab Dependency**  
   - `build_floor_slabs` requires `room_boundaries` as input.  
   - *Observation R03*: `room_boundaries` were present in the inventory when `build_floor_slabs` was executed.  

4. **Submission Triggers**  
   - `publish` is only valid when `floor_slabs` are confirmed in the inventory.  
   - *Observation R03*: Submission occurred after `floor_slabs` were explicitly listed in `available_outputs`.  

**Unresolved Cases:**  
- **Alternative Pathways?**  
  - Untested: Could `stitch_sheets` or `calibrate_mosaic` influence this workflow?  
  - Ruled Out: No evidence that `extrude_walls` or `cut_openings` are required for floor slabs in this task.  

**Constraints:**  
- Starting stock must include `wall_axes` (as in R03).  
- Reordering `split_intersections`/`weld_endpoints` would void the candidate (per public rules).  

**Caveat:**  
This skill is provisional. A single example cannot confirm that `split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` is universally required. Alternative dependencies (e.g., using `source_sheets` directly) remain untested.  

---  
*Trajectory R03 establishes these rules but does not invalidate other potential workflows.*
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Door Positioning First**: Resolve door positions (`resolve_door_positions`) before extruding walls to ensure openings align with model coordinates.  
   - *Observation*: Trajectory R10 executed `resolve_door_positions` (Step 1) before wall operations.  
2. **Room Boundaries Dependency**: Trace rooms (`trace_rooms`) to define room boundaries before building floor slabs.  
   - *Observation*: `trace_rooms` (Step 2) preceded `build_floor_slabs` (Step 3) in R10.  
3. **Wall Assembly Sequence**:  
   - Build wall footprints (`build_wall_footprints`) → Extrude walls (`extrude_walls`) → Cut openings (`cut_openings`).  
   - *Observation*: R10 followed this sequence (Steps 4–6) to produce `walls_with_openings`.  
4. **Submission Triggers**: Use `publish` only when `floor_slabs`, `walls_with_openings`, and `room_boundaries` are confirmed.  
   - *Observation*: R10 submitted successfully after all required artifacts were present (Step 7).  

**Applicability**  
- Requires starting_stock with `assembled_plan`, `wall_network`, and `split_axes` (as in R10).  
- Avoids recalibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or stitching sheets (`stitch_sheets`) since these were already provided.  

**Unresolved Cases**  
- *Untested Possibility*: Could `weld_endpoints` or `split_intersections` be skipped if `wall_network` is already provided?  
- *Evidence Rules Out*: Repeating `extrude_walls` or `build_wall_footprints` (single-use operations).  

**Trajectory Evidence**  
- R10 successfully completed `resolve_door_positions` → `trace_rooms` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `cut_openings` → `publish`.  
- All steps earned reward 1, confirming their necessity for `complete_model`.  

**Alternative Explanations**  
- If `wall_solids` were precomputed, `extrude_walls` might be skipped. However, R10’s trajectory shows it was required.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Trace Rooms First**: `trace_rooms` must precede floor slab construction (`build_floor_slabs`) to define room boundaries. Observed in trajectory R14, where `room_boundaries` were generated before `floor_slabs`.  
2. **Wall Workflow Sequence**:  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` is required to produce `walls_with_openings`. Confirmed in R14: `wall_footprints` → `wall_solids` → `walls_with_openings` were sequentially generated.  
3. **Publication Dependency**: `publish` requires `floor_slabs` and `walls_with_openings` in inventory. R14 succeeded after both were confirmed.  

**Applicability**  
- Starting stock must include `assembled_plan`, `door_positions`, and `wall_network` (as in R14).  
- Avoid redundant steps like `calibrate_east_sheet`/`calibrate_west_sheet` if `metric_mosaic` is already present.  

**Unresolved Cases**  
- **Untested Possibility**: Could `split_intersections` or `weld_endpoints` be omitted if `wall_network` is pre-existing? Not ruled out here.  
- **Alternative Paths**: Reordering `trace_rooms` after `extrude_walls` might work if room boundaries depend on wall geometry, but this was untested in R14.  

**Citations**  
- Trajectory R14: Steps 1–6 confirmed dependencies.  
- Observations: `room_boundaries` enabled `floor_slabs`; `walls_with_openings` were required for `publish`.  

**Note**: This skill applies to instances with pre-assembled plans and door positions. Other configurations may require calibration or intersection-splitting steps.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Sequential Processing for Structural Elements**  
   - *Observations*: Trajectory R19 successfully completed `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` to generate foundational elements (`floor_slabs`, `wall_solids`).  
   - *Applicability*: These steps are required to establish the base geometry before adding openings or calibrations.  
   - *Evidence*: All intermediate outputs (`floor_slabs`, `wall_solids`) were confirmed in `available_outputs` before `cut_openings` and `publish`.  

2. **Door Openings Require Position Resolution**  
   - *Observations*: `resolve_door_positions` (producing `door_positions`) was executed before `cut_openings` (producing `walls_with_openings`).  
   - *Applicability*: Door positions must be resolved in model coordinates prior to modifying wall solids.  
   - *Evidence*: The trajectory’s process_score incremented after `resolve_door_positions`, indicating it was a required step for the deliverable.  

3. **Publication Depends on Full Inventory**  
   - *Observations*: `publish` succeeded only after all required artifacts (`floor_slabs`, `walls_with_openings`, etc.) were in `available_outputs`.  
   - *Applicability*: Submission requires the complete set of outputs listed in the work order’s `required_output` (`complete_model`).  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**: Whether `calibrate_east_sheet`/`calibrate_west_sheet` could be omitted if `metric_mosaic` (already in starting_stock) suffices for calibration.  
- **Ruled Out**: Repeating prior operations (e.g., re-running `extrude_walls`) would void the candidate, as confirmed by the "single-use processing" rule in the context.  

**Alternative Explanations**  
- The order of `build_wall_footprints` and `extrude_walls` might be flexible if wall footprints are implicitly derived from `wall_network` (in starting_stock). However, the trajectory explicitly executed both, suggesting explicit generation is required.  

**Cited Trajectory**  
- R19: Steps 1–6 confirm the sequence and dependencies for delivering `complete_model`.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rule:**  
When starting_stock includes `assembled_plan`, `door_positions`, `room_boundaries`, `wall_network`, and `split_axes`, the required steps to deliver `complete_model` are:  
1. **Build floor slabs** (requires `room_boundaries` from starting_stock).  
2. **Construct wall footprints** (requires `wall_network` from starting_stock).  
3. **Extrude walls** (requires `wall_footprints` and `split_axes` from prior steps).  
4. **Cut openings** (requires `wall_solids` from extrusion and `door_positions` from starting_stock).  
5. **Publish** only when `floor_slabs`, `walls_with_openings`, and all starting_stock artifacts are confirmed in inventory.  

**Applicability:**  
This sequence succeeded in trajectory **R20** with a `task_success` outcome. The steps align with dependencies:  
- `build_floor_slabs` and `build_wall_footprints` reuse starting_stock prerequisites.  
- `extrude_walls` depends on `wall_footprints` (produced in step 2) and `split_axes` (from starting_stock).  
- `cut_openings` requires `wall_solids` (produced in step 3) and `door_positions` (from starting_stock).  

**Unresolved Cases:**  
- No evidence confirms whether reordering steps (e.g., `extrude_walls` before `build_wall_footprints`) would fail or succeed.  
- The role of `metric_mosaic` and `source_sheets` in starting_stock remains untested; they may be redundant or required for alternate validation paths.  

**Observations from R20:**  
- `publish` was valid only after all required outputs (`floor_slabs`, `walls_with_openings`) were in inventory.  
- Repeating prior steps (e.g., re-running `build_floor_slabs`) would void the candidate, as confirmed by the irreversible failure rule.  

**Alternative Explanations Preserved:**  
- The success might depend on unobserved interactions between `assembled_plan` and `metric_mosaic` in starting_stock.  
- `split_axes` and `wall_axes` in starting_stock may have been preprocessed by prior, unrecorded operations.
</trajectory_skill>