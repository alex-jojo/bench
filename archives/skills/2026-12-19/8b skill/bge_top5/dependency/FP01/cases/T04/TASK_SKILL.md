<trajectory_skill id="R02">


### Provisional Skill:  
**Sequence of Operations for Floor Slab Generation**  
- **Calibrate fragments** (`calibrate_east_sheet`, `calibrate_west_sheet`) to align drawings.  
- **Assemble the plan** (`stitch_sheets`) to merge fragments into a unified coordinate system.  
- **Extract and refine wall axes** (`extract_wall_axes`, `split_intersections`, `weld_endpoints`) to form a coherent wall network.  
- **Trace rooms** (`trace_rooms`) to identify room boundaries.  
- **Build floor slabs** (`build_floor_slabs`) using room boundaries and wall networks.  

---

### Observations Established:  
1. **Calibration and assembly** (`calibrate_east_sheet`, `stitch_sheets`) are prerequisites for aligning fragments into a unified plan.  
2. **Wall processing** (`extract_wall_axes`, `split_intersections`, `weld_endpoints`) is required to create a valid wall network (`wall_network`) before tracing rooms.  
3. **Room boundaries** (`room_boundaries`) are necessary for `build_floor_slabs` to generate floor slabs.  
4. The sequence ensures all intermediate outputs are available for subsequent steps, validating the workflow.  

---

### Distinguished Possibilities:  
- **Untested possibility**: Could `split_intersections` be performed before `extract_wall_axes`? The evidence does not address this, as the trajectory assumes `extract_wall_axes` first.  
- **Ruled out**: Skipping `trace_rooms` would prevent `build_floor_slabs` from executing, as `room_boundaries` is a required input.  

---

### Caveats:  
- A single successful trajectory does not confirm this sequence is the only valid path. Alternative orders (e.g., reordering wall processing steps) may also work if outputs remain available.  
- The skill applies to cases with two fragments (east/west) and requires calibration, but may not generalize to multi-fragment or non-calibratable scenarios.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: Wall Extrusion and Opening Cuts are Required for Complete Model  
**Supported Rules**:  
1. **Extrude Walls Before Door Resolution**: To generate `walls_with_openings`, `extrude_walls` (producing `wall_solids`) must precede `cut_openings` and `resolve_door_positions`. The trajectory omitted `extrude_walls`, leaving `wall_solids` missing, which invalidated `walls_with_openings` and `door_positions` (as observed in the rejected publication).  
2. **Sequential Dependency**: `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `extrude_walls` → `cut_openings` → `resolve_door_positions` → `trace_rooms` → `build_floor_slabs` → `publish` is the required order. Deviating from this (e.g., skipping `extrude_walls`) breaks the chain.  

**Unresolved Cases**:  
- **Alternative Path**: Could `resolve_door_positions` or `trace_rooms` be executed without `walls_with_openings`? The evidence rules this out, as `door_positions` depends on `walls_with_openings` (missing in the trajectory).  
- **Tool Reuse**: Could `wall_solids` be reused from a prior instance? No, as the problem states "each processing operation that produced a listed output has already run and cannot be repeated."  

**Observations**:  
- Trajectory R08 failed at `publish` due to missing `walls_with_openings` (required for `door_positions` and `complete_model`).  
- `extrude_walls` and `cut_openings` were omitted, violating the dependency chain.  

**Applicability**: This rule applies to all instances requiring wall solids with openings. Untested cases include scenarios where wall footprints (`wall_footprints`) are pre-existing, but the evidence here rules out skipping extrusion.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Completion Workflow  
**Supported Rule**: To deliver a complete floor-plan model, the following sequence is required:  
1. **Build wall footprints** (`build_wall_footprints`) → 2. **Extrude walls** (`extrude_walls`) → 3. **Resolve door positions** (`resolve_door_positions`) → 4. **Cut openings** (`cut_openings`) → 5. **Trace rooms** (`trace_rooms`) → 6. **Build floor slabs** (`build_floor_slabs`) → 7. **Publish** (`publish`).  

**Applicability**: This order ensures walls are solidified before openings are cut, rooms are defined post-openings, and floors are finalized last. The trajectory (R09) confirms this sequence as critical for the deliverable.  

**Unresolved Cases**:  
- **Calibration steps** (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`) are absent here, though their absence does not invalidate their potential use in other instances.  
- **Alternative tool use**: The trajectory skips `split_intersections` and `weld_endpoints`, which are not required for this workflow, but their omission does not rule out their necessity in different configurations.  

**Observations**:  
- The trajectory (R09) successfully completes the task by strictly following the above sequence, with all intermediate outputs (e.g., `wall_solids`, `walls_with_openings`, `room_boundaries`) generated in order.  
- The final `publish` step is valid only after all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are in the inventory.  

**Caveat**: This rule applies to the recorded conditions (e.g., starting_stock with `assembled_plan`, `wall_network`, and `source_sheets`). Variations in starting inventory or deliverable requirements may necessitate adjustments.
</trajectory_skill>

<trajectory_skill id="R10">


### Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Extrude Walls First**: `extrude_walls` must precede `cut_openings` to generate `wall_solids`, which are required for creating `walls_with_openings`.  
2. **Door Position Resolution**: `resolve_door_positions` must follow `extrude_walls` to ensure door openings are mapped to existing wall solids.  
3. **Room Boundaries After Walls**: `trace_rooms` depends on `wall_solids` and `walls_with_openings` to define room boundaries.  
4. **Floor Slabs Final Step**: `build_floor_slabs` is executed after all structural elements (walls, openings, rooms) are resolved to finalize the model.  
5. **Publication Dependency**: `publish` requires all outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`) from the starting_stock and intermediate steps.  

**Observations**:  
- Trajectory R10 (FP01) validates this sequence, with each step producing required inputs for subsequent tools.  
- The starting_stock includes `assembled_plan`, `wall_network`, and `split_axes`, which are prerequisites for wall extrusion and room tracing.  

**Untested Possibilities**:  
- Could `trace_rooms` be reordered before `cut_openings`? The evidence does not rule this out, but the observed success relies on walls being fully defined before room boundaries.  
- Could `calibrate_mosaic` or `stitch_sheets` be used instead of `assembled_plan`? The starting_stock explicitly includes `assembled_plan`, making this irrelevant here.  

**Ruled Out Cases**:  
- Repeating `extrude_walls` after `wall_solids` is created would void the candidate (per tool rules).  
- Skipping `resolve_door_positions` would prevent `cut_openings` from executing, as door positions are a required input.  

**Applicability**: This sequence applies to instances with starting_stock containing `assembled_plan`, `wall_network`, and `split_axes`, and requiring a complete model with structural and spatial elements. Alternative workflows may exist but are not validated here.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: **Wall Openings Require Extruded Wall Solids**

**Supported Rules:**  
1. **Extrusion Precedes Openings:** To produce `walls_with_openings`, the intermediate output `wall_solids` (from `extrude_walls`) must exist. This is evidenced by the trajectory's failure to include `extrude_walls` or `cut_openings` in the workflow, resulting in the absence of `walls_with_openings` at submission.  
2. **Calibration and Stitching Alone Insufficient:** Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching them (`stitch_sheets`) generate `assembled_plan` but do not address wall geometry. This aligns with the rejection of the final `publish` step, as the required output `walls_with_openings` was never created.  

**Unresolved Cases:**  
- **Alternative Pathways:** It remains untested whether `walls_with_openings` could be generated without `wall_solids` (e.g., via direct modeling). However, the tool `cut_openings` explicitly requires `wall_solids` as input, ruling out this possibility in this instance.  
- **Dependency Order:** The trajectory does not confirm whether `extract_wall_axes` or `resolve_door_positions` are prerequisites for `cut_openings`, but their absence here does not invalidate the core rule about `wall_solids`.  

**Citation:**  
- **Trajectory R11** (FP01): The missing `extrude_walls` and `cut_openings` steps directly caused the publication rejection, confirming the necessity of `wall_solids` for `walls_with_openings`.  
- **Tool Constraints:** The `cut_openings` tool’s dependency on `wall_solids` (as per its description) invalidates alternative explanations for the failure.  

**Applicability:**  
This rule applies to workflows requiring `walls_with_openings` as a deliverable. It does not preclude other scenarios where `wall_solids` might be bypassed, but in this instance, the evidence definitively rules out such alternatives.
</trajectory_skill>