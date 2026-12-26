<trajectory_skill id="R01">


### Provisional Skill: Floor Slab Construction Workflow  
**Supported Rule**: To deliver floor slabs for all enclosed rooms, the sequence `calibrate_west_sheet → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` is required.  
**Applicability**: Valid when starting stock includes `east_metric` and `source_sheets`, and the target is `floor_slabs`.  
**Observations**:  
- The trajectory (R01) confirms that calibrating both fragments (`east_metric`, `west_metric`) and stitching them into `assembled_plan` is foundational.  
- Wall axis extraction (`wall_axes`) and splitting intersections (`split_axes`) precede welding endpoints (`wall_network`), which is necessary for room boundary tracing (`room_boundaries`).  
- `trace_rooms` directly enables `build_floor_slabs`, as evidenced by the successful output.  
**Unresolved Cases**:  
- Alternative orderings (e.g., `split_intersections` before `extract_wall_axes`) may exist but are untested.  
- The role of `source_sheets` beyond initial calibration is unspecified.  
**Rule Scope**: This sequence works for the recorded conditions but does not establish an absolute rule for all instances.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Resolving Door Positions Requires Assembled Plan, Wall Network, and Room Boundaries  

**Supported Rules:**  
1. **Dependency Chain:** To produce `door_positions`, the following outputs must be present in the inventory:  
   - `assembled_plan` (from `stitch_sheets`),  
   - `wall_network` (from `weld_endpoints`),  
   - `room_boundaries` (from `trace_rooms`).  
   This sequence was observed in trajectory R03, where these outputs were available before invoking `resolve_door_positions`.  

2. **Order of Operations:**  
   - Calibration (`calibrate_east_sheet`, `calibrate_west_sheet`) and sheet assembly (`stitch_sheets`) are prerequisites for `assembled_plan`.  
   - Wall axis extraction (`extract_wall_axes`) and intersection splitting (`split_intersections`) are required to form `wall_network`.  
   - Room tracing (`trace_rooms`) is necessary to define boundaries before resolving door positions.  

**Untested Possibilities:**  
- Could `door_positions` be resolved without `room_boundaries`? The evidence from R03 does not rule this out, as the trajectory included `trace_rooms` but alternative workflows might omit it.  
- Could `wall_network` alone suffice for door positioning? The observed trajectory required `room_boundaries`, but this might depend on the specific design constraints of the drawing.  

**Evidence-Ruled Out:**  
- Repeating `resolve_door_positions` after `door_positions` was already generated (e.g., in R03, step 7) would void the candidate, as per the rule that completed processing cannot be repeated.  
- Using `metric_mosaic` or `calibrate_mosaic` was unnecessary in this case, as the trajectory did not invoke these tools.  

**Alternative Explanations:**  
- The presence of `source_sheets` and `west_metric` in the starting stock might imply that calibration steps are optional in some cases, but R03 explicitly used `calibrate_east_sheet` to produce `east_metric` before `stitch_sheets`.  
- The `door_positions` tool might require additional inputs (e.g., `wall_solids` or `cut_openings`) not explicitly tracked in the trajectory, but the observed success suggests these were not needed here.  

**Applicability:**  
This skill applies to work orders requiring `door_positions` as the deliverable, provided the dependencies are met. It does not generalize to all scenarios, as the example is limited to FP03's specific conditions.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Sequential Processing for Wall Openings  
**Supported Rule**: To produce `walls_with_openings`, the sequence `extrude_walls → resolve_door_positions → cut_openings` is required.  
- **Applicability**: This order ensures wall solids (`wall_solids`) are generated first, enabling door positions (`door_positions`) to be resolved against them. Subsequently, `cut_openings` uses both `wall_solids` and `door_positions` to create the final output.  
- **Observations**:  
  - Trajectory R05 successfully completes the task by following this sequence, with no irreversible failures.  
  - `walls_with_openings` is only generated after `cut_openings` (Step 4), which depends on prior steps.  
- **Unresolved Cases**:  
  - Alternative paths (e.g., using `trace_rooms` or `split_intersections` earlier) may exist but are not tested here.  
  - The dependency of `resolve_door_positions` on `wall_solids` is implicit but not explicitly ruled out by the evidence.  
- **Excluded Possibility**: Directly using `wall_footprints` or `wall_network` without `wall_solids` would fail, as `cut_openings` requires fully extruded walls.  

**Citation**: Trajectory R05 (Steps 1–4) validates this sequence as functional under the recorded conditions.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: Wall Solid Extrusion and Opening Cuts for Complete Model  
**Supported Rules**:  
1. **Extrude Walls Before Openings**: To generate `walls_with_openings`, wall solids (`wall_solids`) must first be created via `extrude_walls`. This is required because `cut_openings` depends on solid wall geometry.  
2. **Door Position Resolution**: `resolve_door_positions` produces `door_positions`, but this alone does not suffice for openings; it must be paired with `cut_openings` on `wall_solids`.  

**Applicability**:  
- **Required for**: Achieving the `complete_model` deliverable.  
- **Untested Possibility**: Could `cut_openings` operate on `wall_network` instead of `wall_solids`? The evidence rules this out, as `wall_network` lacks 3D solid geometry needed for cutting.  

**Unresolved Cases**:  
- **Missing Steps**: The trajectory omitted `extrude_walls` and `cut_openings`, leading to the absence of `walls_with_openings` at submission. This highlights a dependency chain not fully addressed.  
- **Alternative Explanation**: Could `assembled_plan` implicitly include openings? No, as `assembled_plan` is a 2D registration of fragments, not a 3D model.  

**Citation**: Trajectory R08’s failed publication confirms `walls_with_openings` is mandatory, while `door_positions` alone is insufficient.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Door Position Resolution via Wall Network and Room Boundaries

**Supported Rules:**  
To deliver `door_positions`, the sequence `extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → resolve_door_positions` is required. This chain establishes the wall network (`wall_network`) and room boundaries (`room_boundaries`) as prerequisites for locating openings.  

**Applicability:**  
This sequence is valid for work orders requiring `door_positions` when starting stock includes `assembled_plan`, `east_metric`, and `west_metric`. The trajectory confirms that `resolve_door_positions` produces the required output only after these prior steps.  

**Unresolved Cases:**  
- **Alternative dependency paths:** Could `resolve_door_positions` rely on `wall_solids` or `cut_openings` instead of `wall_network`? The evidence rules this out, as `walls_with_openings` is absent from the inventory.  
- **Reordering flexibility:** Could `trace_rooms` be performed before `split_intersections`? The trajectory’s success implies a specific order, but the rules do not explicitly prohibit alternative sequences.  

**Cited Observations:**  
- Trajectory R11’s step 5 produces `door_positions` only after `wall_network` (step 3) and `room_boundaries` (step 4) are available.  
- No irreparable failures occurred, confirming the sequence’s viability.  

**Note:** This skill does not guarantee success in all scenarios but is supported by the observed trajectory.
</trajectory_skill>