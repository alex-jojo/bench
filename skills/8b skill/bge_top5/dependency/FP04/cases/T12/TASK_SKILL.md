<trajectory_skill id="R03">


### Skill: Sequential Processing for Floor Slabs  
**Supported Rules**:  
1. **Dependent Operations**: To produce `floor_slabs`, the following steps must be executed in sequence:  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`.  
   This chain establishes wall axes, resolves intersections, forms a wall network, identifies rooms, and finally constructs floor slabs.  
2. **Starting Stock Utilization**: The initial outputs `assembled_plan`, `metric_mosaic`, and `source_sheets` are prerequisites for calibrating and tracing rooms.  
3. **Publication Requirement**: `publish` must be called **only after** `floor_slabs` is generated, as confirmed by the terminal `publication_accepted` outcome.  

**Applicability**:  
Valid for work orders requiring `floor_slabs` as the deliverable, provided the starting stock includes `assembled_plan`, `metric_mosaic`, and `source_sheets`.  

**Unresolved Cases**:  
- **Alternative Paths**: The trajectory does not test whether `trace_rooms` is strictly necessary (e.g., could `build_floor_slabs` bypass room boundaries?).  
- **Tool Redundancy**: The absence of `calibrate_east_sheet`/`calibrate_west_sheet` in this workflow suggests they are irrelevant for floor slab generation, but this requires further validation.  

**Citations**:  
- Trajectory `R03` demonstrates the sequence leading to a successful `floor_slabs` delivery.  
- Observations confirm each step adds critical outputs (e.g., `wall_network`, `room_boundaries`) required for subsequent operations.  
- The `process_score` increments linearly with each step, reinforcing dependency order.
</trajectory_skill>

<trajectory_skill id="R09">


### Skill: Floor-Plan Completion Sequence  
**Supported Rule**: To achieve a valid `complete_model`, the following steps must be executed in sequence:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to resolve axis crossings.  
3. **Weld endpoints** (`weld_endpoints`) to form a coherent wall network.  
4. **Trace rooms** (`trace_rooms`) to identify enclosed spaces.  
5. **Build floor slabs** (`build_floor_slabs`) for base surfaces.  
6. **Resolve door positions** (`resolve_door_positions`) to locate openings.  
7. **Extrude walls** (`extrude_walls`) to create full-height wall solids.  
8. **Cut openings** (`cut_openings`) to integrate door/doorway positions.  

**Applicability**: This sequence is required when starting stock includes `assembled_plan`, `metric_mosaic`, and `source_sheets`, and the target deliverable is `complete_model`.  

**Unresolved Case**: The trajectory failed to include steps 7 and 8 (extrude walls, cut openings), leading to publication rejection. This rules out the possibility that steps 1–6 alone suffice for `complete_model`. However, the absence of `walls_with_openings` in the final inventory confirms that these steps are mandatory.  

**Observation**: The trajectory’s `process_score` (0.6) reflects partial progress, but the final `publish` action failed due to missing required outputs. This validates that steps 7 and 8 are critical and untested in this instance.  

**Citation**: Trajectory `R09` (FP04) demonstrates that omitting wall extrusion and opening cuts voids the deliverable, even if other steps are completed.
</trajectory_skill>

<trajectory_skill id="R11">


### Skill: Floor Slab Construction Workflow  
**Supported Rules**:  
1. **Wall Network Formation**: `weld_endpoints` must precede room boundary identification to establish a coherent wall network (`wall_network`).  
2. **Room Boundary Extraction**: `trace_rooms` requires a validated wall network and assembled plan (`assembled_plan`) to define enclosed spaces (`room_boundaries`).  
3. **Floor Slab Generation**: `build_floor_slabs` depends on room boundaries and metric calibration (`metric_mosaic`) to produce valid outputs.  
4. **Publication Dependency**: `publish` necessitates all required outputs (`floor_slabs`) and confirmed inventory alignment.  

**Applicability**:  
- Validated in trajectory **R11** (FP04) where the sequence `weld_endpoints → trace_rooms → build_floor_slabs → publish` achieved a successful task success (`task_success`: `true`).  
- The process score incrementally increased (0.25 → 0.75 → 1.0), confirming each step’s necessity.  

**Unresolved Cases**:  
- **Alternative Order**: Could `trace_rooms` be executed before `weld_endpoints`? The evidence does not test this, but the observed success implies dependency on wall network integrity.  
- **Missing Inputs**: If `metric_mosaic` were absent, `build_floor_slabs` would fail, but this scenario is untested.  

**Caveats**:  
- This sequence is derived from a single successful trajectory and cannot guarantee universal applicability.  
- Other workflows (e.g., using `extract_wall_axes` or `split_intersections`) might yield valid results but are not explored here.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Floor-Plan Model Completion Sequence  
**Supported Rules:**  
1. **Dependency Order:**  
   - `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish`.  
   - Each step requires the output of the prior step (e.g., `wall_solids` from `extrude_walls` enables `trace_rooms`).  

2. **Publication Requirements:**  
   - `publish` requires all intermediate outputs: `walls_with_openings`, `floor_slabs`, `room_boundaries`, and `assembled_plan` (from starting_stock).  

**Observations from Trajectory R12:**  
- The sequence incrementally builds the model, with each step adding one required output (e.g., `wall_solids` in step 2, `room_boundaries` in step 3).  
- The final `publish` step succeeds only after all artifacts are present, validated by the `process_score` reaching 1.0.  

**Unresolved Cases:**  
- Alternative orders (e.g., `stitch_sheets` before `build_wall_footprints`) are not tested here.  
- The role of `calibrate_east_sheet`/`calibrate_west_sheet` in the starting_stock is untested but not ruled out.  

**Applicability:**  
This sequence works for trajectories with starting_stock including `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, and `wall_network`.  

**Citation:** Trajectory R12 (steps 1–7) demonstrates this workflow, with `process_score` confirming valid operations.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Missing Floor Slabs and Door Openings Invalidate Publication**

**Supported Rules:**  
1. **Floor Slabs are Required:** The `build_floor_slabs` tool must be executed to produce `floor_slabs`, as its absence in the inventory directly correlates with the publication rejection.  
2. **Door Openings are Required:** The `cut_openings` and `resolve_door_positions` tools must be used to generate `walls_with_openings` and `door_positions`, as these are critical for a complete model but were not included in the trajectory.  
3. **Order Dependency:** Steps like `trace_rooms` and `extrude_walls` are prerequisites for `cut_openings`, but their execution alone is insufficient without downstream operations.  

**Applicability:**  
This rule applies to work orders requiring `complete_model` as the deliverable, where starting_stock includes `assembled_plan`, `metric_mosaic`, and `wall_axes`. The trajectory demonstrates that omitting `build_floor_slabs`, `cut_openings`, and `resolve_door_positions` results in a failed publication.  

**Unresolved Cases:**  
- **Alternative Calibration Paths:** The presence of `metric_mosaic` in starting_stock suggests calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`, `stitch_sheets`) may have been completed externally, but this is unverified.  
- **Redundant Steps:** The sequence `split_intersections → weld_endpoints → build_wall_footprints → extrude_walls` is valid, but its necessity for `complete_model` remains untested without further evidence.  

**Evidence-Ruled Out:**  
- The absence of `floor_slabs` and `walls_with_openings` in the final inventory definitively invalidates the publication, confirming these outputs are mandatory.  
- The trajectory’s success score (`0.55`) reflects incomplete processing, not a failure of individual steps, highlighting the need for all required outputs.  

**Untested Possibility:**  
A scenario where `metric_mosaic` alone satisfies calibration requirements, bypassing `calibrate_east_sheet`/`calibrate_west_sheet`, remains unexplored. However, the trajectory’s starting_stock already includes `metric_mosaic`, so this is not critical to the current instance.  

**Citation:** Trajectory `R18` (FP04) observes publication rejection due to missing `floor_slabs` and `walls_with_openings`, confirming their necessity.
</trajectory_skill>