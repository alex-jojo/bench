<trajectory_skill id="R03">


### Provisional Skill: Room Floor Slab Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms (`floor_slabs`), the following sequence is required:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to resolve crossings in axes.  
3. **Weld endpoints** (`weld_endpoints`) to form connected wall networks (`wall_network`).  
4. **Trace rooms** (`trace_rooms`) to identify room boundaries (`room_boundaries`).  
5. **Build floor slabs** (`build_floor_slabs`) using room boundaries as input.  
6. **Publish** (`publish`) when `floor_slabs` is confirmed in inventory.  

**Applicability:**  
This workflow applies when the starting inventory includes `assembled_plan` and `metric_mosaic` (as in trajectory R03). The steps rely on processing wall geometry before slab generation, ensuring room boundaries are derived from a resolved wall network.  

**Unresolved Cases:**  
- **Untested possibilities:** Could `calibrate_east_sheet`/`calibrate_west_sheet` or `extrude_walls` be bypassed if `metric_mosaic` already encodes sufficient spatial data?  
- **Evidence rules out:** Directly building `floor_slabs` without prior `trace_rooms` (as `room_boundaries` are explicitly required for slab placement).  

**Observations from R03:**  
- All steps earned reward 1, confirming their necessity for task success.  
- `process_score` incremented with each required operation, validating the sequence.  
- Final submission succeeded only after `floor_slabs` was confirmed in inventory.  

**Alternative Explanations:**  
Other trajectories might bypass `split_intersections` if axes are pre-resolved, or use `stitch_sheets` to derive `assembled_plan` first. However, R03’s success confirms this specific dependency chain for the given starting stock.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Floor-Plan Model Assembly Workflow

**Supported Rules:**  
1. **Room Boundary Identification First:** `trace_rooms` must precede floor slab construction (`build_floor_slabs`) to define spatial boundaries for flooring.  
2. **Wall Network to Solids Pipeline:** `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` is required to generate walls with openings.  
3. **Publication Dependency:** `publish` is only valid when `floor_slabs`, `walls_with_openings`, and `assembled_plan` are confirmed in inventory.  

**Applicability:**  
- Observed in trajectory **R12** (successful outcome).  
- Starting_stock included `wall_network`, which enabled `extrude_walls` without prior `build_wall_footprints` (suggesting `wall_network` may implicitly satisfy wall footprint requirements).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `split_intersections` or `weld_endpoints` have been used to refine wall axes/network before extrusion? (Not required in this case but not ruled out.)  
- **Evidence-Ruled Out:** Reusing `source_sheets` directly for publication is invalid, as `assembled_plan` and `metric_mosaic` were required for acceptance.  

**Alternative Explanations:**  
- The `wall_network` in starting_stock might have been generated via unstated prior steps (e.g., `stitch_sheets` + `split_intersections`).  
- `resolve_door_positions` could theoretically precede `cut_openings`, but this trajectory confirms the observed order as valid.  

**Caveat:** This sequence is provisional; dependencies may vary across instances.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Floor Slab Delivery Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms (`floor_slabs`), **weld endpoints** (`weld_endpoints`) must first generate a wall network (`wall_network`), then **trace rooms** (`trace_rooms`) must identify room boundaries (`room_boundaries`), and finally **build floor slabs** (`build_floor_slabs`) can be executed. Submission via `publish` is valid only when `floor_slabs` is confirmed in inventory.

**Applicability:**  
- **Trajectory R15** confirms this sequence:  
  - `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish`  
  - Starting stock included `wall_axes` and `split_axes`, but `wall_network` was explicitly required for `trace_rooms`.  
  - `floor_slabs` was the sole required output for acceptance.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `trace_rooms` bypass `weld_endpoints` if `wall_network` already existed in starting_stock?  
- **Ruled Out:** `calibrate_east_sheet`/`calibrate_west_sheet` were unused here, but their outputs (`east_metric`, `west_metric`) are unrelated to `floor_slabs`.  

**Alternative Explanations Preserved:**  
- The dependency chain assumes `wall_network` is mandatory for `trace_rooms`. If `wall_network` could be derived from `wall_axes` directly (without `weld_endpoints`), this would be an alternative path. However, R15’s success depends on the explicit use of `weld_endpoints`.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Floor Slab Construction Dependency

**Supported Rule:**  
To deliver room floor slabs (`floor_slabs`), the `build_floor_slabs` tool must be executed after room boundaries are defined. The trajectory **R16** demonstrates that even with `room_boundaries` in starting_stock and completed operations like `extrude_walls` and `cut_openings`, the required output `floor_slabs` was absent, leading to `publish` rejection. This establishes that `build_floor_slabs` is a mandatory, untested prerequisite for the deliverable.

**Applicability:**  
- **Confirmed:** The failure in **R16** rules out completing the task without explicitly calling `build_floor_slabs`.  
- **Untested:** Whether `build_floor_slabs` depends on additional unmentioned inputs (e.g., `wall_solids` or `room_boundaries` refinement) remains unresolved.  

**Observations from R16:**  
- `floor_slabs` was never produced despite `room_boundaries` being present.  
- The final `publish` attempt failed because the required output was missing, confirming the necessity of `build_floor_slabs`.  

**Unresolved Cases:**  
- No evidence confirms or denies if `build_floor_slabs` requires `wall_solids` or `walls_with_openings` as inputs.  
- Alternative paths (e.g., bypassing `extrude_walls`) are untested.  

**Actionable Insight:**  
Always verify `floor_slabs` is explicitly generated via `build_floor_slabs` before submission, even if intermediate steps like `extrude_walls` or `cut_openings` succeed.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Floor-Plan Model Completion

**Supported Rule**:  
To deliver a complete floor-plan model with rooms, walls, and door openings, the sequence `extrude_walls → resolve_door_positions → cut_openings → publish` is effective when starting from an inventory containing `assembled_plan`, `floor_slabs`, `wall_network`, and `split_axes`. This chain produces `walls_with_openings`, which, combined with pre-existing `floor_slabs`, satisfies the required output `complete_model`.

**Applicability**:  
- **Observations**: Trajectory **R19** confirmed that `extrude_walls` (generating `wall_solids`), `resolve_door_positions` (producing `door_positions`), and `cut_openings` (yielding `walls_with_openings`) were necessary to fulfill the deliverable. The `publish` step succeeded only after all required artifacts were present.  
- **Inventory Context**: Pre-existing `assembled_plan`, `floor_slabs`, and `wall_network` (from `starting_stock`) eliminated the need for calibration, stitching, or room-tracing steps.  

**Unresolved Cases**:  
- **Untested Possibilities**: Alternative paths (e.g., reusing `wall_footprints` instead of `extrude_walls`) or different orderings of `resolve_door_positions` and `cut_openings` are not ruled out by this evidence.  
- **Constraints**: This rule applies only when `assembled_plan`, `floor_slabs`, and `wall_network` are already present. If these are missing, calibration (`calibrate_east_sheet`, `calibrate_west_sheet`, `stitch_sheets`) or room-tracing (`trace_rooms`) might be required.  

**Caveat**: A single trajectory cannot establish universal dependencies. This skill is provisional and context-specific to the starting_stock of **R19**.
</trajectory_skill>