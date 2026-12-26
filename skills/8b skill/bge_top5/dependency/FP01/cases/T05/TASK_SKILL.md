<trajectory_skill id="R05">


### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required. This is inferred from the successful trajectory where each step's output was a prerequisite for the next.  

**Applicability**:  
- **Confirmed**: The order of operations is critical. For example, `resolve_door_positions` (step 3) must precede `cut_openings` (step 4) to locate openings in model coordinates.  
- **Unresolved**: The trajectory does not address alternative paths (e.g., using `split_intersections` or `weld_endpoints` before `extrude_walls`). These tools may or may not be relevant depending on the starting stock.  

**Excluded Possibilities**:  
- **Rules Out**: Skipping `resolve_door_positions` (e.g., attempting `cut_openings` directly on `wall_solids`) would fail, as evidenced by the irreversible failure in step 3 if this step were omitted.  
- **Untested**: The role of `stitch_sheets` or `calibrate_mosaic` in this workflow is not addressed, as they were not used in the successful trajectory.  

**Limitation**: This rule applies to the specific instance where `starting_stock` included `wall_network` and `room_boundaries`, which may not generalize to all scenarios. A single example cannot confirm that this sequence is universally required.  

**Citation**: Trajectory `R05` (FP01) demonstrates the sequence leading to `walls_with_openings` with `task_success`: true.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rules:**  
1. **Extrude walls** (`extrude_walls`) must precede **resolving door positions** (`resolve_door_positions`) to generate `wall_solids`, which are required for `door_positions` and subsequent `walls_with_openings`.  
2. **Cut openings** (`cut_openings`) depends on both `door_positions` and `wall_solids` to produce `walls_with_openings`.  
3. **Trace rooms** (`trace_rooms`) requires `wall_network` (from starting_stock) and `wall_axes` (from starting_stock) to derive `room_boundaries`, which are needed for `floor_slabs`.  
4. **Build floor slabs** (`build_floor_slabs`) depends on `room_boundaries` and `wall_solids` to produce `floor_slabs`.  
5. **Publish** (`publish`) is valid only when all required outputs (`assembled_plan`, `walls_with_openings`, `floor_slabs`, `room_boundaries`, etc.) are present.  

**Applicability:**  
This sequence is validated by trajectory **R10**, where each step incrementally increases the `process_score` and culminates in a successful publication. The order ensures dependencies are met (e.g., `wall_solids` → `door_positions` → `walls_with_openings`).  

**Untested Possibilities:**  
- Could `trace_rooms` be reordered before `cut_openings`? The evidence does not rule this out, as `room_boundaries` and `walls_with_openings` might be independent in some workflows.  
- Could `calibrate_mosaic` or `stitch_sheets` be used to replace `assembled_plan`? The starting_stock includes `assembled_plan`, so its necessity is untested here.  

**Ruled Out Cases:**  
- Skipping `extrude_walls` would prevent `wall_solids`, which are critical for `cut_openings` and `walls_with_openings`.  
- Reusing `wall_network` (from starting_stock) without `split_axes` or `wall_axes` is invalid, as these are prerequisites for `wall_network` in other contexts.  

**Alternative Explanations:**  
This trajectory may not account for workflows where `calibrate_mosaic` or `stitch_sheets` are used earlier. The skill assumes the given sequence is optimal but does not exclude other valid paths.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Wall Openings Require Calibration and Extrusion  
**Supported Rules**:  
1. **Calibration is prerequisite**: Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching them (`stitch_sheets`) establishes a unified coordinate system necessary for subsequent operations.  
2. **Extrusion precedes openings**: To produce `walls_with_openings`, wall solids (`wall_solids`) must first be generated via `extrude_walls`. This step is missing in the trajectory.  
3. **Door positioning is critical**: `resolve_door_positions` must be executed before `cut_openings` to define openings in model coordinates.  

**Applicability**:  
- **Valid in this case**: The trajectory successfully calibrates and stitches sheets but skips extrusion and door resolution, directly causing the publication rejection.  
- **Untested possibility**: Could `cut_openings` operate without explicit door positions? The evidence rules this out here, as the missing `door_positions` (required input for `cut_openings`) invalidates the step.  

**Unresolved Cases**:  
- If `wall_solids` are already present from prior steps (not observed here), `cut_openings` might proceed without extrusion. However, this scenario is not validated in the trajectory.  
- The role of `trace_rooms` or `extract_wall_axes` in enabling openings is untested.  

**Citation**: Trajectory R11 (FP01) demonstrates failure due to absence of `extrude_walls` and `resolve_door_positions`, confirming that calibration alone is insufficient.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Wall Openings Workflow  
**Rule**: To deliver *walls_with_openings*, sequentially execute:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to resolve axis crossings.  
3. **Weld endpoints** (`weld_endpoints`) to form a continuous wall network.  
4. **Build wall footprints** (`build_wall_footprints`) from the network.  
5. **Extrude walls** (`extrude_walls`) to create full-height solids.  
6. **Resolve door positions** (`resolve_door_positions`) to locate openings.  
7. **Cut openings** (`cut_openings`) using resolved positions.  
8. **Publish** (`publish`) the final output.  

**Applicability**: Valid when starting stock includes `assembled_plan`, `east_metric`, `source_sheets`, and `west_metric`. Requires no prior wall solids or openings.  

**Observations**:  
- The trajectory confirms this sequence produces `walls_with_openings` with no irreversible failures.  
- Each step’s output is a prerequisite for the next (e.g., `wall_axes` → `split_axes` → `wall_network`).  
- The final `publish` action is accepted, validating the workflow.  

**Unresolved Cases**:  
- **Alternative paths**: Could `build_wall_footprints` be skipped if footprints are inferred from `assembled_plan`? The evidence does not test this.  
- **Tool redundancy**: `stitch_sheets` or `calibrate_mosaic` are unused here; their necessity for other configurations is untested.  

**Caveat**: This sequence works for this instance but does not generalize to all scenarios (e.g., pre-existing wall solids or different fragment calibration methods).
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required.  
**Applicability**: Valid when starting stock includes `assembled_plan`, `wall_axes`, `east_metric`, and `west_metric`. The `cut_openings` step depends on prior wall solid generation and door position resolution.  
**Observations**:  
- Trajectory R18 successfully completes all steps, with `walls_with_openings` generated after `resolve_door_positions` (step 6).  
- The `publish` tool is valid only after `walls_with_openings` is in inventory (step 7).  
**Unresolved Cases**:  
- If `door_positions` is missing, `cut_openings` cannot proceed.  
- Alternative paths (e.g., skipping `split_intersections`) may fail, but this sequence is confirmed effective here.  
**Caveat**: This rule applies to the instance where `assembled_plan` and metric calibrations (`east_metric`, `west_metric`) are present. Other configurations may require adjustments.  

**Cited Evidence**: Trajectory R18 (steps 1–7), where all steps completed without failure and `walls_with_openings` was accepted.
</trajectory_skill>