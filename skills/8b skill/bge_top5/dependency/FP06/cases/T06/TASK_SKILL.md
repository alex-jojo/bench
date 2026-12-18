<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution Dependency  
**Supported Rule**: To produce `door_positions`, the sequence `calibrate_mosaic → extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions` is required.  
**Observations**:  
- Trajectory R01 successfully generates `door_positions` only after completing all preceding steps (steps 1–5).  
- The `assembled_plan` (from starting_stock) and `metric_mosaic` (from `calibrate_mosaic`) are prerequisites for subsequent wall-related operations.  
- `split_intersections` and `weld_endpoints` are critical for forming a coherent `wall_network`, which is necessary for accurate door positioning.  

**Untested Possibility**:  
- Could `resolve_door_positions` be executed earlier without `split_intersections` or `weld_endpoints`? The evidence does not rule this out, but the observed trajectory explicitly requires these steps.  

**Alternative Explanations**:  
- The dependency might arise from the need to align wall axes and resolve geometric conflicts before locating openings.  
- Other trajectories might bypass some steps if starting_stock includes intermediate outputs (e.g., pre-split axes).  

**Applicability**: Valid only when `assembled_plan` and `source_sheets` are present.
</trajectory_skill>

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

<trajectory_skill id="R06">


### Skill: Resolving Door Positions Requires Explicit Tool Invocation  
**Supported Rule**: To generate `door_positions`, the `resolve_door_positions` tool must be executed. This step is critical for fulfilling the target output of "Deliver the scheduled door positions in model coordinates."  

**Observations**:  
- The trajectory failed to produce `door_positions`, as it was not included in the final `available_outputs` list.  
- The `resolve_door_positions` tool, which explicitly produces `door_positions`, was never invoked in the sequence of actions.  
- The publication step failed due to the absence of the required output, confirming that `door_positions` was not generated.  

**Untested Possibility**:  
- Could alternative tools (e.g., `cut_openings`, `extrude_walls`) indirectly infer door positions? The evidence rules this out, as no such dependency is established in the recorded steps.  

**Applicability**:  
- This rule applies to instances requiring `door_positions` as a deliverable. It does not preclude scenarios where other workflows might achieve the same outcome, but this trajectory demonstrates the necessity of `resolve_door_positions` in the given context.  

**Trajectory Reference**:  
- **ID**: R06 (FP06)  
- **Key Step**: Missing invocation of `resolve_door_positions` leading to publication rejection.  

**Preserved Alternative**:  
- If `door_positions` were derived from prior outputs (e.g., `walls_with_openings`), this would require explicit validation. However, the current evidence does not support such a pathway.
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