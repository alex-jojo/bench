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

<trajectory_skill id="R19">


### Provisional Skill: Wall Openings Workflow  
**Rule**: To produce `walls_with_openings`, first execute `build_wall_footprints`, then `extrude_walls`, followed by `resolve_door_positions`, and finally `cut_openings`. This sequence ensures wall solids are generated, door positions are resolved, and openings are accurately cut.  

**Applicability**: Validated in trajectory **R19** (FP04), where this sequence successfully fulfilled the work order for "Deliver the walls with all scheduled openings cut." The steps were executed in order, and the final `publish` action was accepted.  

**Untested Possibilities**:  
- Alternative paths might exist (e.g., using `wall_network` directly instead of `build_wall_footprints`).  
- The role of `assembled_plan` or `metric_mosaic` in this workflow remains unexplored.  

**Ruled Out Cases**:  
- Repeating `cut_openings` after `walls_with_openings` is already produced would void the candidate (per the "single-use" constraint).  
- Skipping `resolve_door_positions` would leave openings unlocated, making `cut_openings` infeasible.  

**Preserved Alternatives**:  
- The dependency on `build_wall_footprints` may not always be required (e.g., if `wall_solids` is already available).  
- `resolve_door_positions` could theoretically be reordered relative to `extrude_walls` in some contexts.  

**Caveat**: This sequence works for the given instance but does not generalize to all scenarios.
</trajectory_skill>