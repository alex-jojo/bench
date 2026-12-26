<trajectory_skill id="R02">


### Provisional Skill: Floor Slab Construction Workflow

**Supported Rule**:  
To deliver floor slabs for enclosed rooms (`floor_slabs`), the following sequence is required:  
1. **Stitch fragments** (`stitch_sheets`) to assemble the plan.  
2. **Extract wall axes** (`extract_wall_axes`), **split intersections** (`split_intersections`), and **weld endpoints** (`weld_endpoints`) to form a coherent wall network.  
3. **Build wall footprints** (`build_wall_footprints`) and **trace room boundaries** (`trace_rooms`) to define spatial enclosures.  
4. Finally, **construct floor slabs** (`build_floor_slabs`) using the traced room boundaries.  

**Applicability**:  
This workflow was confirmed in trajectory **R02** (observed in steps 1–7). The `floor_slabs` output was achieved only after completing all preceding operations, which established room boundaries as a prerequisite.  

**Unresolved Cases**:  
- **Untested possibilities**: Alternative paths (e.g., reordering `split_intersections` and `weld_endpoints`) or shortcuts (e.g., skipping `trace_rooms` if room boundaries are pre-defined) are not ruled out by this evidence.  
- **Evidence rules out**: Direct construction of `floor_slabs` without first tracing room boundaries (`trace_rooms`), as this step was mandatory in the successful trajectory.  

**Note**: A single trajectory cannot confirm universal dependencies. Future tasks should verify if `trace_rooms` is strictly necessary or if other methods (e.g., using `wall_network` directly) could substitute it.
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

<trajectory_skill id="R18">


### Provisional Skill: Floor Slab Production Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms, the sequence **weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs** is effective when:  
- `wall_axes` and `split_axes` are already available (from starting_stock).  
- `assembled_plan` and metric calibrations (`east_metric`, `west_metric`) are preprocessed.  

**Applicability:**  
This workflow was successful in trajectory **R18** (task_success: true). The required output `floor_slabs` was generated after creating `room_boundaries` via `trace_rooms`, which depends on `wall_footprints` (from `build_wall_footprints`) and a connected wall network (from `weld_endpoints`).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `trace_rooms` bypass `build_wall_footprints` if `wall_network` alone suffices?  
- **Evidence-Ruled Out:** Repeating prior steps (e.g., re-running `weld_endpoints`) would void the candidate, as confirmed by the irreversible_failure=false status and inventory tracking.  

**Alternative Explanations Preserved:**  
- The order of `weld_endpoints` and `build_wall_footprints` might be flexible if `wall_network` and `wall_footprints` are independent.  
- `split_axes` and `wall_axes` in starting_stock may have been sufficient for `trace_rooms`, but this was not tested.  

**Cited Trajectory:** R18 (steps 1–5).
</trajectory_skill>