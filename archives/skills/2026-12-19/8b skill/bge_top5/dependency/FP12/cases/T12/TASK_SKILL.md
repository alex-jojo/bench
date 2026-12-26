<trajectory_skill id="R09">


### Provisional Skill: Completing the Model Requires Extruding Walls and Cutting Openings

**Supported Rules:**  
1. **Extrude Walls First:** To generate wall solids (`wall_solids`), the `extrude_walls` tool must be used before cutting openings. This step is necessary for creating the structural walls required to schedule door openings.  
   - **Observation (R09, Step 7):** The `publish` tool failed, indicating the `complete_model` output was incomplete. The `wall_solids` (required for `walls_with_openings`) were absent from the inventory, as `extrude_walls` was never executed.  

2. **Cut Openings After Extrusion:** The `cut_openings` tool depends on `wall_solids` to create `walls_with_openings`. This step must follow `extrude_walls` and precede `resolve_door_positions` to ensure openings are physically integrated into the walls.  
   - **Observation (R09, Step 6):** `resolve_door_positions` was executed without `walls_with_openings`, suggesting the missing `cut_openings` step caused the incomplete model.  

3. **Resolve Door Positions Last:** Once walls with openings are created, `resolve_door_positions` finalizes the model by aligning door placements with the wall network.  
   - **Observation (R09, Step 6):** `door_positions` were generated, but the absence of `walls_with_openings` invalidated the model’s completeness.  

**Untested Possibility:**  
- Could `resolve_door_positions` suffice without `cut_openings`? The evidence rules this out (R09’s failed publication). However, alternative workflows (e.g., using pre-existing wall solids) might bypass `extrude_walls`, but this instance’s starting stock does not include `wall_solids`.  

**Unresolved Cases:**  
- If `wall_solids` were already present in the starting stock, `extrude_walls` might be redundant. However, the trajectory’s starting stock includes only `assembled_plan`, `metric_mosaic`, and `source_sheets`, implying `wall_solids` must be generated.  
- The order of `split_intersections` and `weld_endpoints` (steps 2–3) may vary without affecting the final model, but this instance’s steps are not sufficient to confirm.  

**Applicability:**  
This skill applies to workflows requiring walls with openings. It does not establish an "always" rule (e.g., `extrude_walls` may be optional in other contexts) but confirms its necessity in this instance.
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

<trajectory_skill id="R12">


### Provisional Skill:  
**Sequence of Processing Steps for Complete Model Assembly**  
In the trajectory R12, the successful completion of the work order required the following ordered processing steps:  
1. **Trace rooms** to establish `room_boundaries`.  
2. **Build floor slabs** using `floor_slabs`.  
3. **Construct wall footprints** to generate `wall_footprints`.  
4. **Extrude walls** into full-height solids (`wall_solids`).  
5. **Resolve door positions** to determine `door_positions`.  
6. **Cut openings** in walls to produce `walls_with_openings`.  
7. **Publish** the final deliverable `complete_model` once all prerequisites are met.  

**Observations Establish:**  
- The sequence ensures all required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, etc.) are generated and available for the final publication.  
- The starting_stock included `assembled_plan` and `metric_mosaic`, which were not modified, indicating they are prerequisites or intermediate artifacts.  
- The order of operations (e.g., extruding walls before cutting openings) aligns with logical dependencies (walls must exist before openings are cut).  

**Untested Possibilities:**  
- Alternative sequences (e.g., resolving door positions before extruding walls) might still work in other cases, but this trajectory does not validate or invalidate them.  
- The role of `split_axes` or `wall_network` in this instance is untested; their absence from the final deliverable suggests they are intermediate steps not required for publication.  

**Ruled Out in This Case:**  
- Repeating completed steps (e.g., recalibrating sheets) would void the candidate, as confirmed by the irreversible failure mechanism.  
- Missing inputs (e.g., lacking `door_positions` before `cut_openings`) would prevent the workflow from proceeding, but this trajectory avoided such errors.  

**Unresolved Cases:**  
- The necessity of `metric_mosaic` and `assembled_plan` for the final deliverable remains untested; their inclusion in starting_stock may be coincidental or required for alignment.  
- The exact criteria for "complete_model" acceptance (e.g., whether all outputs must be present) are not explicitly defined in the trajectory.  

This skill applies specifically to the instance R12 and cannot be generalized as an absolute rule. Alternative workflows may exist, but this trajectory demonstrates a valid path.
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

<trajectory_skill id="R20">


### Skill: Constructing a Complete Model with Door Openings  
**Supported Rules**:  
1. **Wall Preparation Sequence**: To produce `walls_with_openings`, the workflow requires:  
   - `extrude_walls` (to generate `wall_solids`)  
   - `resolve_door_positions` (to determine door placements)  
   - `cut_openings` (to apply openings to walls).  
   This sequence is validated by trajectory **R20**, where these steps were executed in order without conflicts.  

2. **Final Assembly Dependency**: The `publish` tool requires `walls_with_openings`, `floor_slabs`, and `assembled_plan` to be present in the inventory. Trajectory **R20** confirms this, as the final `publish` step succeeded only after all three outputs were available.  

**Unresolved Cases**:  
- **Alternative Order of Operations**: While the trajectory shows `extrude_walls` preceding `resolve_door_positions`, the rules do not explicitly mandate this order. Other sequences (e.g., resolving door positions first) might be valid but were not tested in this instance.  
- **Role of `assembled_plan`**: The starting stock already included `assembled_plan`, so its presence was not contingent on prior steps. However, its integration with `walls_with_openings` and `floor_slabs` for the final model remains an untested hypothesis.  

**Evidence Rules Out**:  
- **Redundant Steps**: Tools like `calibrate_east_sheet` or `trace_rooms` were not used in the successful trajectory, indicating they are unnecessary for this specific deliverable.  
- **Missing Intermediate Outputs**: The workflow does not require `split_axes` or `wall_network` for the final model, as they were already present in the starting stock.  

**Applicability**: This skill applies to instances where the starting stock includes `assembled_plan`, `floor_slabs`, and `wall_footprints`, and the target deliverable is a complete model with door openings.
</trajectory_skill>