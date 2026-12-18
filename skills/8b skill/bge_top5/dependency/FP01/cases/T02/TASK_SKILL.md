<trajectory_skill id="R01">


### Skill: Resolving Door Positions Requires a Valid Wall Network  
**Supported Rule**:  
To produce `door_positions`, the `resolve_door_positions` tool requires the intermediate output `wall_network`. This dependency is confirmed by trajectory **R01**, where `wall_network` was generated via `weld_endpoints` (step 5) after prior steps (stitching sheets, extracting axes, splitting intersections). The successful publication of `door_positions` (step 6) directly depends on `wall_network` being available in the inventory.  

**Applicability**:  
This rule applies to work orders where `door_positions` is the target output and the `resolve_door_positions` tool is used. It assumes the presence of calibrated sheets (`east_metric`, `west_metric`) and an assembled plan (`assembled_plan`).  

**Unresolved Cases**:  
- **Alternative Path**: Could `door_positions` be generated without `wall_network` in other contexts? The evidence from R01 does not rule this out, as the trajectory only demonstrates one valid sequence.  
- **Missing Inputs**: If `wall_network` is absent, `resolve_door_positions` fails (as seen in R01’s step 6, where `wall_network` was critical).  

**Caveat**:  
This rule is provisional and derived from R01’s success. It does not establish a universal dependency but reflects the observed workflow for this instance.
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

<trajectory_skill id="R13">


### Skill: Resolve Door Positions After Wall Network Formation  
**Supported Rule**: To deliver door positions, the `resolve_door_positions` tool must be used after `weld_endpoints` and `split_intersections` to ensure wall axes and network are fully resolved.  
**Applicability**: This rule applies when the target output is `door_positions` and the inventory includes `split_axes`, `wall_network`, or `wall_axes`.  
**Unresolved Case**: If `resolve_door_positions` is missing from the inventory, the task cannot complete, as no other tool produces `door_positions`.  
**Evidence**: Trajectory R13 failed to call `resolve_door_positions`, leaving `door_positions` absent when `publish` was invoked. The available outputs after step 4 included `wall_network` but not `door_positions`, confirming the necessity of the missing tool.  
**Alternative**: The `stitch_sheets` or `calibrate_mosaic` tools could theoretically align fragments, but they do not generate door positions.
</trajectory_skill>

<trajectory_skill id="R16">


### Skill: **Door Position Resolution Depends on Wall Network Formation**

**Supported Rules:**  
In the context of resolving door positions (`resolve_door_positions`), the trajectory demonstrates that **splitting intersections** (`split_intersections`) and **welding endpoints** (`weld_endpoints`) must precede this step. These actions generate `split_axes` and `wall_network`, respectively, which are inferred as prerequisites for locating door positions in model coordinates. The successful completion of the work order (R16) confirms that this sequence is valid for the recorded conditions.

**Applicability:**  
This rule applies when the target deliverable is `door_positions` and the starting inventory includes `wall_axes` (from `split_intersections`) and other foundational outputs like `assembled_plan` or `wall_solids`. It is specific to the instance where `resolve_door_positions` was executed after `split_intersections` and `weld_endpoints`.

**Unresolved Cases:**  
- **Alternative Explanation:** The `resolve_door_positions` tool might not strictly require `wall_network` in all scenarios. This trajectory’s success does not rule out the possibility of resolving door positions independently in other contexts.  
- **Untested Possibility:** If `wall_network` is absent, could `resolve_door_positions` still succeed via alternative dependencies (e.g., `wall_axes` alone)? The evidence here does not address this, as the trajectory assumes `wall_network` was necessary.  

**Citation:**  
Trajectory R16 (FP01) shows `resolve_door_positions` was executed after `split_intersections` and `weld_endpoints`, producing `door_positions` as the final deliverable. This sequence is critical for the instance’s success.
</trajectory_skill>