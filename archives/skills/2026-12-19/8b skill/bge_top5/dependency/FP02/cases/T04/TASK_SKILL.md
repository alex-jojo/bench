<trajectory_skill id="R04">


### Skill: Completing the Floor-Plan Model  
**Supported Rules:**  
1. **Extrude Walls Before Openings:** To create walls_with_openings, the wall_solids (produced by `extrude_walls`) must exist. This step is missing in the trajectory.  
2. **Cut Openings After Extrusion:** The `cut_openings` tool requires wall_solids as input, which were not generated in the recorded steps.  
3. **Dependency on Wall Network:** The `weld_endpoints` output (`wall_network`) is used but does not replace the need for `extrude_walls` to form solid walls.  

**Applicability:**  
- The trajectory fails to produce `wall_solids` or `walls_with_openings`, which are critical for the `complete_model` deliverable.  
- The `resolve_door_positions` step generates `door_positions`, but without `walls_with_openings`, the openings cannot be applied to the walls.  

**Unresolved Cases:**  
- **Untested Possibility:** The `extrude_walls` and `cut_openings` steps might be required to satisfy the `complete_model` requirement.  
- **Evidence Rules Out:** The existing steps (e.g., `weld_endpoints`, `trace_rooms`, `build_floor_slabs`) are insufficient alone, as the publication was rejected.  

**Trajectory Reference:**  
- **R04 (FP02):** The missing `extrude_walls` and `cut_openings` steps are inferred as critical for the deliverable, despite the trajectory’s failure.  

**Preserved Alternatives:**  
- The `assembled_plan` and `metric_mosaic` might not require additional steps, but their integration with walls and openings remains unverified.  
- The `source_sheets` and `split_axes` are already present, but their role in the final model is not explicitly tied to the rejection.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Wall Openings Preparation Sequence

**Supported Rule:**  
To produce `walls_with_openings`, the following steps must be executed in order:  
1. **Build wall footprints** (`build_wall_footprints`) to generate `wall_footprints`.  
2. **Extrude walls** (`extrude_walls`) using `wall_footprints` to create `wall_solids`.  
3. **Resolve door positions** (`resolve_door_positions`) to determine `door_positions` (requires a valid `wall_network`).  
4. **Cut openings** (`cut_openings`) using `wall_solids` and `door_positions` to produce `walls_with_openings`.  

**Applicability:**  
This sequence is validated by trajectory **R06**, where these steps were executed without failure. The `wall_network` (generated via `split_intersections` and `weld_endpoints`) is a prerequisite for `resolve_door_positions`, as observed in the inventory progression.  

**Untested Possibility:**  
Alternative workflows might bypass `split_intersections` or `weld_endpoints` if a pre-existing `wall_network` is available. However, this trajectory rules out such shortcuts, as the `wall_network` was explicitly created.  

**Preserved Alternative:**  
If `wall_network` is already present (e.g., from prior operations), `split_intersections` and `weld_endpoints` may be omitted. This remains an unresolved case, as the current evidence only demonstrates the necessity of these steps in this instance.  

**Observation Cite:**  
Trajectory R06 confirms that `walls_with_openings` is only achievable after `wall_solids` and `door_positions` are available, which depends on the full sequence of steps listed above.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Model Construction Sequence  
**Supported Rules:**  
1. **Extrude walls** (`extrude_walls`) must precede **cutting openings** (`cut_openings`) to generate `wall_solids`, which are required for openings.  
2. **Resolve door positions** (`resolve_door_positions`) must occur before `cut_openings` to provide `door_positions` as input.  
3. **Trace rooms** (`trace_rooms`) requires `walls_with_openings` (from `cut_openings`) to define `room_boundaries`.  
4. **Build floor slabs** (`build_floor_slabs`) depends on `room_boundaries` to align slabs with room boundaries.  
5. **Publish** (`publish`) is valid only when all outputs (`assembled_plan`, `door_positions`, `floor_slabs`, `room_boundaries`, `walls_with_openings`, `metric_mosaic`, etc.) are present.  

**Observations Establish:**  
- The trajectory confirms that the sequence above produces a valid `complete_model` (accepted via `publish`).  
- Missing steps (e.g., skipping `extrude_walls`) would void the candidate, as `wall_solids` are prerequisites for subsequent steps.  

**Untested Possibility:**  
- Could **trace_rooms** be performed before `cut_openings`? The evidence does not address this, so it remains untested.  

**Ruled Out:**  
- Skipping `resolve_door_positions` would prevent `cut_openings` from executing, as `door_positions` is a required input.  

**Alternative Explanations:**  
- The order of `split_intersections` or `weld_endpoints` (not used in this trajectory) might affect wall networks but are not tested here.  
- The reliance on `assembled_plan` and `metric_mosaic` from starting_stock suggests these are foundational but not explicitly validated in this case.  

**Applicability:**  
This sequence applies to instances where `starting_stock` includes `assembled_plan`, `metric_mosaic`, `wall_footprints`, and `wall_network`, and the target requires fully resolved walls, openings, and floors.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: Sequential Processing for Walls with Openings  
**Supported Rule**: To produce `walls_with_openings`, the sequence `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required. This order ensures wall solids are generated from footprints, door positions are resolved for openings, and openings are cut into the solids.  

**Observations**:  
- Trajectory **R18** confirms this sequence works:  
  - `build_wall_footprints` (step 1) produces `wall_footprints`, enabling subsequent extrusion.  
  - `extrude_walls` (step 2) generates `wall_solids` from footprints.  
  - `resolve_door_positions` (step 3) identifies openings via `door_positions`.  
  - `cut_openings` (step 4) uses `door_positions` and `wall_solids` to create `walls_with_openings`.  
- The required output `walls_with_openings` is achieved only after all prior steps, aligning with the work order’s success.  

**Untested Possibility**: Could `resolve_door_positions` be skipped if openings are pre-defined?  
**Evidence Rules Out**: No, because `door_positions` is a prerequisite for `cut_openings` (step 4), and the trajectory shows it is explicitly used.  

**Alternative Explanation**: If starting stock included `walls_with_openings` directly, this sequence would not be needed. However, the starting stock explicitly lists `wall_network` and `wall_axes` but not `walls_with_openings`, necessitating the full sequence.  

**Applicability**: Valid only when starting stock lacks `walls_with_openings` and includes `assembled_plan`, `wall_network`, and `wall_axes`.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Constructing a Complete Floor-Plan Model  
**Supported Rules:**  
1. **Sequential Processing:** To achieve the target deliverable (`complete_model`), the following steps must be executed in this order:  
   - `build_floor_slabs` (produces `floor_slabs`)  
   - `build_wall_footprints` (produces `wall_footprints`)  
   - `extrude_walls` (produces `wall_solids`)  
   - `resolve_door_positions` (produces `door_positions`)  
   - `cut_openings` (produces `walls_with_openings`)  
   - `publish` (requires all prior outputs for final submission).  

2. **Dependency Chain:** The starting stock must include `assembled_plan`, `metric_mosaic`, `room_boundaries`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network` to enable subsequent operations. These inputs are critical for calibrating and structuring the model.  

**Unresolved Cases:**  
- **Alternative Pathways:** The trajectory does not test whether steps like `calibrate_east_sheet` or `stitch_sheets` could substitute for `assembled_plan` in this context. The current evidence assumes `assembled_plan` is sufficient.  
- **Reordering Flexibility:** While the trajectory follows a linear sequence, the rules do not explicitly rule out reordering steps like `split_intersections` or `weld_endpoints` if their outputs are already present in the starting stock.  

**Observations from Trajectory R20 (FP02):**  
- All steps completed without irreversible failures, confirming the validity of the sequence.  
- The final `publish` action succeeded, indicating the required outputs (`floor_slabs`, `walls_with_openings`, etc.) were fully realized.  
- No evidence exists to validate or invalidate the necessity of calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) in this instance.  

This skill applies to cases where the starting stock includes the specified preconditions and the deliverable requires structured walls, floors, and door openings. Alternative workflows may exist but are not tested here.
</trajectory_skill>