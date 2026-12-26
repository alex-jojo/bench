<trajectory_skill id="R03">


### Provisional Skill: Room Boundary Tracing as a Prerequisite for Floor Slab Construction

**Supported Rule:**  
To produce `floor_slabs`, the intermediate output `room_boundaries` must be generated via the `trace_rooms` tool. This is evidenced by the successful trajectory (R03) where `trace_rooms` was executed before `build_floor_slabs`, resulting in valid `floor_slabs` and task completion.

**Applicability:**  
This rule applies to instances where the target deliverable is `floor_slabs` and the starting inventory includes an `assembled_plan` (to infer room enclosures). The workflow assumes that `room_boundaries` are required to define the spatial extents for slab construction.

**Unresolved Cases:**  
- **Calibration Dependency:** The trajectory did not use `calibrate_east_sheet`, `calibrate_west_sheet`, or `calibrate_mosaic`. While the starting stock includes `metric_mosaic`, the success of the task suggests calibration may not be mandatory here, but this remains untested.  
- **Alternative Paths:** The absence of `door_positions` or `walls_with_openings` implies that openings are not required for this task, but this could vary across instances.  

**Evidence-Ruled Out:**  
- Repeating `trace_rooms` or omitting it would fail, as the trajectory’s success depends on its execution before `build_floor_slabs`.  
- The use of `split_intersections` or `weld_endpoints` is unnecessary for this specific deliverable, as the task succeeded without them.  

**Caveat:**  
This rule is instance-specific. A single successful trajectory cannot confirm this as a universal requirement. Other workflows might involve different dependencies (e.g., wall solids or door positions).
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: **Room Boundaries to Floor Slabs**
**Supported Rule**:  
After identifying room boundaries via `trace_rooms`, the next required step is to build floor slabs using `build_floor_slabs`. This is necessary to fulfill the deliverable of "floor_slabs" for all enclosed rooms.  

**Applicability**:  
This rule applies when `trace_rooms` has been successfully executed (producing `room_boundaries`) and the target output `floor_slabs` is missing from the inventory. The sequence ensures room boundaries inform slab construction.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `build_floor_slabs` require additional prerequisites (e.g., wall network or metric calibration) not explicitly checked in this trajectory?  
- **Evidence Rules Out**: The trajectory’s failure to call `build_floor_slabs` directly after `trace_rooms` confirms its absence in the steps, despite `room_boundaries` being available.  

**Observations**:  
- Trajectory `R08` traces rooms (step 3) but skips `build_floor_slabs`, leading to missing `floor_slabs` at submission (step 5).  
- `build_wall_footprints` was used instead, which does not address the required deliverable.  

**Alternative Explanations**:  
- The order might require `extrude_walls` or `cut_openings` before `build_floor_slabs`, but this is not validated here.  
- Resource constraints (e.g., work units) might have prevented `build_floor_slabs`, though the remaining work units (8) suggest feasibility.  

**Citation**: Trajectory `R08` (steps 1–5) demonstrates the absence of `build_floor_slabs` as the critical missing step.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Assembly Sequence  
**Supported Rules**:  
1. **Wall Network Foundation**: `weld_endpoints` must precede `extrude_walls` and `trace_rooms` to establish a coherent wall network (`wall_network`).  
2. **Room Boundaries**: `trace_rooms` requires `wall_network` and `split_axes` to define room boundaries (`room_boundaries`).  
3. **Structural Layers**: `build_floor_slabs` and `build_wall_footprints` must occur before `extrude_walls` to generate foundational geometry (`floor_slabs`, `wall_footprints`, `wall_solids`).  
4. **Door Integration**: `resolve_door_positions` (using `door_positions`) and `cut_openings` depend on `wall_solids` to modify walls with openings (`walls_with_openings`).  
5. **Final Publication**: `publish` requires all artifacts (`assembled_plan`, `floor_slabs`, `walls_with_openings`, `room_boundaries`, `metric_mosaic`) to be present in the inventory.  

**Applicability**: Valid when starting stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`.  

**Unresolved Cases**:  
- **Alternative Order**: Could `split_intersections` or `calibrate_east_sheet` be interleaved without disrupting the sequence? The trajectory does not test this.  
- **Redundancy**: Is `metric_mosaic` strictly necessary for `assembled_plan` calibration, or could it be omitted? The evidence does not address this.  

**Observations**:  
- Trajectory R10 successfully completes the task by following the above steps, confirming the sequence’s validity under the given conditions.  
- No irreversible failures occurred, but the example does not rule out other valid sequences (e.g., parallel processing of calibration steps).  

**Caveat**: This skill is provisional and applies only to the observed instance. Other configurations or constraints may alter the required order.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Floor Slab Construction Sequence

**Supported Rule**:  
To deliver floor slabs for enclosed rooms, the sequence `weld_endpoints → trace_rooms → build_floor_slabs` is required when starting stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`. This sequence ensures wall networks and room boundaries are established before slab creation.

**Applicability**:  
Valid for trajectories where:  
- Starting stock contains `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`.  
- The target is to produce `floor_slabs` via `build_floor_slabs`.  

**Unresolved Cases**:  
- **Alternative Path**: If `room_boundaries` are pre-existing (e.g., from prior steps not shown), `trace_rooms` might be skipped. However, this case rules out skipping `trace_rooms` when `wall_network` and `split_axes` are present.  
- **Tool Dependency**: The sequence assumes `weld_endpoints` and `trace_rooms` are necessary for slab generation, but other workflows (e.g., using `wall_solids` directly) could theoretically exist.  

**Cited Evidence**:  
- Trajectory `R15` (FP12) confirms success via `weld_endpoints → trace_rooms → build_floor_slabs` (steps 1–3).  
- `build_floor_slabs` requires `room_boundaries` (produced by `trace_rooms`) and `wall_network` (produced by `weld_endpoints`).  
- No evidence supports bypassing `trace_rooms` or altering the order.  

**Excluded Possibilities**:  
- Using `door_positions` or `cut_openings` is unnecessary here, as the deliverable focuses on slabs, not openings.  
- Repeating `weld_endpoints` or `trace_rooms` is invalid due to single-use processing constraints.  

This skill is provisional and applies only to the observed conditions in `R15`. Other instances may require adjustments based on differing starting stocks or deliverables.
</trajectory_skill>

<trajectory_skill id="R16">


### Skill: Building Floor Slabs Requires Prior Wall Processing  
**Supported Rule**: To deliver floor slabs (`floor_slabs`), the `build_floor_slabs` tool must be executed **after** wall solids (`wall_solids`) and openings (`walls_with_openings`) are finalized.  
- **Observations from R16**: The trajectory failed at `publish` because `floor_slabs` was absent. The steps completed included `extrude_walls` (producing `wall_solids`) and `cut_openings` (producing `walls_with_openings`), but `build_floor_slabs` was never called. This establishes that the missing tool directly caused the rejection.  
- **Untested Possibility**: Could `floor_slabs` have been generated from earlier outputs like `room_boundaries`? The evidence rules this out, as `room_boundaries` alone does not imply slab construction.  
- **Alternative Explanation**: If `floor_slabs` were already in `starting_stock`, the failure would not occur. However, the initial inventory explicitly lists `starting_stock` without `floor_slabs`, confirming it must be produced.  

**Applicability**: This rule applies when the target output is `floor_slabs` and the inventory includes `wall_solids`/`walls_with_openings` but not `floor_slabs`.  
**Unresolved Case**: If `floor_slabs` could be derived from unlisted starting outputs (e.g., `metric_mosaic`), the rule might not hold. However, the evidence confirms the need for explicit construction.
</trajectory_skill>