<trajectory_skill id="R02">


### Provisional Skill: **Room Floor Slab Workflow**

**Supported Rules**  
- **To deliver floor slabs for enclosed rooms**, the following sequence is required:  
  1. Calibrate the east fragment (`calibrate_east_sheet`) to complete metric data.  
  2. Stitch fragments into an assembled plan (`stitch_sheets`) using existing `west_metric` from starting stock.  
  3. Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to form a coherent wall network.  
  4. Trace enclosed rooms (`trace_rooms`) to define boundaries.  
  5. Use room boundaries to build floor slabs (`build_floor_slabs`).  
  6. Submit via `publish` once `floor_slabs` is confirmed in inventory.  

**Applicability**  
- This workflow applies when the target is **room floor slabs** and the starting stock includes `west_metric` but lacks `east_metric`.  
- The sequence assumes **no prior wall solids or openings** are required (e.g., `cut_openings` or `extrude_walls` are not used here).  

**Unresolved Cases**  
- **Untested possibilities**:  
  - Could `calibrate_west_sheet` have been omitted if `west_metric` was already sufficient?  
  - Could `split_intersections` and `weld_endpoints` be reordered?  
- **Ruled out by evidence**:  
  - Steps involving `door_positions`, `walls_with_openings`, or `metric_mosaic` are unnecessary for this task.  
  - Reusing `wall_footprints` or `room_boundaries` from prior processing is not required here.  

**Trajectory Evidence**  
- **R02** confirms that `floor_slabs` depends on `room_boundaries`, which requires a complete wall network (`wall_network`).  
- `stitch_sheets` and `calibrate_east_sheet` are mandatory to assemble the plan before tracing rooms.  

**Alternative Explanations**  
- If `assembled_plan` were pre-supplied, `calibrate_east_sheet` and `stitch_sheets` might be skipped.  
- A different starting stock (e.g., missing `west_metric`) would require recalibrating both fragments.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Assemble Complete Floor-Plan Model

**Supported Rules**  
1. **Required Output Dependency**: The `complete_model` deliverable requires both `floor_slabs` (built via `build_floor_slabs`) and `walls_with_openings` (derived from `extrude_walls` → `wall_solids` → `cut_openings`).  
   - *Observation*: Trajectory R08 failed submission despite `floor_slabs` being present, indicating `walls_with_openings` were missing.  
   - *Applicability*: Confirmed by the rejection of `publish` when `walls_with_openings` were not in the inventory.  

2. **Processing Order Constraint**: `resolve_door_positions` (producing `door_positions`) must precede `cut_openings` to align openings with wall solids.  
   - *Observation*: `door_positions` were generated (step 5), but `cut_openings` was never executed.  
   - *Applicability*: `cut_openings` depends on `door_positions` and `wall_solids`, both of which were unproduced in R08.  

**Unresolved Cases**  
- **Alternative Paths**: Could `walls_with_openings` be derived without `extrude_walls`? Untested; the trajectory does not explore this.  
- **Resource Limits**: Whether `work_units` or `remaining_calls` could block `extrude_walls`/`cut_openings` is unconfirmed here.  

**Evidence-Ruled-Out Possibilities**  
- **Omission of Wall Processing**: The trajectory establishes that omitting `extrude_walls` and `cut_openings` definitively prevents `walls_with_openings`, which is critical for `complete_model`.  

**Cited Trajectory**  
- R08: Submission failed due to missing `walls_with_openings`, despite completing `floor_slabs` and `door_positions`.  

**Actionable Insight**  
To achieve `complete_model`, prioritize:  
1. `extrude_walls` (to generate `wall_solids`).  
2. `cut_openings` (using `door_positions` to produce `walls_with_openings`).  
3. Final `publish` only when both `floor_slabs` and `walls_with_openings` are confirmed.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Model Completion

**Supported Rule**:  
To deliver a complete floor-plan model with rooms and door openings, **extrude walls** → **resolve door positions** → **cut openings** → **trace rooms** → **build floor slabs** → **publish** is a valid sequence. This ensures wall solids are prepared before modifying them (cutting openings), rooms are defined before flooring, and all required artifacts (`walls_with_openings`, `floor_slabs`, `room_boundaries`) are present for publication.

**Observations from Trajectory R10**:  
- `extrude_walls` (producing `wall_solids`) was required before `cut_openings` (which needs wall solids as input).  
- `resolve_door_positions` (producing `door_positions`) was necessary to locate openings before cutting them.  
- `trace_rooms` (producing `room_boundaries`) preceded `build_floor_slabs`, aligning with the logical dependency of defining room geometry before creating slabs.  
- Publication succeeded only after all required outputs (`walls_with_openings`, `floor_slabs`, etc.) were confirmed in the inventory.

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: Alternative sequences (e.g., reordering `trace_rooms` and `build_floor_slabs`) or substituting tools (e.g., using `weld_endpoints` for wall network adjustments) were not explored in this trajectory.  
- **Ruled Out**: Repeating prior operations (e.g., rerunning `extrude_walls`) would void the candidate, as confirmed by the irreversible failure condition in the rules.  

**Limitations**:  
This rule applies to this instance’s specific deliverable (`complete_model`) and starting stock. Other configurations (e.g., missing `assembled_plan` or `split_axes`) may require different dependencies.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Room Floor Slab Generation Workflow

**Supported Rules & Applicability:**
- **Stitch Sheets First:** Assemble fragmented plans (`stitch_sheets`) before extracting geometric data. Observed in R12: Starting with `source_sheets` + `east_metric`/`west_metric` required `assembled_plan` for downstream operations.
- **Axis Processing Pipeline:**  
  `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms`  
  *R12 confirmed this sequence produced `room_boundaries`, a prerequisite for `build_floor_slabs`.*
- **Publish When Inventory Complete:** Submission (`publish`) succeeds only when `floor_slabs` and all required dependencies (e.g., `room_boundaries`, `wall_network`) are in `available_outputs`. R12 achieved this at step 6.

**Untested Possibilities vs. Ruled-Out Cases:**
- **Untested:** Could `resolve_door_positions` or `cut_openings` be deferred until after `floor_slabs`? Not confirmed here (no evidence of conflict).
- **Ruled Out:** No need for `calibrate_mosaic` or `build_wall_footprints` in this task. R12’s target (`floor_slabs`) did not require full wall modeling or mosaic calibration.

**Alternative Explanations:**  
The order of `split_intersections` and `weld_endpoints` might be reversed if junctions were already resolved in `source_sheets`, but R12’s success depended on the observed sequence. Reordering independent steps (e.g., `inspect` during processing) remains unvalidated.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Floor and Wall Construction Dependency

**Supported Rule**:  
To deliver a complete floor-plan model with rooms and door openings, **floor slabs must be built** (`build_floor_slabs`) and **walls with openings must be processed** (`cut_openings` after `extrude_walls`). These operations are required for the `complete_model` deliverable.

**Applicability**:  
- Observed in trajectory **R19**: The attempt to `publish` failed because the required outputs (`floor_slabs`, `walls_with_openings`) were never generated. The steps executed (e.g., `stitch_sheets`, `weld_endpoints`) prepared the plan but did not address floor or wall construction.  
- The `starting_stock` included `west_metric` but not `floor_slabs` or `walls_with_openings`, confirming these were missing.

**Unresolved Cases**:  
- **Untested possibility**: Could `extrude_walls` → `cut_openings` be sufficient for walls_with_openings without `build_floor_slabs`?  
- **Evidence rules out**: The failure to `publish` confirms that neither `floor_slabs` nor `walls_with_openings` were present in the inventory at submission.  

**Alternative Explanations**:  
- The `trace_rooms` tool might indirectly contribute to room boundaries, but it does not produce floor slabs.  
- `resolve_door_positions` (producing `door_positions`) was not used in R19, but it is a prerequisite for `cut_openings`.  

**Trajectory Reference**:  
- R19: `publish` rejected due to missing `floor_slabs` and `walls_with_openings` despite completing plan preparation steps.
</trajectory_skill>