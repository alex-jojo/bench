<trajectory_skill id="R05">


### Provisional Skill: Wall Openings Workflow  
**Rule**: To produce `walls_with_openings`, first extrude walls (`extrude_walls`) to generate `wall_solids`, then resolve door positions (`resolve_door_positions`) to obtain `door_positions`. These two outputs are required inputs for `cut_openings`, which directly generates the target output. Finally, use `publish` once all dependencies are satisfied.  

**Applicability**:  
- **Established by evidence**: The trajectory (R05) confirms this sequence works for the task "Deliver the walls with all scheduled openings cut." The steps `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish` were executed in order, and the final publication was accepted (`task_success`: true).  
- **Untested possibilities**: Alternative workflows (e.g., using `build_wall_footprints` or `split_intersections` before extruding walls) may exist but are not ruled out here. This sequence is valid but not proven universal.  
- **Excluded possibilities**: Operations like `calibrate_east_sheet` or `stitch_sheets` are irrelevant to this task, as they relate to fragment calibration or assembly, not wall openings.  

**Unresolved cases**:  
- If `door_positions` were missing, `cut_openings` would fail, but this case did not test such a scenario.  
- The role of `wall_network` or `room_boundaries` in this workflow remains unexplored.  

**Caveat**: This skill applies to the specific instance (FP12, R05) and its conditions. Other instances may require additional steps or different orderings.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill: Wall Openings Workflow  
**Supported Rules**:  
1. **Path to `walls_with_openings`**: Requires `wall_solids` and `door_positions` as inputs.  
   - `wall_solids` is produced by `extrude_walls`.  
   - `door_positions` is produced by `resolve_door_positions`.  
   - `cut_openings` combines these to generate `walls_with_openings`.  
2. **Avoid `build_wall_footprints`**: This step was invalid in this trajectory, as it led to a candidate void and was not part of the required sequence.  

**Applicability**:  
- Valid when the target is `walls_with_openings` and the inventory includes `wall_network` (from `weld_endpoints`).  
- Requires prior steps: `stitch_sheets`, `calibrate_mosaic`, `extract_wall_axes`, `split_intersections`, and `weld_endpoints`.  

**Unresolved Cases**:  
- **Alternative Path**: Could `build_wall_footprints` be valid in other contexts (e.g., if wall footprints were a prerequisite)? The evidence here rules it out for this instance.  
- **Missing Dependencies**: If `wall_solids` or `door_positions` are absent, `cut_openings` cannot proceed.  

**Citation**:  
- Trajectory `R06` shows `build_wall_footprints` failed (step 6), invalidating its use.  
- Observations confirm `walls_with_openings` was never produced, highlighting the necessity of `extrude_walls` and `resolve_door_positions` instead.  

**Note**: This skill does not establish a universal rule but identifies a valid sequence for this instance, avoiding the dead end caused by `build_wall_footprints`.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Wall Openings Workflow  
**Rule**: To deliver *walls_with_openings*, first build wall footprints (`build_wall_footprints`), extrude walls into solids (`extrude_walls`), resolve door positions (`resolve_door_positions`), then cut openings (`cut_openings`). This sequence is required when starting stock includes `wall_network` and `wall_axes` but not `walls_with_openings`.  

**Applicability**:  
- **Supported by**: Trajectory R18 (FP12) shows this exact sequence achieving success.  
- **Observations**:  
  - `build_wall_footprints` and `extrude_walls` generate prerequisites for `cut_openings`.  
  - `resolve_door_positions` depends on prior wall solids and door data.  
  - `cut_openings` requires both `wall_solids` and `door_positions` (steps 2 and 3).  

**Unresolved Cases**:  
- **Untested possibility**: Could `resolve_door_positions` be deferred if door data is implicitly derived from `assembled_plan`?  
- **Evidence rules out**: Trajectory R12 (if exists) would show failure without explicit `resolve_door_positions` prior to `cut_openings`.  

**Alternative Explanations**:  
- Starting stock may include `wall_network` (from `weld_endpoints`), but `cut_openings` still requires explicit door positioning.  
- `metric_mosaic` and `assembled_plan` in starting stock do not obviate the need for sequential wall processing.  

**Caveat**: A single successful trajectory does not confirm this sequence is universally optimal; other orders may work under different constraints.
</trajectory_skill>

<trajectory_skill id="R19">


### Skill: Floor-Plan Completion Sequence  
**Supported Rules**:  
1. **Extrude walls before cutting openings**: `extrude_walls` produces `wall_solids`, which is a prerequisite for `cut_openings` to generate `walls_with_openings`.  
2. **Resolve door positions before cutting openings**: `resolve_door_positions` (producing `door_positions`) is required to locate openings, ensuring `cut_openings` operates correctly.  
3. **Publication dependency**: `publish` requires all intermediate outputs (`assembled_plan`, `floor_slabs`, `walls_with_openings`, etc.) from the starting stock and processed steps.  

**Applicability**:  
This sequence applies when the starting inventory includes `assembled_plan`, `floor_slabs`, `wall_footprints`, `wall_network`, and `metric_mosaic`. It assumes the target deliverable (`complete_model`) necessitates walls with openings, resolved door positions, and validated floor slabs.  

**Unresolved Cases**:  
- **Alternative paths**: If `walls_with_openings` could be generated without `resolve_door_positions` (e.g., via direct geometric rules), this trajectory’s steps would be invalid. However, the evidence here rules out such a possibility, as `door_positions` is explicitly required.  
- **Missing dependencies**: If `wall_solids` were absent from the starting stock, `extrude_walls` would be mandatory, but this case already includes `wall_footprints` and `wall_network` as starting assets.  

**Citation**: Trajectory `R19` (FP12) demonstrates successful execution of this sequence, with `publish` accepting the deliverable after all steps. The process score (1.0) confirms no missing required operations.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Wall Construction Hierarchy:**  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` is a required sequence to generate `wall_solids` and `walls_with_openings`.  
   - *Applicability:* When `wall_footprints` and `floor_slabs` are present in starting_stock, these steps are mandatory to produce walls with openings.  
   - *Unresolved Case:* No evidence rules out alternative wall construction paths (e.g., using `split_intersections` or `weld_endpoints` first), but this trajectory validates the direct hierarchy.  

2. **Door Position Resolution Dependency:**  
   - `resolve_door_positions` must precede `cut_openings` to enable accurate opening placement.  
   - *Applicability:* Validated by trajectory R20, where `door_positions` was available before `walls_with_openings`.  
   - *Untested Possibility:* Could `cut_openings` operate without resolved door positions? This trajectory rules out success in this case, but other contexts might vary.  

3. **Publication Trigger:**  
   - `publish` requires `assembled_plan`, `floor_slabs`, `walls_with_openings`, and `metric_mosaic` (from starting_stock).  
   - *Applicability:* Confirmed by R20’s terminal step, where all required artifacts were present.  
   - *Alternative Explanation:* If `metric_mosaic` were missing, publication would fail, but this instance’s success validates the dependency.  

**Observations from R20:**  
- The sequence of operations (build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → publish) achieved a score of 1.0, indicating full compliance with the work order’s requirements.  
- No irreversible failures occurred, and all intermediate outputs were reused efficiently.  

**Limitations:**  
- This skill applies only to instances with starting_stock including `assembled_plan`, `floor_slabs`, and `metric_mosaic`.  
- The absence of `wall_axes` or `split_axes` in the required outputs means this skill does not address axis-based workflows.  
- The trajectory does not test parallelism or alternative tool combinations (e.g., `stitch_sheets` instead of `assembled_plan`).  

**Citation:** Trajectory R20 (FP12) demonstrates the validated sequence, while untested possibilities (e.g., omitting `resolve_door_positions`) are excluded by the observed success.
</trajectory_skill>