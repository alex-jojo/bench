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

<trajectory_skill id="R13">


### Skill: Wall Openings Workflow  
**Supported Rules**:  
- To produce `walls_with_openings`, the sequence **extrude_walls → resolve_door_positions → cut_openings** is required.  
- Calibration (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching (`stitch_sheets`) are insufficient for generating the required output.  
- The `publish` tool cannot succeed unless `walls_with_openings` is in the inventory.  

**Applicability**:  
This workflow applies when the target deliverable is `walls_with_openings`, and the starting inventory includes `source_sheets` (to enable calibration).  

**Unresolved Cases**:  
- If `wall_solids` or `door_positions` are missing, the workflow fails. This instance confirms that `cut_openings` cannot proceed without these prerequisites.  
- Alternative paths (e.g., using `wall_network` or `room_boundaries`) were not tested here.  

**Citations**:  
- **Trajectory R13** (FP03) demonstrates that `publish` failed due to absence of `walls_with_openings`, ruling out reliance on earlier steps like `stitch_sheets`.  
- The missing steps (`extrude_walls`, `resolve_door_positions`, `cut_openings`) are inferred as necessary based on tool dependencies.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill:  
**Sequence for Generating Floor Slabs**  
To produce `floor_slabs`, the following steps are required in this order:  
1. **`weld_endpoints`** to create `wall_network` (joining wall endpoints into a network).  
2. **`trace_rooms`** to derive `room_boundaries` (identifying enclosed rooms).  
3. **`build_floor_slabs`** using `room_boundaries` to generate the final output.  

**Observations Establish:**  
- The trajectory confirms that this sequence successfully produces `floor_slabs` (step 3) when `room_boundaries` (step 2) and `wall_network` (step 1) are available.  
- The starting_stock included `wall_axes` and `split_axes`, which may inform earlier steps (e.g., `split_intersections` or `extract_wall_axes`), but these were not explicitly used in this instance.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested possibility:** Could `trace_rooms` be performed before `weld_endpoints`? The evidence does not rule this out, as `room_boundaries` might theoretically be derived from `wall_axes` or other inputs.  
- **Ruled out:** Repeating `weld_endpoints` after `floor_slabs` is built would void the candidate (per the "single-use" rule), but this was not attempted in the trajectory.  

**Alternative Explanations Preserved:**  
- The reliance on `room_boundaries` might depend on prior steps like `extract_wall_axes` or `split_intersections`, which were not executed here.  
- The success of this sequence does not preclude other valid workflows (e.g., using `calibrate_mosaic` or `stitch_sheets` if the target required assembled_plan adjustments).  

**Citation:** Trajectory `R20` (FP03) confirms the sequence works under the recorded conditions.
</trajectory_skill>