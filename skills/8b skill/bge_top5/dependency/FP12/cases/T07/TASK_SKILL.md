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

<trajectory_skill id="R18">


### Skill: Wall Openings Require Door Position Resolution  
**Supported Rules**:  
1. **Sequence Dependency**: To produce `walls_with_openings`, the steps `resolve_door_positions` and `cut_openings` must follow `extrude_walls` (which depends on `build_wall_footprints`).  
   - **Applicability**: Confirmed by trajectory R18, where `resolve_door_positions` (step 3) and `cut_openings` (step 4) were critical to achieving the target output.  
   - **Observation**: The `walls_with_openings` output was only available after resolving door positions (step 3) and cutting openings (step 4).  

2. **Prerequisite Inputs**: `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) are mandatory inputs for `cut_openings`.  
   - **Applicability**: Validated by the trajectory’s inventory progression, where `wall_solids` and `door_positions` were present before `cut_openings` was executed.  

**Unresolved Cases**:  
- **Alternative Path**: Could `cut_openings` be executed without `resolve_door_positions`?  
  - **Ruled Out**: The trajectory explicitly requires `resolve_door_positions` to generate `door_positions`, which is a prerequisite for `cut_openings` (as `cut_openings` depends on model coordinates for openings).  
- **Starting Stock Overlap**: Could `wall_network` or `wall_axes` (from starting stock) replace `build_wall_footprints`?  
  - **Untested**: The trajectory used `build_wall_footprints` but did not leverage existing `wall_network` or `wall_axes`. This could be an alternative, but the evidence does not confirm or refute it.  

**Caveats**:  
- This skill applies to cases where door positions are not precomputed (e.g., missing `door_positions` in starting stock).  
- The sequence assumes `wall_solids` are explicitly generated; if they are already present (e.g., from starting stock), `extrude_walls` may be skipped.  

**Cited Evidence**: Trajectory R18 (steps 1–4) confirms the sequence’s validity but does not test alternatives.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Wall Openings Require Sequential Extrusion, Door Positioning, and Cutting  

**Supported Rules:**  
1. **Extrude walls first** (`extrude_walls`) to generate `wall_solids`, which are prerequisites for determining door positions.  
2. **Resolve door positions** (`resolve_door_positions`) using `wall_solids` to define openings.  
3. **Cut openings** (`cut_openings`) after resolving door positions to produce `walls_with_openings`.  

**Applicability:**  
This sequence is required when the target deliverable includes walls with scheduled door openings. The starting inventory must include `wall_solids` (from `extrude_walls`) and other foundational outputs like `assembled_plan` or `room_boundaries` to ensure compatibility with downstream steps.  

**Unresolved Cases:**  
- If `wall_solids` are missing from the inventory, `resolve_door_positions` or `cut_openings` cannot proceed, necessitating prior extrusion.  
- Alternative workflows (e.g., calibrating fragments via `calibrate_east_sheet` or `calibrate_west_sheet`) are unrelated to this skill and may coexist independently.  

**Cited Evidence:**  
- **Trajectory R19** confirms successful completion via `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
- Observations show `walls_with_openings` is only generated after `door_positions` and `wall_solids` are available, ruling out reverse dependencies.  

**Note:** This sequence does not apply to cases where openings are pre-defined without wall extrusion (e.g., structural elements pre-existing in `starting_stock`).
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