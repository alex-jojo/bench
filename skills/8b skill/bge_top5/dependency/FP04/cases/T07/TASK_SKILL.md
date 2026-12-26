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

<trajectory_skill id="R05">


### Provisional Skill:  
**Sequence for Producing `walls_with_openings`**  
To achieve the required deliverable `walls_with_openings`, the following steps must be executed in order:  
1. **`trace_rooms`** → Produces `room_boundaries` (required for defining room enclosures).  
2. **`resolve_door_positions`** → Uses `room_boundaries` to locate openings (produces `door_positions`).  
3. **`cut_openings`** → Applies `door_positions` to `wall_solids` (already in starting_stock) to generate `walls_with_openings`.  

**Observations Establish**:  
- The trajectory confirms that `trace_rooms` and `resolve_door_positions` are prerequisites for `cut_openings`, as their outputs (`room_boundaries`, `door_positions`) are explicitly listed in the inventory after their execution.  
- The `cut_openings` step successfully produces `walls_with_openings`, which matches the work order’s target.  
- The `publish` tool is validly used once all required artifacts (`walls_with_openings`, `assembled_plan`, etc.) are confirmed.  

**Untested Possibility**:  
- Could `resolve_door_positions` be executed without `trace_rooms`? The evidence does not rule this out, as `room_boundaries` is not strictly required for door position resolution in general.  

**Ruled Out in This Case**:  
- Repeating `cut_openings` after `walls_with_openings` is already in inventory would void the candidate (per the rules).  
- Skipping `trace_rooms` or `resolve_door_positions` would leave missing dependencies, preventing `cut_openings` from succeeding.  

**Alternative Explanations**:  
- The workflow may vary depending on starting_stock (e.g., if `wall_solids` were missing, `extrude_walls` would be required first).  
- `trace_rooms` might be optional in other contexts, but this trajectory explicitly uses it.  

**Applicability**:  
This sequence is valid for work orders requiring `walls_with_openings` when `wall_solids` and `room_boundaries` are available. Single examples cannot confirm universal rules.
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

<trajectory_skill id="R20">


### Provisional Skill: Wall Openings Workflow  
**Rule:** To produce `walls_with_openings`, first extrude walls into `wall_solids`, resolve door positions via `resolve_door_positions`, then cut openings using `cut_openings`. This sequence is required when `door_positions` and `wall_solids` are not pre-existing in the inventory.  

**Applicability:**  
- **Established by observations:** Trajectory R20’s success confirms that `cut_openings` depends on both `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`). The step-by-step completion of these tools before `publish` aligns with the required output `walls_with_openings`.  
- **Untested possibility:** Could `resolve_door_positions` be bypassed if door placements are pre-defined? This case rules out such a shortcut, as `door_positions` was explicitly generated.  
- **Alternative explanations:** If `door_positions` were already available in starting_stock, `resolve_door_positions` might be skipped. However, this instance’s starting_stock lacks it, making the observed sequence mandatory here.  

**Limitation:** This rule applies to cases where `wall_solids` and `door_positions` are not pre-existing. Other workflows might vary based on initial inventory.  

**Citation:** Trajectory R20 (instance FP04) demonstrates the validated sequence, with `process_score` reaching 1.0 upon successful publication.
</trajectory_skill>