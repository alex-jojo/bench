<trajectory_skill id="R03">


### Provisional Skill: Door Position Resolution Dependency  
**Supported Rule**: Resolving door positions (`resolve_door_positions`) requires prior completion of wall axis extraction (`extract_wall_axes`), intersection splitting (`split_intersections`), endpoint welding (`weld_endpoints`), and room tracing (`trace_rooms`). These steps establish the geometric framework for aligning openings with model coordinates.  

**Applicability**: This sequence is validated in trajectory R03, where `resolve_door_positions` (step 7) is executed only after `split_intersections` (step 4), `weld_endpoints` (step 5), and `trace_rooms` (step 6). The availability of `door_positions` in the inventory post-step 7 confirms its dependency on these prior operations.  

**Unresolved Cases**:  
- **Alternative Path**: If `wall_solids` or `wall_network` were already present, could `resolve_door_positions` bypass `trace_rooms`? The evidence does not test this, so it remains unconfirmed.  
- **Tool Order Flexibility**: Could `calibrate_east_sheet` or `stitch_sheets` be reordered without affecting the final outcome? Trajectory R03’s success does not rule out alternative sequences for these steps.  

**Observation**: The trajectory’s success (task_success: true) validates the dependency chain but does not generalize to all scenarios. Subsequent tasks must test whether this sequence is universally required or context-specific.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Door Position Resolution Dependency**

**Supported Rules:**  
1. **Required Output Absence:** The trajectory failed to produce `door_positions`, the deliverable target, despite completing steps that generated `assembled_plan`, `wall_axes`, and calibrated sheets. This establishes that **`resolve_door_positions` is a mandatory step** for the task, as its absence directly caused the publication rejection.  
2. **Order of Operations:** The sequence `calibrate_west_sheet → stitch_sheets → extract_wall_axes` is valid for assembling geometry but **does not inherently trigger door-position resolution**. Thus, `resolve_door_positions` must be explicitly called after wall-related operations (e.g., `extrude_walls` or `split_intersections`) to locate openings.  

**Untested Possibilities:**  
- **Alternative Predecessors:** It is untested whether `resolve_door_positions` could depend on outputs like `walls_with_openings` (from `cut_openings`) or `split_axes` (from `split_intersections`) instead of `wall_axes`.  
- **Tool Reusability:** The tool `resolve_door_positions` might require additional inputs (e.g., `door_schedule` or `model_coordinates`) not tracked in this trajectory.  

**Ruled Out Cases:**  
- **Redundant Steps:** The trajectory’s steps (calibration, stitching, axis extraction) are insufficient alone to satisfy the task, proving that **`resolve_door_positions` cannot be omitted**.  
- **Premature Publication:** Publishing before `door_positions` was generated (step 4) was invalid, confirming that **all required outputs must be present** for submission.  

**Preserved Alternatives:**  
- The exact dependencies of `resolve_door_positions` (e.g., whether `wall_solids` or `wall_network` is required) remain unresolved.  
- The role of `calibrate_mosaic` or `metric_mosaic` in aligning door positions is unexplored in this context.  

**Applicability:** This skill applies to tasks requiring door-position tables, emphasizing the necessity of explicitly invoking `resolve_door_positions` after wall geometry is fully defined.  

**Citations:** Trajectory R06 (FP03) observes the failure to produce `door_positions`, rejecting publication. The absence of `resolve_door_positions` in the workflow directly correlates with task failure.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Sequential Wall Network Preparation for Door Position Resolution  
**Supported Rules:**  
1. **Dependent Processing Order:**  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `resolve_door_positions` is required to derive `door_positions`.  
   - This sequence ensures wall axes are split, endpoints are welded into a network, rooms are traced, and openings are resolved in model coordinates.  

2. **Inventory Prerequisites:**  
   - Starting with `assembled_plan`, `east_metric`, and `west_metric` (from `source_sheets`), calibration and axis processing are mandatory before resolving door positions.  

**Applicability:**  
Valid for work orders requiring `door_positions` as the deliverable, where wall networks and room boundaries are explicitly needed.  

**Unresolved Cases:**  
- **Alternative Path:** Could `trace_rooms` or `split_intersections` be omitted in other contexts? The evidence here rules this out for this instance, as missing steps would void the chain (e.g., `split_intersections` is required for `weld_endpoints`).  
- **Parallel Processing:** Could steps like `calibrate_east_sheet` or `calibrate_west_sheet` be interleaved? The trajectory does not test this, so it remains unverified.  

**Citation:** Trajectory `R11` (FP03) demonstrates this sequence as successful, with `door_positions` achieved via incremental dependencies. The process score (1.0) confirms acceptance.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Floor-Plan Completion Sequence  
**Applicability:** When starting_stock includes `assembled_plan`, `east_metric`, `room_boundaries`, `source_sheets`, `split_axes`, `wall_axes`, `wall_network`, and `west_metric`, and the target is to deliver a `complete_model` with scheduled door openings.  

**Supported Rules:**  
1. **Sequential Dependency:**  
   - `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish` is a validated sequence for achieving the required output.  
   - Each step’s output is a prerequisite for the next (e.g., `wall_solids` from `extrude_walls` is needed for `cut_openings`).  

2. **Critical Path:**  
   - The workflow prioritizes structural elements (`floor_slabs`, `wall_solids`) before addressing openings (`door_positions`, `walls_with_openings`).  

**Untested Possibilities:**  
- Alternative orderings (e.g., resolving door positions before extruding walls) may work in different contexts but are not validated here.  
- The role of `calibrate_mosaic` or `stitch_sheets` in this instance was bypassed, leaving their necessity unresolved.  

**Evidence-Ruled Out:**  
- Repeating steps (e.g., `build_wall_footprints` after `wall_solids` is created) would void the candidate, as confirmed by the irreversible failure mechanism.  
- Skipping `resolve_door_positions` would leave `cut_openings` incomplete, as observed in the trajectory’s step 4.  

**Reservations:**  
- This sequence assumes the starting_stock includes all non-processed artifacts (e.g., `assembled_plan`). Variations with missing inputs may require adjustments.  
- The `publish` tool’s acceptance depends on all required outputs being present, as demonstrated in the terminal step.  

**Citation:** Trajectory R18 (FP03) confirms the sequence’s validity under the given conditions.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Wall Network Completion and Floor Slab Integration**

**Supported Rules:**  
1. **Sequential Dependency:** After assembling the plan (`assembled_plan`) and creating the wall network (`wall_network`), **`build_floor_slabs`** must be executed to generate `floor_slabs` before final publication.  
2. **Door Opening Integration:** The `cut_openings` tool (producing `walls_with_openings`) and `resolve_door_positions` (producing `door_positions`) are required to satisfy the target deliverable of "walls with all scheduled door openings."  
3. **Room Boundaries:** The `trace_rooms` tool (producing `room_boundaries`) is necessary to fully define the complete model, as it identifies enclosed rooms.  

**Applicability:**  
This sequence applies to work orders requiring a complete model with floors, walls, and door openings. The trajectory **R19** failed because these steps were omitted, leaving critical outputs missing.  

**Unresolved Cases:**  
- **Alternative Explanation:** If the target deliverable explicitly excludes door openings (e.g., a "walls-only" model), `cut_openings` and `resolve_door_positions` might be unnecessary. However, the task explicitly mandates "walls with all scheduled door openings," ruling this out in this instance.  
- **Untested Possibility:** The `calibrate_mosaic` tool (producing `metric_mosaic`) could theoretically replace `calibrate_east_sheet` and `calibrate_west_sheet`, but the trajectory’s success depends on the existing calibration steps.  

**Observations:**  
- **Confirmed:** The trajectory’s failure (publication rejection) directly correlates with missing outputs (`floor_slabs`, `walls_with_openings`, `door_positions`, `room_boundaries`).  
- **Ruled Out:** The absence of `build_floor_slabs` and related tools invalidates the complete model, confirming their necessity for the target deliverable.  

**Citation:** Trajectory `R19` (FP03) demonstrates that omitting these steps leads to rejection, establishing their critical role in the workflow.
</trajectory_skill>