<trajectory_skill id="R09">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Extrude Walls First:** `extrude_walls` must precede `cut_openings` to generate `wall_solids`, which are required for scheduling openings.  
2. **Door Position Resolution:** `resolve_door_positions` depends on `wall_network` (from `weld_endpoints`) and `split_axes` to determine openings' coordinates.  
3. **Openings Integration:** `cut_openings` requires both `walls_with_openings` (from `cut_openings`) and `door_positions` to produce finalized walls.  
4. **Floor Slabs Finalization:** `build_floor_slabs` depends on `room_boundaries` (from `trace_rooms`) and `wall_solids` to complete the model.  
5. **Publication Dependency:** `publish` is only valid when `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `metric_mosaic` are all present.  

**Applicability:**  
This sequence applies to work orders requiring a complete model with doors, rooms, and calibrated metrics. It assumes starting_stock includes `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, `wall_footprints`, and `wall_network`.  

**Unresolved Cases:**  
- Alternative sequences (e.g., calibrating sheets before extruding walls) may exist but are untested.  
- The role of `calibrate_east_sheet`/`calibrate_west_sheet` in metric alignment is not explicitly validated here.  

**Citation:**  
Trajectory `R09` (FP02) demonstrates this workflow’s success, with all steps contributing to the `complete_model` target. The terminal `publish` action was accepted, confirming the dependency chain.  

**Note:** This skill is provisional and applies only to the observed conditions. Other workflows may require adjustments based on starting_stock or target deliverables.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Sequential Processing for Complete Floor-Plan Model  
**Supported Rules**:  
1. **Wall Construction Hierarchy**:  
   - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` must occur in sequence to generate `wall_solids`, `door_positions`, and `walls_with_openings`.  
   - **Observation**: Trajectory R12 confirms this chain (steps 1–4) produces required wall components with no irreparable failures.  

2. **Room and Floor Integration**:  
   - `trace_rooms` (step 5) and `build_floor_slabs` (step 6) must follow wall processing to ensure room boundaries and floor slabs align with structural elements.  
   - **Observation**: These steps add `room_boundaries` and `floor_slabs` to the inventory, critical for the final `complete_model`.  

3. **Publication Dependency**:  
   - `publish` requires all artifacts (`assembled_plan`, `walls_with_openings`, `floor_slabs`, `room_boundaries`, etc.) from prior steps.  
   - **Observation**: Trajectory R12’s final step (step 7) succeeds only after all required outputs are available.  

**Unresolved Cases**:  
- **Alternative Orderings**: Could `trace_rooms` or `build_floor_slabs` be performed earlier? The evidence does not test this, but the current sequence avoids conflicts (e.g., floor slabs depend on room boundaries).  
- **Calibration Role**: `calibrate_east_sheet`/`calibrate_west_sheet` are in the initial stock but unused. Their absence does not invalidate the trajectory, but their potential role in `metric_mosaic` remains unexplored.  

**Applicability**: Valid for workflows where wall structures, door openings, and room boundaries are foundational to the final model.  

**Cited Trajectory**: R12 (successful publication with no irreversible failures).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Floor-Plan Completion Workflow  
**Supported Rules:**  
1. **Sequential Dependencies:**  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` are required to construct walls with openings and room boundaries.  
   - These steps form a critical path for generating `walls_with_openings` and `room_boundaries`, which are prerequisites for the final deliverable.  

2. **Publication Requirements:**  
   - The `publish` tool requires all outputs from the above steps (e.g., `walls_with_openings`, `room_boundaries`, `assembled_plan`, `metric_mosaic`) to be present in the inventory.  
   - However, the terminal outcome (`publication_rejected`) suggests missing components (e.g., `floor_slabs`) or untested dependencies (e.g., calibration steps like `calibrate_east_sheet`/`calibrate_west_sheet`).  

**Unresolved Cases:**  
- **Floor Slabs Missing:** The trajectory does not include `build_floor_slabs`, which is in the starting stock. This could be an untested possibility (floor slabs may or may not be required for the final deliverable).  
- **Calibration Gap:** The `metric_mosaic` is present but derived from `assembled_plan` and `source_sheets`, not from calibrating individual sheets (`calibrate_east_sheet`, `calibrate_west_sheet`). This could be an alternative explanation for the rejection.  

**Applicability:**  
This workflow is valid for cases where the target deliverable requires wall networks, door openings, and room boundaries. However, it does not establish whether floor slabs or calibration steps are always required.  

**Citation:** Trajectory `R16` (FP02) demonstrates the sequence but does not confirm or deny the necessity of `floor_slabs` or calibration tools.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Floor-Plan Completion Workflow  
**Supported Rules**:  
1. **Sequential Dependencies**:  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish`  
   - Each step produces an output required for the subsequent operation (e.g., `wall_solids` from `extrude_walls` is needed for `cut_openings`).  
   - The final `publish` requires all outputs listed in `starting_stock` plus `floor_slabs` and `walls_with_openings`.  

2. **Inventory Management**:  
   - Reuse pre-existing outputs (e.g., `assembled_plan`, `door_positions`, `metric_mosaic`) from `starting_stock` to avoid redundant processing.  
   - Validate inventory completeness before `publish` via `inspect` (implied by the terminal `process_score` of 1.0).  

**Applicability**:  
This workflow applies to tasks requiring a complete model with walls, floors, and door openings, given pre-existing fragments like `assembled_plan` and `door_positions`.  

**Unresolved Cases**:  
- **Alternative Order**: Could `trace_rooms` or `split_intersections` be interleaved? The evidence does not test this, but the observed success suggests strict sequentiality.  
- **Missing Prerequisites**: If `wall_solids` were absent, `cut_openings` would fail (evidenced by the trajectory’s success relying on `wall_solids` being present).  

**Cited Trajectory**: R17 (FP02) demonstrates the workflow’s validity, with all steps contributing to the `complete_model` target. The terminal `task_success` confirms the sequence’s efficacy under the given conditions.
</trajectory_skill>

<trajectory_skill id="R20">


### Skill: Floor-Plan Completion Sequence  
**Supported Rules:**  
1. **Dependent Processing Order:**  
   - `build_floor_slabs` (floor_slabs) must precede `extrude_walls` (wall_solids) and `cut_openings` (walls_with_openings).  
   - `resolve_door_positions` (door_positions) must precede `cut_openings` to locate openings in model coordinates.  
   - `extrude_walls` (wall_solids) is required for `cut_openings` to modify wall solids.  
   - `publish` requires all artifacts: `floor_slabs`, `wall_solids`, `walls_with_openings`, `assembled_plan`, `room_boundaries`, and `metric_mosaic`.  

2. **Inventory Validation:**  
   - Starting stock includes `assembled_plan`, `metric_mosaic`, `room_boundaries`, `split_axes`, `wall_axes`, and `wall_network`, which are prerequisites for downstream steps.  
   - `wall_footprints` must be built before `extrude_walls` to generate wall solids.  

**Unresolved Cases:**  
- **Alternative Order:** Could `split_intersections` or `weld_endpoints` be interleaved without violating dependencies? The trajectory does not test this.  
- **Missing Inputs:** If `wall_solids` were absent, `cut_openings` would fail, but this was not observed here.  

**Observations (R20):**  
- The trajectory successfully completes the workflow with `process_score = 1.0`, confirming the sequence works under the given starting stock.  
- The final publication was accepted (`task_success = true`), validating the dependency chain.  

**Caveats:**  
- This sequence assumes starting stock includes `assembled_plan` and `metric_mosaic`. Variations in initial inventory may require adjustments.  
- `resolve_door_positions` and `cut_openings` are critical for openings but were not tested in isolation.  

This skill applies to instances with similar starting stock and target deliverables.
</trajectory_skill>