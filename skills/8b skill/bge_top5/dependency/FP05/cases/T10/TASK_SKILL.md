<trajectory_skill id="R01">


### Skill: Door Position Resolution via Sheet Calibration and Wall Network Construction  
**Applicability**: When the target output is `door_positions` and the starting inventory includes `east_metric` and `source_sheets`, this sequence ensures the required deliverable.  
**Supported Rules**:  
1. **Calibrate both fragments**: `calibrate_west_sheet` produces `west_metric`, which is required to stitch sheets into `assembled_plan`.  
2. **Sheet stitching**: `stitch_sheets` combines `east_metric` and `west_metric` into `assembled_plan`, enabling subsequent wall analysis.  
3. **Wall axis extraction**: `extract_wall_axes` generates `wall_axes`, which are split into `split_axes` to resolve intersections.  
4. **Wall network formation**: `weld_endpoints` creates `wall_network`, a prerequisite for `resolve_door_positions` to map openings.  
**Tested Validity**:  
- The trajectory confirms that this sequence produces `door_positions` (step 6) and achieves publication acceptance (step 7).  
- **Ruled Out**: Alternative paths omitting `stitch_sheets` or `weld_endpoints` would lack the `assembled_plan` or `wall_network` dependencies, failing to resolve door positions.  
**Unresolved Cases**:  
- If `source_sheets` were absent, calibrating fragments alone might insufficiently align data.  
- If `resolve_door_positions` fails, untested causes could include missing `door_positions` inputs or conflicting geometries.  

**Citation**: Trajectory R01 (FP05) validates this sequence as successful.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: **Resolving Door Positions Requires Explicit Calibration and Axis Alignment**

#### **Established Observations**  
In trajectory R05, the task to deliver `door_positions` failed due to the absence of this output in the inventory at publication. The sequence of operations included calibrating fragments (`calibrate_east_sheet`), stitching sheets (`stitch_sheets`), extracting wall axes (`extract_wall_axes`), and splitting intersections (`split_intersections`), but **`resolve_door_positions` was never executed**. This confirms that the required output `door_positions` was not generated, directly leading to the publication rejection.  

#### **Ruled Out Possibility**  
The evidence rules out the possibility that `door_positions` could be derived from earlier outputs like `split_axes`, `wall_axes`, or `assembled_plan` without explicitly invoking `resolve_door_positions`. No tool in the workflow produces `door_positions` as a side effect, and the tool’s description explicitly ties it to locating openings in model coordinates.  

#### **Untested Possibility**  
An untested possibility is whether alternative workflows (e.g., using `trace_rooms` or `extrude_walls` prior to `resolve_door_positions`) could implicitly generate door positions. However, the current evidence does not support this, as the required output was absent even after standard axis and sheet calibration steps.  

#### **Applicability and Limitations**  
This skill applies to tasks requiring `door_positions` as a deliverable. It does **not** establish an absolute rule (e.g., "always use `resolve_door_positions`"), as alternative methods might exist in different contexts. However, in this instance, the absence of the tool’s execution directly caused task failure, emphasizing its necessity for this specific workflow.  

#### **Preserved Alternative Explanations**  
- If `door_positions` were generated via a non-standard tool (e.g., `calibrate_mosaic`), it would require explicit verification.  
- The failure might stem from missing prerequisites (e.g., `wall_solids` or `cut_openings`) that could indirectly affect door-position accuracy.  

This skill highlights the critical dependency on `resolve_door_positions` for door-position deliverables, while acknowledging unresolved edge cases.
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

<trajectory_skill id="R11">


### Provisional Skill: **Door Position Resolution Requires Prior Wall Network Preparation**

**Supported Rule**:  
To produce `door_positions`, the steps `extract_wall_axes`, `split_intersections`, and `weld_endpoints` must be completed first. This sequence ensures the wall network is fully resolved before locating openings.

**Applicability**:  
This rule applies to work orders requiring `door_positions` as a deliverable, where the starting inventory includes `assembled_plan`, `east_metric`, and `west_metric` but not `wall_network` or `split_axes`. The trajectory confirms this dependency chain in **R11** (FP05), where each step incrementally builds the wall network infrastructure.

**Unresolved Cases**:  
- **Alternative Path**: Could `resolve_door_positions` be executed without `split_intersections`? The evidence in **R11** rules this out, as `split_intersections` (step 2) is required to generate `split_axes`, a prerequisite for `weld_endpoints` (step 3).  
- **Generalization**: This sequence may not apply to all instances (e.g., if walls are pre-networked), but **R11** demonstrates its necessity under the given starting conditions.  

**Observations**:  
- **R11**'s process_score increments by 0.2 per step, confirming each operation's contribution.  
- The final `publish` action succeeds only after `door_positions` is available, validating the dependency chain.  

**Caveat**:  
A single successful trajectory does not establish an absolute rule. Other instances may vary based on starting stock or deliverable requirements.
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