<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution via Wall Network Integration  
**Supported Rules**:  
1. **Dependency Chain**: To generate `door_positions`, the sequence `calibrate_mosaic → extract_wall_axes → split_intersections → weld_endpoints` must first create `wall_network`. This ensures the wall framework is geometrically coherent before resolving door placements.  
2. **Publication Condition**: `publish` requires `door_positions` and all intermediate outputs (`assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, `wall_network`) to be present in the inventory.  
3. **Single-Use Processing**: Repeating steps (e.g., recalibrating) after completion voids the candidate, so steps must be executed once in the correct order.  

**Observations**:  
- Trajectory R01 successfully achieved `task_success` by resolving door positions (step 5) and publishing (step 6).  
- `resolve_door_positions` depended on `wall_network` (produced in step 4) and `assembled_plan` (from starting_stock).  
- The process_score increased incrementally, confirming each step’s contribution to the deliverable.  

**Unresolved Cases**:  
- **Alternative Path**: Could `door_positions` be derived without `split_intersections`? Evidence rules this out, as `split_intersections` produces `split_axes`, a prerequisite for `wall_network`.  
- **Order Flexibility**: Could steps like `calibrate_mosaic` be delayed? The trajectory’s success implies calibration must precede axis extraction for metric alignment.  

**Applicability**: Valid for work orders requiring door-position tables where `assembled_plan` and fragmented sheets (`source_sheets`) are starting assets.
</trajectory_skill>

<trajectory_skill id="R05">


### Skill: Wall Openings Workflow  
**Supported Rules**:  
1. **Sequential Dependency**: To produce `walls_with_openings`, the following steps must occur in order:  
   - Extract wall axes (`extract_wall_axes`).  
   - Split axes at intersections (`split_intersections`).  
   - Weld endpoints into a network (`weld_endpoints`).  
   - Build wall footprints (`build_wall_footprints`).  
   - Extrude walls into solids (`extrude_walls`).  
   - Resolve door positions (`resolve_door_positions`).  
   - Cut openings using resolved positions (`cut_openings`).  
   - Publish the final output.  

2. **Inventory Validation**: The trajectory confirms that `walls_with_openings` is achievable only after `door_positions` and `wall_solids` are available.  

**Applicability**:  
This workflow applies to tasks requiring walls with scheduled openings, provided the starting inventory includes `assembled_plan`, `metric_mosaic`, and `source_sheets`.  

**Unresolved Cases**:  
- **Alternative Order**: Could `resolve_door_positions` be performed earlier? The evidence rules this out, as `cut_openings` depends on both `wall_solids` and `door_positions`.  
- **Redundancy**: Steps like `split_intersections` and `weld_endpoints` are critical for forming a valid wall network, but their necessity is confirmed by the trajectory’s success.  

**Citation**: Trajectory `R05` (FP06) demonstrates this workflow’s validity, with all steps contributing to the final accepted publication.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Completion Sequence  
**Applicability:** When starting stock includes `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, `wall_footprints`, `wall_network`, and `wall_solids`, the sequence `resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs → publish` reliably produces a valid `complete_model`.  

**Observations:**  
- The trajectory (R10) confirms that resolving door positions (`door_positions`) enables `cut_openings` to generate `walls_with_openings`, which is a prerequisite for `trace_rooms` to identify `room_boundaries`.  
- `build_floor_slabs` requires no prior dependencies beyond the starting stock, but its execution here aligns with the target deliverable of "room floors and walls."  
- The final `publish` succeeds only after all required outputs (including `floor_slabs`, `walls_with_openings`, and `room_boundaries`) are in the inventory.  

**Untested Possibilities:**  
- Alternative orderings (e.g., `trace_rooms` before `cut_openings`) might work if door positions are not required for room tracing.  
- The absence of `calibrate_east_sheet`/`calibrate_west_sheet` in the trajectory suggests their outputs (`east_metric`, `west_metric`) are not critical for this instance’s workflow.  

**Evidence Rules Out:**  
- Repeating steps (e.g., `resolve_door_positions` again) would void the candidate, as confirmed by the irreversible failure rule.  
- Missing inputs (e.g., `wall_solids` absent) would prevent `cut_openings` from completing, as seen in the trajectory’s dependency chain.  

**Limitation:** This sequence is validated for FP06 but cannot be generalized as an "always" rule. Other instances may require calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`) or different processing orders.
</trajectory_skill>

<trajectory_skill id="R11">


### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required. This chain ensures wall solids are prepared, door positions are resolved, and openings are cut.  
**Applicability**: Valid for trajectories where `walls_with_openings` is the target output, and starting stock includes `wall_axes`, `assembled_plan`, and `metric_mosaic`.  
**Unresolved Cases**:  
- **Alternative Path**: Could `build_wall_footprints` be omitted if `wall_solids` is directly derived from `wall_axes`? The evidence does not rule this out, as `wall_footprints` is a prerequisite for `extrude_walls` in this case.  
- **Order Flexibility**: Is `split_intersections` strictly necessary? The trajectory includes it, but the starting stock already contains `wall_axes`, which might suffice for `extrude_walls` without splitting.  
**Ruled Out**:  
- `cut_openings` cannot precede `resolve_door_positions` (the trajectory shows `resolve_door_positions` must occur first).  
- `walls_with_openings` cannot be produced without `door_positions` (confirmed by the successful completion of `cut_openings` in step 6).  

**Citation**: Trajectory `R11` (FP06) demonstrates this workflow leading to a successful publication.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, first generate `wall_footprints` (via `build_wall_footprints`), then extrude them into `wall_solids` (via `extrude_walls`), and finally cut openings using `cut_openings`. This sequence is validated by trajectory **R18**, where the steps completed successfully and triggered publication.  

**Observations**:  
- The trajectory confirms that `walls_with_openings` depends on prior outputs: `wall_footprints` → `wall_solids` → `walls_with_openings`.  
- The `cut_openings` step requires `wall_solids` as input, which is produced by `extrude_walls`.  
- The starting_stock included `door_positions` and `split_axes`, but these were not directly used in the critical path for this deliverable.  

**Unresolved Cases**:  
- Alternative paths (e.g., bypassing `wall_footprints` via `wall_network`) remain untested.  
- The role of `door_positions` in opening placement is not explicitly validated here.  

**Applicability**: This sequence applies when `walls_with_openings` is the target and the starting inventory includes `assembled_plan`, `door_positions`, and `split_axes`.  

**Caveat**: This rule is derived from a single successful trajectory and does not preclude other valid workflows.
</trajectory_skill>