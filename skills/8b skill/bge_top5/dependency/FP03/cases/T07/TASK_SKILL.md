<trajectory_skill id="R09">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Extrude walls before tracing rooms**: The trajectory shows `extrude_walls` (producing `wall_solids`) must precede `trace_rooms` (producing `room_boundaries`), as wall solids are required to define room boundaries.  
2. **Resolve door positions before cutting openings**: `resolve_door_positions` (generating `door_positions`) is a prerequisite for `cut_openings` (producing `walls_with_openings`), as door positions determine where openings are made.  
3. **Build floor slabs after extruding walls**: `build_floor_slabs` (producing `floor_slabs`) follows `extrude_walls`, implying floor slabs are constructed after wall structures are complete.  
4. **Dependence on starting stock**: The initial inventory included `assembled_plan`, `wall_network`, and calibrated sheets (`east_metric`, `west_metric`), which were reused without additional processing, suggesting these are foundational artifacts.  

**Applicability:**  
This sequence applies to work orders requiring wall extrusion, room boundary tracing, floor slab construction, and door opening integration. The order of operations is critical to avoid voiding the candidate model (e.g., cutting openings without resolved door positions).  

**Unresolved Cases:**  
- **Alternative paths**: The trajectory does not use `stitch_sheets` or `calibrate_mosaic`, which might be required for other configurations (e.g., non-assembled plans).  
- **Calibration dependency**: The starting stock includes `east_metric` and `west_metric`, but their role in the successful trajectory is untested; they may or may not be necessary depending on the initial plan state.  
- **Tool redundancy**: `split_intersections` and `weld_endpoints` are not used here, but their absence does not invalidate the sequence, as the existing `wall_network` and `split_axes` may suffice.  

**Caveats:**  
This skill is derived from a single successful trajectory (R09) and cannot establish universal rules. For example, `calibrate_mosaic` might be required in cases where fragments are not pre-assembled. Always verify dependencies based on the starting stock and required output.  

**Cited Evidence:**  
- Trajectory R09: `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish` achieved task success.  
- Observations confirm irreversible progress and no voided candidates, validating the sequence.
</trajectory_skill>

<trajectory_skill id="R14">


### Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Wall Foundation First**: `build_wall_footprints` → `extrude_walls` → `cut_openings` (walls_with_openings) is required to create structurally valid walls with openings.  
2. **Room Boundaries and Floors**: `trace_rooms` → `build_floor_slabs` ensures rooms are defined before floors are constructed.  
3. **Door Integration**: `resolve_door_positions` must precede `cut_openings` to align openings with door placements.  
4. **Final Publication**: `publish` depends on all artifacts (`walls_with_openings`, `floor_slabs`, `room_boundaries`, `assembled_plan`) being present.  

**Observations Establish**:  
- The trajectory validates that the sequence of operations in R14 (steps 1–7) satisfies the required output `complete_model` for the target deliverable.  
- `cut_openings` (step 6) depends on `resolve_door_positions` (step 5) and `wall_solids` (step 2), confirming dependency chains.  
- `publish` (step 7) is only valid when all required artifacts are in `available_outputs`, as evidenced by the terminal `publication_accepted` status.  

**Untested Possibilities**:  
- Alternative ordering of `trace_rooms` and `build_floor_slabs` might still yield valid results, though this trajectory confirms their current sequence.  
- Replacing `cut_openings` with direct wall modification tools (not in the toolset) could be viable but is untested here.  

**Ruled Out**:  
- Skipping `resolve_door_positions` would prevent `cut_openings` from functioning, as evidenced by the dependency in step 6.  
- Reusing incomplete outputs (e.g., `wall_footprints` without `extrude_walls`) would void the candidate, as seen in the irreversible failure rule.  

**Applicability**: This skill applies to instances with similar starting_stock (e.g., `assembled_plan`, `split_axes`, `wall_network`) and target deliverables requiring walls, rooms, and openings. Alternative explanations (e.g., different calibration steps) are preserved but untested.  

**Citation**: Trajectory R14 (FP03) demonstrates the validated sequence, with `process_score` reaching 1.0 upon successful publication.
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

<trajectory_skill id="R20">


### Provisional Skill:  
**Sequence for Floor Slab Generation**  
To produce `floor_slabs`, first execute `weld_endpoints` to create `wall_network`, then `trace_rooms` to derive `room_boundaries`, and finally invoke `build_floor_slabs`. Publication is valid once `floor_slabs` is in the inventory.  

### Observations & Applicability:  
- **Supported by Trajectory R20**: The steps `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish` directly produced the required output `floor_slabs` with a successful task outcome (`task_success`: true).  
- **Dependencies Established**:  
  - `weld_endpoints` (produces `wall_network`) and `trace_rooms` (produces `room_boundaries`) are prerequisites for `build_floor_slabs`.  
  - `floor_slabs` is only generated after these intermediate steps.  
- **Rules Out Alternatives**:  
  - No other tool in the inventory (e.g., `calibrate_mosaic`, `cut_openings`, etc.) produces `floor_slabs` directly.  
  - Reordering steps (e.g., skipping `trace_rooms`) would leave `room_boundaries` missing, invalidating `build_floor_slabs`.  

### Unresolved Cases:  
- **Alternative Path**: If `room_boundaries` were derived from a different tool (e.g., `extract_wall_axes`), could `build_floor_slabs` still succeed? The evidence does not address this, so it remains untested.  
- **Edge Case**: If `wall_network` is missing, `build_floor_slabs` would fail, but this is already ruled out by the trajectory’s success.  

This skill applies to instances where `floor_slabs` is the target output and the starting inventory includes `assembled_plan`, `split_axes`, `wall_axes`, and calibrated fragments (`east_metric`, `west_metric`).
</trajectory_skill>