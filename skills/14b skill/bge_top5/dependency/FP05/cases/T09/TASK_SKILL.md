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

<trajectory_skill id="R07">


### Provisional Skill: Floor Slab Construction Workflow

**Supported Rules**  
1. **Calibration and Assembly**: To prepare for floor slab generation, calibrate both east and west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitch them into an assembled plan (`stitch_sheets`).  
2. **Wall Axis Extraction**: Extract wall axes from the assembled plan (`extract_wall_axes`) to define structural boundaries.  

**Applicability**  
- These steps are necessary but **insufficient** for delivering `floor_slabs`. The trajectory `R07` failed at publication because `floor_slabs` were never generated.  
- **Missing dependencies**: The workflow requires additional steps to derive room boundaries (e.g., `split_intersections`, `weld_endpoints`, `trace_rooms`) before invoking `build_floor_slabs`.  

**Unresolved Cases**  
- **Untested possibility**: Whether `extract_wall_axes` alone is sufficient for downstream operations (e.g., does `split_intersections` require `wall_axes`?).  
- **Evidence rules out**: Publishing without `floor_slabs` in inventory (observed in `R07` step 4).  

**Alternative Explanations**  
- The failure in `R07` may stem from incomplete processing of wall networks or room boundaries, not the calibration/assembly steps themselves.  

**Cited Trajectory**  
- `R07`: Steps 1–3 completed calibration and axis extraction but omitted `build_floor_slabs` and room boundary derivation.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Floor Slab Construction Workflow

**Established Rules (from trajectory R12):**  
- **`split_intersections` → `split_axes`** is required before **`weld_endpoints` → `wall_network`** to form coherent wall connections.  
- **`wall_network`** and **`wall_axes`** (from starting_stock) are prerequisites for **`build_wall_footprints` → `wall_footprints`**.  
- **`trace_rooms` → `room_boundaries`** depends on **`wall_footprints`** and **`assembled_plan`** (from starting_stock).  
- **`build_floor_slabs` → `floor_slabs`** requires **`room_boundaries`** and **`wall_footprints`** as inputs.  

**Untested Possibilities:**  
- Whether **`split_intersections`** could be omitted if **`wall_axes`** (from starting_stock) already contains split data.  
- If **`weld_endpoints`** could be replaced by **`stitch_sheets`** (if `assembled_plan` implies endpoint alignment).  

**Ruled Out in This Case:**  
- **`calibrate_east_sheet`**/**`calibrate_west_sheet`** (already in starting_stock) are unnecessary for floor slab delivery.  
- **`extrude_walls`**/**`cut_openings`** are irrelevant to this task’s target of room floors.  

**Alternative Explanations Preserved:**  
- The dependency graph assumes **`assembled_plan`** implicitly includes room geometry; this may not hold in cases where **`stitch_sheets`** is required.  
- **`trace_rooms`** might alternatively depend on **`wall_network`** instead of **`wall_footprints`** in other configurations.  

**Submission Triggers:**  
- Only after **`floor_slabs`** is confirmed in available_outputs, alongside **`assembled_plan`** and **`room_boundaries`** (from starting_stock).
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

<trajectory_skill id="R19">


### Provisional Skill: Floor-Plan Model Completion Workflow

**Supported Rules:**
- To deliver a complete floor-plan model (`complete_model`), **both** `floor_slabs` and `walls_with_openings` must be present in the confirmed inventory before submission.
- The sequence `calibrate_east_sheet → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints` prepares the structural framework but does **not** satisfy publication requirements alone (observed in trajectory R19, step 6: `publish` failed despite completing these steps).

**Applicability:**
- This rule applies when the target is `complete_model` and the starting_stock includes only partial components (e.g., `source_sheets`, `west_metric` in R19). Missing dependencies like `floor_slabs` and `walls_with_openings` must be explicitly generated via `build_floor_slabs` and `cut_openings` (which require `wall_solids` and `door_positions`, respectively).

**Unresolved Cases:**
- Whether `trace_rooms` or `build_wall_footprints` are required for `floor_slabs`/`walls_with_openings` (not tested in R19).
- If `metric_mosaic` (from `calibrate_mosaic`) is ever required for publication (not tested in R19).

**Evidence:**
- Trajectory R19 failed at step 6 (`publish`) because `floor_slabs` and `walls_with_openings` were absent despite completing structural preparation steps.
- The evidence **rules out** publication before generating `floor_slabs` and `walls_with_openings` but does **not test** alternative orders involving `trace_rooms` or `build_wall_footprints`.
</trajectory_skill>