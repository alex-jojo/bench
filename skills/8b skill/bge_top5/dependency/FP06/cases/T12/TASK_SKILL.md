<trajectory_skill id="R05">


### Provisional Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required. This chain transforms the initial `assembled_plan` and `metric_mosaic` into the final deliverable.  

**Observations**:  
- Trajectory R05 confirms this sequence works, as each step’s output (e.g., `wall_axes`, `split_axes`, `wall_network`, `wall_solids`, `door_positions`) is added to the inventory before `cut_openings` generates `walls_with_openings`.  
- The `publish` tool succeeds only after `walls_with_openings` is available, validating the dependency chain.  

**Untested Possibilities**:  
- Alternative orderings (e.g., skipping `split_intersections` or `weld_endpoints`) might still produce valid walls, but the evidence does not rule them out.  
- The necessity of `resolve_door_positions` before `cut_openings` is implied by the trajectory but not explicitly proven; other workflows might bypass it if door positions are pre-defined.  

**Applicability**: This rule applies when the starting stock includes `assembled_plan`, `metric_mosaic`, and `source_sheets`, and the target is `walls_with_openings`.  

**Caveats**: A single successful trajectory does not confirm this sequence is the only valid path. Other workflows might achieve the same result with fewer steps or different tools.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Door Position Resolution Precedes Wall Openings:** `resolve_door_positions` must precede `cut_openings` to ensure openings are accurately placed in wall solids.  
2. **Room Boundaries Require Tracing:** `trace_rooms` must occur after `cut_openings` to define room boundaries using updated wall configurations.  
3. **Floor Slabs Depend on Room Boundaries:** `build_floor_slabs` requires `trace_rooms` to generate floors aligned with room boundaries.  
4. **Final Publication Depends on All Artifacts:** `publish` is valid only when `floor_slabs`, `walls_with_openings`, and `room_boundaries` are present.  

**Observations:**  
- Trajectory R10 successfully completes the workflow by ordering `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish`, with each step’s output enabling the next.  
- Starting_stock already includes `assembled_plan`, `metric_mosaic`, and `wall_network`, but missing components (e.g., `room_boundaries`, `floor_slabs`) are generated sequentially.  

**Unresolved Cases:**  
- **Alternative Order for `trace_rooms` and `build_floor_slabs`:** While this trajectory traces rooms before building floors, other workflows might prioritize floor slabs first. This possibility remains untested.  
- **Dependency on `metric_mosaic`:** The role of `metric_mosaic` in calibration is implied but not explicitly validated against other tools like `calibrate_east_sheet` or `calibrate_west_sheet`.  

**Applicability:**  
This sequence applies to instances where the starting_stock includes `assembled_plan`, `metric_mosaic`, and foundational wall data (e.g., `wall_solids`). It assumes door positions and room boundaries are critical for finalizing the model.  

**Caveats:**  
A single trajectory cannot confirm this sequence as universally mandatory. Variations in starting_stock or deliverable requirements may necessitate different orders.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Constructing a Complete Floor-Plan Model  
**Supported Rules:**  
1. **Sequential Processing:** The workflow requires sequential application of tools to build the complete model, starting with `weld_endpoints` to form a wall network, followed by `build_wall_footprints`, `extrude_walls`, and `resolve_door_positions` to create wall solids with openings.  
2. **Dependency Chain:** Intermediate outputs (e.g., `wall_network`, `wall_solids`, `walls_with_openings`) must be generated before subsequent steps like `trace_rooms` and `build_floor_slabs` can complete the model.  
3. **Final Assembly:** The `publish` tool is valid only when all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) are in the inventory.  

**Applicability:**  
This sequence applies to work orders with starting_stock including `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`. It assumes the `metric_mosaic` already integrates calibrated fragments, eliminating the need for `calibrate_east_sheet` or `calibrate_west_sheet`.  

**Unresolved Cases:**  
- **Alternative Order:** Could `trace_rooms` or `build_floor_slabs` be reordered without breaking dependencies? The trajectory shows no evidence of alternative valid sequences.  
- **Calibration Omission:** The absence of east/west calibration steps may not apply to all instances (e.g., if `metric_mosaic` requires explicit calibration).  

**Cited Evidence:**  
- Trajectory `R14` successfully completes the task by following the above steps, confirming the validity of the dependency chain.  
- No irreversible failures or voided candidates indicate the sequence is robust for this instance.  

**Note:** This skill does not establish a universal rule but reflects the observed workflow for the given instance.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Completing a Floor-Plan Model  
**Supported Rules:**  
1. **Extrude walls first** to generate `wall_solids` (required for subsequent operations like `cut_openings`).  
   - Observations from trajectory R16 confirm that `extrude_walls` (step 1) produces `wall_solids`, which is a prerequisite for `cut_openings` (step 3).  
   - **Ruled out**: Skipping `extrude_walls` would leave no wall solids to cut openings into.  

2. **Resolve door positions** before cutting openings.  
   - `resolve_door_positions` (step 2) produces `door_positions`, which are used by `cut_openings` (step 3) to create `walls_with_openings`.  
   - **Ruled out**: Cutting openings without resolved door positions would result in unaligned openings.  

3. **Trace rooms** after walls with openings are created.  
   - `trace_rooms` (step 4) generates `room_boundaries`, which are needed for `build_floor_slabs` (step 5) to define floor slab extents.  
   - **Untested possibility**: Could `trace_rooms` be done earlier? The trajectory shows it is performed after `walls_with_openings`, but alternative workflows might exist if room boundaries are inferred from other data.  

4. **Build floor slabs** last to finalize the model.  
   - `build_floor_slabs` (step 5) produces `floor_slabs`, which, along with `walls_with_openings`, completes the `complete_model` deliverable.  
   - **Ruled out**: Building floor slabs before walls would risk misalignment with openings.  

**Unresolved Cases:**  
- The sequence of `split_intersections` or `weld_endpoints` (from starting_stock) is not explicitly tested in this trajectory. While these tools are in the inventory, their absence from the steps does not invalidate their potential use in alternative workflows.  
- The role of `calibrate_east_sheet`/`calibrate_west_sheet` (from starting_stock) is untested here, as the trajectory relies on `assembled_plan` and `metric_mosaic` directly.  

**Applicability:** This skill applies to instances where the starting_stock includes `assembled_plan`, `metric_mosaic`, `wall_footprints`, and `wall_network`, and the target deliverable requires walls with openings and floor slabs.  
**Caveat:** The trajectory does not test all permutations (e.g., reordering `trace_rooms` or omitting `split_intersections`), so alternative paths may exist.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Constructing a Complete Floor-Plan Model  
**Supported Rules**:  
1. **Sequential Processing**: To achieve a complete model, the following steps must be executed in this order:  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish`.  
   - This sequence ensures walls are solidified before openings are cut, rooms are traced, and floors are added last.  
2. **Dependency Chain**: Outputs from prior steps (e.g., `wall_solids`, `walls_with_openings`, `room_boundaries`, `floor_slabs`) are prerequisites for subsequent tools.  

**Applicability**:  
- Valid for cases where starting_stock includes `assembled_plan`, `door_positions`, `metric_mosaic`, `split_axes`, `wall_axes`, and `wall_network`.  
- Requires `publish` as the final step only when all artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are confirmed in inventory.  

**Unresolved Cases**:  
- **Alternative Order**: Could `build_floor_slabs` be executed earlier? The evidence does not rule this out, but the observed trajectory prioritizes walls and openings first.  
- **Tool Redundancy**: Could `trace_rooms` or `split_intersections` be omitted? The trajectory includes `trace_rooms`, but `split_intersections` is absent, suggesting it may not be required in this instance.  

**Cited Observations**:  
- Trajectory R20 (FP06) confirms successful execution of the sequence without irreversible failures.  
- The final `publish` action was accepted, validating the completeness of the output inventory.  

**Note**: This sequence is provisional and applies to the recorded conditions. Variations may exist in other instances.
</trajectory_skill>