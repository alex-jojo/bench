<trajectory_skill id="R08">


### Provisional Skill: Assemble Floor-Plan Model with Door Openings

**Supported Rules:**
- **Stitching fragments** (`stitch_sheets`) is required to assemble the base plan from `east_metric` and `west_metric` fragments.
- **Extracting and splitting wall axes** (`extract_wall_axes`, `split_intersections`) and **welding endpoints** (`weld_endpoints`) are necessary to form a coherent wall network (`wall_network`).
- **Resolving door positions** (`resolve_door_positions`) must precede wall extrusion to align openings with the model.
- **Tracing rooms** (`trace_rooms`) and **building floor slabs** (`build_floor_slabs`) are required for the structural components of the deliverable.

**Applicability:**
- The trajectory establishes that `assembled_plan`, `wall_network`, `door_positions`, and `floor_slabs` are intermediate steps toward the `complete_model`. However, **publication failed** because `walls_with_openings` (produced by `cut_openings`) and `wall_footprints` (produced by `build_wall_footprints`) were never generated. These are likely required for the `complete_model` deliverable.

**Unresolved Cases:**
- **Untested possibility:** The trajectory does not confirm whether `extrude_walls` (to create `wall_solids`) and `cut_openings` (to produce `walls_with_openings`) are required. The failure to publish may stem from missing these steps.
- **Evidence rules out:** The current inventory after step 7 lacks `walls_with_openings` and `wall_footprints`, which are likely prerequisites for publication. Reusing `door_positions` alone (from step 5) is insufficient without corresponding wall geometry.

**Trajectory Context:**
- **ID:** R08 (task_success: false)
- **Observations:** `floor_slabs` and `door_positions` were produced, but `walls_with_openings` and `wall_footprints` were absent. The submission tool (`publish`) was invoked prematurely. 

**Alternative Explanations:**
- The `complete_model` might require `wall_footprints` (not `walls_with_openings`) if openings are inferred from `room_boundaries` rather than explicit cutting. However, this contradicts the tool `cut_openings`'s purpose.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Wall Model Construction Workflow

**Supported Rules:**
- **Calibration and Assembly:** Calibrating east/west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching them (`stitch_sheets`) are required to produce an `assembled_plan`, which is foundational for wall-axis extraction.
- **Axis Processing:** Extracting wall axes (`extract_wall_axes`) and splitting intersections (`split_intersections`) must precede endpoint welding (`weld_endpoints`) to form a coherent `wall_network`.
- **Critical Dependency:** The failure at `build_wall_footprints` (step 7) suggests this operation **cannot** be executed directly after `wall_network`. Instead, **extruding walls** (`extrude_walls`) to generate `wall_solids` is likely a prerequisite for cutting openings.

**Observations:**
- The trajectory successfully completed calibration, assembly, axis extraction, and network formation (steps 1–6). These steps are confirmed as necessary for the task.
- The attempt to build wall footprints failed, indicating that `build_wall_footprints` is either **not required** or **must follow additional steps** (e.g., `extrude_walls`, `resolve_door_positions`) to produce valid `walls_with_openings`.

**Untested Possibility vs. Ruled-Out Actions:**
- **Untested:** Whether `extrude_walls` → `resolve_door_positions` → `cut_openings` is the correct sequence to achieve `walls_with_openings` (no evidence confirms or denies this in the trajectory).
- **Ruled Out:** Directly using `wall_network` (from step 6) as input for `build_wall_footprints` (step 7) is invalid, as it voided the candidate and ended the order.

**Unresolved Cases:**
- The exact dependency chain between `wall_network` and `walls_with_openings` remains unclear. Alternative paths (e.g., skipping `build_wall_footprints` entirely) are not tested here.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Wall Model Delivery (Trajectory R14)

**Supported Rules & Dependencies**  
1. **Preprocessing for Wall Network**:  
   - `split_intersections` (producing `split_axes`) must precede `weld_endpoints` (producing `wall_network`).  
   - Observed in steps 1→2, enabling wall endpoint joining.  

2. **Door Positioning Dependency**:  
   - `resolve_door_positions` (producing `door_positions`) is required before `cut_openings`.  
   - Confirmed in steps 3→7, as door coordinates are needed to cut openings in wall solids.  

3. **Room Boundaries for Footprints**:  
   - `trace_rooms` (producing `room_boundaries`) enables `build_wall_footprints`.  
   - Observed in steps 4→5, ensuring footprints align with enclosed spaces.  

4. **Extrusion Before Cutting**:  
   - `extrude_walls` (producing `wall_solids`) must occur before `cut_openings`.  
   - Steps 6→7 confirm this sequence for structural integrity.  

**Applicability**  
- **Required for `walls_with_openings`**: The chain `split_intersections → weld_endpoints → resolve_door_positions → trace_rooms → build_wall_footprints → extrude_walls → cut_openings` is necessary.  
- **Submission Condition**: `publish` is valid only when `walls_with_openings` is in inventory (step 8).  

**Unresolved Cases**  
- **Alternative Paths**: No evidence rules out reordering `stitch_sheets` or `calibrate_mosaic` (not used here).  
- **Resource Constraints**: Unclear if `work_units` depletion (from 12→5) affects generalizability.  

**Evidence-Based Exclusions**  
- **Irrelevant Steps**: `build_floor_slabs` and `calibrate_east/west_sheet` were unused, as the target was wall model delivery, not floor or calibration.  

**Trajectory Citations**  
- Observed in R14: All steps 1–8 succeeded, with `process_score` incrementing to 1.0 upon valid `publish`.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules (Confirmed by Trajectory R16):**  
- **`weld_endpoints` → `wall_network`** must precede wall-related operations (e.g., `build_wall_footprints`, `extrude_walls`) to establish connected wall structures.  
- **`resolve_door_positions` → `door_positions`** is required before `cut_openings` to ensure openings align with model coordinates.  
- **`trace_rooms` → `room_boundaries`** is necessary for defining spatial enclosures before building floors (`build_floor_slabs`).  
- **`build_floor_slabs` and `cut_openings`** are final steps for deliverables, requiring prior completion of wall solids (`wall_solids`).  
- **Publication** requires all artifacts: `floor_slabs`, `walls_with_openings`, and `room_boundaries` (implied by trajectory steps).  

**Applicability:**  
This sequence applies when starting with `assembled_plan`, `split_axes`, and `wall_axes` (as in R16's starting_stock). The order ensures dependencies (e.g., wall network before extrusion) are met.  

**Unresolved Cases:**  
- Untested: Whether `calibrate_mosaic` or `calibrate_east/west_sheet` could be omitted if `assembled_plan` is already metric-aligned.  
- Evidence rules out: Reusing `wall_axes` directly for `extrude_walls` without `weld_endpoints` (trajectory R16 voided no steps, implying dependency on `wall_network`).  

**Alternative Explanations:**  
Other trajectories might reorder `trace_rooms` and `resolve_door_positions` if door data is precomputed. However, R16 confirms the above workflow as valid.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Sequential Processing**:  
   - *build_floor_slabs* must precede *extrude_walls* (observed in R18: floor slabs created before wall solids).  
   - *resolve_door_positions* must precede *cut_openings* (door positions resolved before openings were cut in R18).  

2. **Inventory Dependencies**:  
   - *build_wall_footprints* is required to generate *wall_solids* (R18 used wall_footprints → extrude_walls → walls_with_openings).  
   - *assembled_plan* and *wall_network* (from starting_stock) bypass the need for *stitch_sheets* or *weld_endpoints*.  

3. **Publication Requirements**:  
   - *walls_with_openings* and *floor_slabs* are mandatory for *publish* (R18 submitted after both were confirmed).  

**Applicability**  
- This sequence applies when starting_stock includes *assembled_plan*, *wall_network*, and *room_boundaries* (as in R18).  
- *calibrate_east_sheet*/*calibrate_west_sheet* are unnecessary if *east_metric*/*west_metric* are already present.  

**Unresolved Cases**  
- **Untested Possibility**: Could *trace_rooms* or *split_intersections* be skipped if *room_boundaries* and *split_axes* are already in starting_stock?  
- **Evidence-Ruled Out**: *stitch_sheets* is redundant if *assembled_plan* is preloaded (as in R18).  

**Cited Trajectory**  
- R18: Confirmed steps [build_floor_slabs → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → publish] with task_success = true.  

**Alternative Explanations Preserved**  
- Other paths (e.g., using *split_intersections* instead of preloaded *split_axes*) are not invalidated by this trajectory.
</trajectory_skill>