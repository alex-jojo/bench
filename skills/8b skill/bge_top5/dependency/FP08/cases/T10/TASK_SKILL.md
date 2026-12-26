<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution Dependency  
**Supported Rule**: To deliver door positions (`door_positions`), the sequence must include calibrating the assembled mosaic (`calibrate_mosaic`), extracting wall axes (`extract_wall_axes`), splitting intersections (`split_intersections`), welding endpoints into a network (`weld_endpoints`), building wall footprints (`build_wall_footprints`), and tracing rooms (`trace_rooms`) before resolving door positions via `resolve_door_positions`.  

**Applicability**: This order is validated in trajectory `R01` (FP08), where these steps incrementally build prerequisites for door position calculation. The final `publish` step succeeds only after `door_positions` is generated, confirming its necessity.  

**Unresolved Cases**:  
- **Alternative Paths**: Could `resolve_door_positions` be executed earlier if wall network data (`wall_network`) is precomputed? The evidence does not test this, so it remains untested.  
- **Tool Redundancy**: Steps like `stitch_sheets` (producing `assembled_plan`) are included in starting_stock, but their role in this task is indirect. Their inclusion may depend on instance-specific requirements.  

**Observations**:  
- **Confirmed**: `door_positions` requires wall network and room boundaries as inputs (steps 4–6).  
- **Rules Out**: Skipping `weld_endpoints` or `trace_rooms` would void the dependency chain, as seen in the irreversible failure of repeated operations.  
- **Single-Example Limitation**: This trajectory does not establish universal rules; other instances may vary.  

**Citation**: Trajectory `R01` (FP08) demonstrates this sequence as successful, with `process_score` reaching 1.0 upon publication.
</trajectory_skill>

<trajectory_skill id="R10">


### Skill: Floor and Wall Assembly with Door Openings  
**Supported Rules**:  
1. **Trace rooms first** to establish room boundaries (`trace_rooms → room_boundaries`), which is a prerequisite for building floor slabs (`build_floor_slabs`).  
2. **Build floor slabs** (`build_floor_slabs`) after tracing rooms to ensure floors align with room boundaries.  
3. **Resolve door positions** (`resolve_door_positions`) using wall solids or network (`wall_solids`/`wall_network`) from starting stock, then **cut openings** (`cut_openings`) to apply door positions to walls.  
4. **Publish** only when all components (`floor_slabs`, `walls_with_openings`, `assembled_plan`, `metric_mosaic`) are present.  

**Applicability**:  
- Valid for workflows where `wall_solids`/`wall_network` and `assembled_plan` are pre-existing (as in this instance).  
- Requires `room_boundaries` for floor slab construction and `door_positions` to guide openings.  

**Unresolved Cases**:  
- **Alternative order**: Could `resolve_door_positions` precede `trace_rooms`? Evidence rules this out here, as `room_boundaries` was needed for floor slabs, which were built before door positions.  
- **Missing calibration**: The `metric_mosaic` from starting stock bypasses needing `calibrate_east_sheet`/`calibrate_west_sheet`, but this may not apply to all instances.  

**Citation**: Trajectory `R10` (FP08) demonstrates this sequence achieving a successful publication (`task_success: true`).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Sequential Wall and Floor Construction with Door Integration

**Supported Rules:**  
1. **Wall Network Foundation:** `weld_endpoints` must precede wall construction to form a continuous network (`wall_network`).  
2. **Wall Extrusion Dependency:** `extrude_walls` requires `wall_footprints` (built via `build_wall_footprints`) and `wall_network` to generate `wall_solids`.  
3. **Room Boundaries:** `trace_rooms` depends on existing walls (`wall_solids`) to define `room_boundaries`.  
4. **Floor Integration:** `build_floor_slabs` is executed after walls and rooms are defined to avoid conflicts.  
5. **Door Workflow:** `resolve_door_positions` and `cut_openings` must occur after `wall_solids` are created to ensure openings align with structural walls.  

**Observations Establish:**  
- The trajectory confirms that `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` is a valid sequence.  
- `publish` succeeds only when all outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) are present.  

**Untested Possibilities:**  
- **Alternative Order:** Building floors (`build_floor_slabs`) before walls might conflict with wall extrusion, but the evidence here rules this out as walls are prerequisite for floors.  
- **Skipping Door Steps:** Omitting `resolve_door_positions` would prevent `cut_openings`, but the trajectory shows both are required for the final model.  

**Unresolved Cases:**  
- The role of `split_intersections` or `calibrate_*` tools is not tested here, as they were not used in the successful trajectory.  
- Whether `metric_mosaic` or `assembled_plan` influence wall/floor alignment remains unverified.  

**Applicability:**  
This skill applies to work orders requiring integrated wall/floor models with door openings, provided starting stock includes `assembled_plan`, `split_axes`, and `wall_axes`.  

**Citation:** Trajectory R13 (FP08) validates the sequence, with `process_score` reaching 1.0 upon publication.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Constructing a Complete Floor-Plan Model  
**Supported Rules:**  
1. **Sequential Dependency:** To achieve the `complete_model` deliverable, the following operations must be executed in this order:  
   - `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish`.  
   - This sequence ensures wall solids (`wall_solids`) are available for room boundary tracing (`room_boundaries`), floor slabs (`floor_slabs`) are built, door positions (`door_positions`) are resolved, and openings are cut (`walls_with_openings`) before final publication.  

2. **Intermediate Outputs as Prerequisites:**  
   - `wall_solids` (from `extrude_walls`) is required for `trace_rooms` and subsequent steps.  
   - `room_boundaries` (from `trace_rooms`) and `floor_slabs` (from `build_floor_slabs`) are critical for validating the completeness of the model.  
   - `door_positions` (from `resolve_door_positions`) and `walls_with_openings` (from `cut_openings`) are necessary for the final `complete_model`.  

**Applicability:**  
This workflow applies to instances where the starting stock includes `assembled_plan`, `metric_mosaic`, `wall_axes`, `wall_network`, and `wall_footprints` (as in trajectory R16). It assumes the target deliverable requires full-height walls, room boundaries, floor slabs, and door openings.  

**Unresolved Cases:**  
- **Alternative Sequences:** A different order (e.g., building floors before extruding walls) might fail due to missing dependencies (e.g., `wall_solids` required for `trace_rooms`). However, this trajectory does not test such alternatives.  
- **Variability in Inputs:** If starting stock lacks `wall_network` or `split_axes`, the workflow might require additional steps (e.g., `weld_endpoints` or `split_intersections`), which are not tested here.  

**Citations:**  
- Trajectory R16 shows all steps succeed with the stated order, achieving a `process_score` of 1.0 and `task_success`: `true`.  
- Observations confirm each step’s output is critical for the next (e.g., `wall_solids` enables `trace_rooms`, and `door_positions` enables `cut_openings`).  

**Note:** This skill is provisional and applies only to the conditions observed in R16. Other workflows may require adjustments based on differing starting stocks or deliverable requirements.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Floor Slabs First**: `build_floor_slabs` must precede wall extrusion to establish foundational elements.  
2. **Wall Extrusion Before Openings**: `extrude_walls` generates `wall_solids`, which are prerequisites for `cut_openings`.  
3. **Door Position Resolution**: `resolve_door_positions` must occur before `cut_openings` to define opening locations.  
4. **Publication Dependency**: `publish` requires all artifacts (`floor_slabs`, `wall_solids`, `walls_with_openings`, `assembled_plan`, etc.) to be present.  

**Observations Establish**:  
- The trajectory successfully completes all required operations in the order: `build_floor_slabs` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
- The process score increments linearly (0.2 → 1.0), confirming each step was valid and contributed to the final deliverable.  
- The final `publish` action was accepted (`task_success`: `true`), validating the sequence as sufficient for the target output.  

**Untested Possibilities**:  
- **Calibration Steps**: The trajectory omitted `calibrate_east_sheet`, `calibrate_west_sheet`, and `stitch_sheets`, which were not required since `assembled_plan` and `metric_mosaic` were already in the starting stock. This suggests calibration may be context-dependent.  
- **Alternative Ordering**: Could `resolve_door_positions` be performed after `cut_openings`? The evidence rules this out here, as `cut_openings` depends on door positions.  

**Unresolved Cases**:  
- The role of `split_intersections` or `extract_wall_axes` is untested in this instance, as they were not used. Their necessity depends on whether wall networks or axes require splitting/extracting.  
- The absence of `calibrate_mosaic` implies that metric calibration might not be mandatory if `metric_mosaic` is already available.  

**Applicability**: This skill applies to workflows where the starting stock includes `assembled_plan`, `metric_mosaic`, and `wall_network`, and where door openings are defined via resolved positions. It does not establish universal rules, as other trajectories may require calibration or different step orders.
</trajectory_skill>