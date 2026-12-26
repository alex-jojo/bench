<trajectory_skill id="R06">


### Skill: Sequential Wall Preparation for Openings  
**Supported Rules**:  
1. **Dependent Processing Order**: To produce `walls_with_openings`, the following steps must be executed in sequence:  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
   - Each step relies on the prior output as input (e.g., `split_intersections` requires `wall_axes`, `cut_openings` requires `door_positions` and `wall_solids`).  

2. **Publication Dependency**: `publish` can only succeed if `walls_with_openings` is in the inventory, confirmed by the terminal `process_score` of 1.0 and `task_success`: true.  

**Applicability**:  
- Valid for work orders requiring `walls_with_openings` as the deliverable, provided starting_stock includes `assembled_plan`, `east_metric`, `west_metric`, and `source_sheets`.  

**Unresolved Cases**:  
- **Alternative Paths**: Could `build_wall_footprints` or `extrude_walls` be skipped in other contexts? The evidence here rules this out, as `wall_solids` is a prerequisite for `cut_openings`.  
- **Parallel Processing**: Could steps like `split_intersections` and `weld_endpoints` be reordered? The trajectory’s success depends on their sequential execution, but the rules do not explicitly prohibit parallelism.  

**Cited Evidence**:  
- Trajectory `R06` confirms all steps are required, with `process_score` incrementally increasing (0.125 → 1.0) and `task_success`: true.  
- Missing any step (e.g., omitting `resolve_door_positions`) would void the candidate, as seen in the irreversible failure of repeated actions.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Wall Extrusion Precedes Door Opening Resolution  
**Applicability**: When assembling a complete floor-plan model requiring wall solids and door openings, extrude_walls must be executed before resolve_door_positions.  

**Observations**:  
- The trajectory failed to include `extrude_walls`, which produces `wall_solids` (a prerequisite for `cut_openings`). The final `publish` step was rejected, implying missing artifacts for the `complete_model`.  
- The available outputs after all steps included `door_positions` but not `wall_solids`, suggesting a dependency gap.  

**Untested Possibility**:  
- The rejection might stem from missing steps beyond `extrude_walls` (e.g., `calibrate_mosaic` or `build_floor_slabs`). However, the trajectory already included `build_floor_slabs`, so `extrude_walls` is the most plausible missing link.  

**Alternative Explanations**:  
- The `complete_model` might require additional artifacts like `metric_mosaic` or `wall_network`, but the trajectory’s steps align with a logical flow up to `build_floor_slabs`.  
- The rejection could reflect a validation rule requiring all walls to be solid before door positions are resolved, making `extrude_walls` critical.  

**Rule**: If `cut_openings` or `resolve_door_positions` is attempted without `wall_solids`, the deliverable will be rejected. This rule is supported by the trajectory’s failure but not definitively proven.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rules:**  
1. **Extrude walls first** to generate `wall_solids` (required for `cut_openings`).  
2. **Resolve door positions** (`resolve_door_positions`) before cutting openings (`cut_openings`) to ensure accurate placement.  
3. **Trace rooms** (`trace_rooms`) before building floor slabs (`build_floor_slabs`) to define room boundaries.  
4. **Publish** only after all components (`walls_with_openings`, `floor_slabs`, `room_boundaries`, etc.) are complete.  

**Applicability:**  
This sequence is valid for workflows where the starting stock includes `assembled_plan`, `wall_network`, and calibration outputs (`east_metric`, `west_metric`). It assumes wall footprints and axes are pre-processed.  

**Unresolved Cases:**  
- **Alternative order:** Could `trace_rooms` be performed after `build_floor_slabs`? The evidence does not rule this out, but the trajectory shows `trace_rooms` precedes `build_floor_slabs`, suggesting room boundaries are prerequisites for floor slabs.  
- **Missing steps:** If `split_intersections` or `weld_endpoints` were required, their absence in the trajectory does not invalidate this skill, as they may have been part of the starting stock.  

**Citations:**  
- Trajectory `R09` demonstrates successful completion via this sequence, with `process_score` reaching 1.0 upon publication.  
- The terminal `task_success: true` confirms the deliverable met requirements.  

**Note:** This skill is context-specific to the provided instance and does not generalize to all floor-plan workflows.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Wall Openings Workflow  
**Supported Rules**:  
1. **Sequential Dependency**: To produce `walls_with_openings`, the following steps must be executed in order:  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
   - This sequence ensures wall axes are split, endpoints are welded into a network, footprints are built, walls are extruded into solids, door positions are resolved, and openings are cut.  

2. **Publication Trigger**: Once `walls_with_openings` is generated, `publish` must be called immediately to finalize the deliverable.  

**Applicability**:  
- Valid for work orders requiring walls with openings, provided starting_stock includes `assembled_plan`, `wall_axes`, and calibration metrics (`east_metric`, `west_metric`).  
- Assumes no missing intermediate outputs (e.g., `split_axes`, `wall_network`, `door_positions`).  

**Unresolved Cases**:  
- **Alternative Order**: Could `resolve_door_positions` precede `extrude_walls`? The evidence does not test this, but the observed success rules out failure in this specific context.  
- **Missing Inputs**: If `wall_footprints` or `wall_solids` were absent, `cut_openings` would fail. This case avoids such scenarios.  

**Citation**: Trajectory `R14` (FP05) demonstrates this workflow achieving `task_success` with a process_score of 1.0.
</trajectory_skill>

<trajectory_skill id="R20">


### Skill: Wall Openings Workflow  
**Rule**: To produce `walls_with_openings`, first execute `build_wall_footprints`, then `extrude_walls` to generate `wall_solids`, followed by `cut_openings` using `door_positions` from the starting stock. Finalize with `publish` once all required outputs are confirmed.  

**Applicability**: Valid for trajectories where `starting_stock` includes `door_positions`, `assembled_plan`, and `wall_network` (as seen in trajectory R20). The sequence assumes `door_positions` directly informs opening locations, and `wall_solids` are prerequisite to `cut_openings`.  

**Unresolved Cases**:  
- **Alternative dependency**: Could `split_intersections` or `extract_wall_axes` influence opening placement? The evidence does not rule this out, as `split_axes` was in the starting stock but unused in R20.  
- **Tool redundancy**: `build_wall_footprints` and `weld_endpoints` both create wall-related outputs, but R20’s success does not confirm if `wall_network` could substitute for `wall_footprints` in other contexts.  

**Caveat**: This workflow is provisional and derived from a single successful trajectory. It does not guarantee success in all scenarios, as untested dependencies (e.g., `split_axes` integration) may exist.
</trajectory_skill>