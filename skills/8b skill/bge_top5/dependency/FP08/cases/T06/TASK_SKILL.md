<trajectory_skill id="R01">


### Provisional Skill: **Resolving Door Positions Requires Wall Network and Room Boundaries**

**Supported Rules:**  
In the observed trajectory (R01), the successful resolution of door positions (`resolve_door_positions`) occurred after completing `weld_endpoints`, `build_wall_footprints`, and `trace_rooms`. This implies that the tool `resolve_door_positions` depends on the existence of a coherent wall network (`wall_network`) and room boundaries (`room_boundaries`) to determine model coordinates for openings. The absence of prior steps like `extrude_walls` or `cut_openings` suggests that this instance did not require explicit wall solids or openings to locate doors, but rather relied on structural relationships between walls and rooms.

**Applicability:**  
This workflow is valid when the following outputs are available:  
- `wall_network` (from `weld_endpoints`)  
- `wall_footprints` (from `build_wall_footprints`)  
- `room_boundaries` (from `trace_rooms`)  
These artifacts provide the spatial and structural context necessary for associating door positions with the model.  

**Unresolved Cases:**  
- **Alternative Path:** If `extrude_walls` or `cut_openings` were used, would `resolve_door_positions` still function? This trajectory does not test this possibility.  
- **Generalization:** The skill assumes that wall footprints and room boundaries suffice for door positioning, but other configurations (e.g., fragmented plans, non-standard layouts) may require additional steps like calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or stitching sheets (`stitch_sheets`).  

**Citation:**  
Trajectory R01 demonstrates that `resolve_door_positions` can be executed after `build_wall_footprints` and `trace_rooms`, confirming its viability under these conditions. However, this does not preclude other valid workflows.
</trajectory_skill>

<trajectory_skill id="R10">


### Skill: Sequential Processing for Floor-Plan Completion  
**Supported Rules**:  
1. **Room Boundaries First**: `trace_rooms` must precede `build_floor_slabs` to define floor slab boundaries.  
2. **Door Positioning Before Openings**: `resolve_door_positions` must occur before `cut_openings` to locate openings accurately.  
3. **Wall Solids Availability**: If `wall_solids` is in starting_stock, skip `extrude_walls` (as in this case).  
4. **Final Publication**: `publish` requires all outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`, etc.) to be present.  

**Applicability**:  
Valid for instances where `wall_solids` is already in starting_stock, ensuring `cut_openings` can proceed without `extrude_walls`.  

**Unresolved Cases**:  
- If `wall_solids` is absent, `extrude_walls` may be required (not tested here).  
- Calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`) were unused; their necessity depends on missing `assembled_plan` or `metric_mosaic`.  

**Citations**:  
- Trajectory `R10` confirms success with `wall_solids` in starting_stock.  
- Steps 1–5 demonstrate the required sequence without extruding walls.  

**Alternative Explanations**:  
- The absence of `calibrate_mosaic` suggests the `metric_mosaic` in starting_stock was sufficient for alignment.  
- `split_intersections` or `extract_wall_axes` were not used, implying their outputs were redundant or already satisfied by prior steps.
</trajectory_skill>

<trajectory_skill id="R11">


### Skill: Resolving Door Positions Requires Walls with Openings  
**Supported Rule**: The `resolve_door_positions` tool requires the `walls_with_openings` output to function successfully. This dependency is inferred from the failure of `resolve_door_positions` in trajectory R11, where `walls_with_openings` was absent from the inventory.  

**Applicability**: This rule applies when the target deliverable is `door_positions`, and the workflow includes `resolve_door_positions` as a step. It mandates that `cut_openings` must be executed prior to `resolve_door_positions` to generate `walls_with_openings`.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `resolve_door_positions` operate with alternative inputs (e.g., `wall_solids` and `split_axes`)? The evidence rules this out in this instance, as the failure occurred despite these outputs being present.  
- **Alternative Explanation**: If `walls_with_openings` is not explicitly required, the failure might stem from missing intermediate steps (e.g., `trace_rooms` or `extract_wall_axes`). However, the trajectory’s failure directly correlates with the absence of `walls_with_openings`, making this the most plausible explanation.  

**Citation**: Trajectory R11 (step 4) shows `resolve_door_positions` failing with `candidate_void` when `walls_with_openings` was not in the inventory. This establishes the necessity of `walls_with_openings` for the tool’s success.  

**Note**: This rule is provisional and applies to the instance’s context. Other workflows may require different dependencies.
</trajectory_skill>

<trajectory_skill id="R19">


### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `extrude_walls → resolve_door_positions → cut_openings` is required.  
**Applicability**: Valid when `wall_solids` (from `extrude_walls`) and door positions (from `resolve_door_positions`) are available.  
**Unresolved Cases**:  
- **Alternative Path**: Could `cut_openings` operate without `resolve_door_positions` if openings are pre-defined?  
- **Dependency Gaps**: If `wall_solids` is missing, `cut_openings` fails (observed in R19).  
**Evidence**: Trajectory R19 confirms success via this sequence, but no other paths are tested.  
**Excluded Possibility**: `stitch_sheets` or `calibrate_*` tools are irrelevant here, as the workflow bypasses fragment registration/metric calibration.  

**Caveat**: This sequence works for FP08 but may vary in other instances.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rules:**  
1. **Floor Slabs and Walls Must Be Constructed First:**  
   - `build_floor_slabs` and `extrude_walls` are prerequisites for the final model. Observations in trajectory R20 confirm that `floor_slabs` and `wall_solids` are generated before resolving door positions or cutting openings.  
   - **Applicability:** Required for any instance with a "complete_model" target.  
   - **Unresolved Case:** If floor slabs or walls are missing from starting_stock, this step would fail, but the trajectory assumes these are available.  

2. **Door Openings Require Intermediate Steps:**  
   - `resolve_door_positions` must precede `cut_openings` to produce `walls_with_openings`. Trajectory R20 validates this dependency.  
   - **Applicability:** Mandatory for models with scheduled door openings.  
   - **Untested Possibility:** Could door positions be inferred without explicit resolution? The evidence rules this out here, as `door_positions` is a required input for `cut_openings`.  

3. **Final Publication Depends on All Artifacts:**  
   - `publish` requires `floor_slabs`, `wall_solids`, `walls_with_openings`, and other components (e.g., `assembled_plan`, `room_boundaries`). Trajectory R20’s successful publication confirms this.  
   - **Applicability:** General rule for deliverables requiring full model integration.  
   - **Alternative Explanation:** If `walls_with_openings` is missing, publication would fail. This aligns with the trajectory’s success.  

**Citations:**  
- Trajectory R20 (steps 1–5) demonstrates the sequence and dependencies.  
- Observations in steps 1–4 show incremental output creation.  
- The final `publish` step in step 5 confirms all required outputs are present.  

**Limitation:** This sequence is validated for FP08 but may not apply universally (e.g., if starting_stock differs).
</trajectory_skill>