<trajectory_skill id="R05">


### Provisional Skill: Wall Opening Fabrication Sequence

**Supported Rule**:  
To deliver `walls_with_openings`, the required sequence is:  
1. **Build wall footprints** (`build_wall_footprints`)  
2. **Extrude walls** (`extrude_walls`) to create `wall_solids`  
3. **Resolve door positions** (`resolve_door_positions`)  
4. **Cut openings** (`cut_openings`)  

**Applicability**:  
- Confirmed by trajectory **R05**, where these steps succeeded with no voided candidates.  
- Starting stock included `wall_network` and `split_axes`, but `wall_solids` and `door_positions` were explicitly required for `cut_openings`.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled out**: Calibration of fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or stitching sheets (`stitch_sheets`) were unnecessary here, as `assembled_plan` was already in starting_stock.  
- **Untested**: Whether `trace_rooms` or `build_floor_slabs` could be omitted in other cases (not required for `walls_with_openings`).  

**Alternative Explanations**:  
- If `wall_solids` were missing, `extrude_walls` would be mandatory. If `door_positions` were absent, `resolve_door_positions` would be required. This trajectory does not confirm dependencies beyond the observed path.  

**Observations**:  
- Trajectory **R05** validates the sequence but does not establish it as universally required (e.g., `build_wall_footprints` might be redundant if `wall_network` sufficed).  
- Submission via `publish` was valid only after `walls_with_openings` was confirmed in available_outputs.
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

<trajectory_skill id="R14">


### Provisional Skill: Wall Model Construction Workflow

**Supported Rules**  
In the trajectory `R14`, successful delivery of `walls_with_openings` required completing these operations in sequence:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to resolve crossings in the plan.  
3. **Weld endpoints** (`weld_endpoints`) to form a connected wall network.  
4. **Build wall footprints** (`build_wall_footprints`) to establish base geometry.  
5. **Extrude walls** (`extrude_walls`) to create full-height solids.  
6. **Resolve door positions** (`resolve_door_positions`) to map openings.  
7. **Cut openings** (`cut_openings`) to finalize wall geometry.  

**Applicability**  
This sequence was effective when starting with `assembled_plan`, `east_metric`, and `west_metric` (as in `R14`). The `publish` tool could only be used after confirming `walls_with_openings` in the inventory.  

**Unresolved Cases**  
- **Untested possibilities**: Alternative orders (e.g., `stitch_sheets` before `extract_wall_axes`) or parallel processing of calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`) are not ruled out.  
- **Evidence rules out**: Repeating operations (e.g., re-running `extrude_walls`) would void the candidate, as confirmed by the irreversible failure condition in the tool specs.  

**Observations**  
- Trajectory `R14` achieved `task_success` by strictly following the above workflow.  
- The `process_score` increased incrementally with each required operation, confirming their necessity for publication.  

**Alternative Explanations**  
Other paths might exist if intermediate outputs like `room_boundaries` or `floor_slabs` were required, but these were not needed for the `walls_with_openings` target in this case.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Wall Model Construction with Openings

**Supported Rule**:  
To deliver `walls_with_openings`, the workflow must include:  
1. **Build wall footprints** (`build_wall_footprints` → `wall_footprints`)  
2. **Extrude walls** (`extrude_walls` → `wall_solids`)  
3. **Resolve door positions** (`resolve_door_positions` → `door_positions`)  
4. **Cut openings** (`cut_openings` → `walls_with_openings`)  

**Applicability**:  
- The trajectory (R17) failed publication because `walls_with_openings` was never produced.  
- Observed steps (`calibrate_west_sheet`, `stitch_sheets`, `extract_wall_axes`, `split_intersections`) generated `assembled_plan` and `split_axes` but did not address wall construction or openings.  
- Starting stock included `east_metric` and `source_sheets`, but `wall_footprints` (required for extrusion) was missing.  

**Untested Possibility**:  
- If `build_wall_footprints` had been executed first, followed by `extrude_walls` and `resolve_door_positions`, `cut_openings` might have succeeded.  

**Evidence-Ruled-Out Cases**:  
- Calibration steps (`calibrate_west_sheet`, `stitch_sheets`) alone cannot fulfill the deliverable.  
- Axis extraction (`extract_wall_axes`, `split_intersections`) does not contribute to `walls_with_openings`.  

**Alternative Explanations**:  
- The trajectory may have conflated plan calibration with wall modeling, but the required outputs for publication depend on wall solids and openings, not plan geometry.  

**Trajectory ID**: R17  
**Observation**: Publication failed due to missing `walls_with_openings` in inventory.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Wall Model Construction Workflow

**Supported Rules**  
1. **Sequential Processing for Wall Network**:  
   - *split_intersections* → *weld_endpoints* → *build_wall_footprints* → *extrude_walls*  
   - These steps establish wall geometry and structure, confirmed by the trajectory's successful execution (steps 1–4).  

2. **Opening Integration**:  
   - *resolve_door_positions* (requires *wall_solids*) → *cut_openings* (produces *walls_with_openings*)  
   - Observed in steps 5–6, this sequence ensures openings are accurately placed and cut.  

3. **Submission Dependency**:  
   - *publish* is valid only when *walls_with_openings* is in inventory (step 7).  

**Applicability**  
- This workflow applies to work orders requiring "walls with scheduled openings" when starting_stock includes *assembled_plan*, *wall_axes*, and fragment calibrations (*east_metric*, *west_metric*).  

**Unresolved Cases**  
- **Alternative Sequences**: Could *build_wall_footprints* precede *split_intersections* if wall footprints are already defined? Unconfirmed—this trajectory assumes *split_intersections* first.  
- **Redundancy Checks**: No evidence rules out reusing *wall_network* from prior steps, but starting_stock did not include it here.  

**Observations**  
- Trajectory **R18** validates the sequence: splitting axes → welding endpoints → extruding walls → resolving door positions → cutting openings → publishing.  
- *process_score* progression (0.14 → 1.0) confirms all required operations were completed with no voided candidates.  

**Untested Possibility**  
- Whether *calibrate_mosaic* (producing *metric_mosaic*) is optional if *assembled_plan* is already provided. The evidence does not address this.
</trajectory_skill>