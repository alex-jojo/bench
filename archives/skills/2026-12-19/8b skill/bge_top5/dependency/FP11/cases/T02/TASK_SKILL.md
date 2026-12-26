<trajectory_skill id="R03">


### Provisional Skill: Resolving Door Positions Requires Sequential Wall and Room Processing

**Supported Rules:**  
1. **Calibration of Fragments:** To resolve door positions, both east and west fragments must be calibrated (`calibrate_east_sheet`, `calibrate_west_sheet`) to produce `east_metric` and `west_metric`.  
   - *Applicability:* Confirmed in trajectory R03, where `calibrate_east_sheet` was executed despite `west_metric` being in starting_stock.  
   - *Evidence:* The `assembled_plan` (step 2) depends on both calibrated fragments.  

2. **Stitching and Wall Network Formation:**  
   - `stitch_sheets` (step 2) and subsequent wall processing (`extract_wall_axes`, `split_intersections`, `weld_endpoints`, `trace_rooms`) are prerequisites for `resolve_door_positions`.  
   - *Applicability:* Trajectory R03 explicitly follows this sequence, producing `wall_network` and `room_boundaries` before resolving door positions.  

3. **Door Position Resolution Dependency:**  
   - `resolve_door_positions` (step 7) requires `room_boundaries` and `wall_network` as inputs.  
   - *Evidence:* The `door_positions` output is only available after these steps in the trajectory.  

**Unresolved Cases:**  
- **Alternative Path:** Could `resolve_door_positions` bypass wall/room processing if door locations are directly derivable from `assembled_plan`?  
  - *Evidence Rules Out:* Trajectory R03’s success depends on prior wall/room steps, implying these are necessary. However, this does not preclude alternative workflows in different contexts.  

**Caveats:**  
- This sequence is validated in R03 but may not generalize to all instances (e.g., if `assembled_plan` already contains door data).  
- Reordering steps (e.g., skipping `trace_rooms`) would void the workflow, as seen in the irreversible failure rule.  

**Skill Summary:**  
To deliver `door_positions`, calibrate both fragments, stitch sheets, extract and process walls/rooms, then resolve door positions. This sequence is validated in R03 but remains context-dependent.
</trajectory_skill>

<trajectory_skill id="R12">


### Skill: Door Position Resolution Dependency  
**Supported Rule**: To deliver `door_positions`, the sequence `extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → resolve_door_positions` is required.  
**Applicability**: This chain ensures wall networks are fully formed (`wall_network`) and rooms are defined (`room_boundaries`) before locating openings.  
**Unresolved Case**: The role of `assembled_plan` in resolving door positions is untested; it may or may not be critical in other instances.  
**Evidence**: Trajectory R12 confirms this sequence works, with `resolve_door_positions` succeeding only after `trace_rooms` and `wall_network`. Reordering steps (e.g., skipping `trace_rooms`) would void the candidate, as seen in failed episodes.  
**Alternative**: If `assembled_plan` were missing, `resolve_door_positions` might fail, but this case’s success does not confirm or deny this.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Completing a Floor-Plan Model  
**Supported Rules:**  
1. **Sequential Processing:**  
   - `trace_rooms` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish` is a validated sequence for constructing a complete model.  
   - *Applicability:* Requires starting_stock with `assembled_plan`, `split_axes`, `wall_axes`, `wall_network`, and calibrated fragments (`east_metric`, `west_metric`).  

2. **Dependency Chain:**  
   - `cut_openings` depends on both `resolve_door_positions` (to locate openings) and `extrude_walls` (to create wall solids).  
   - *Applicability:* Confirmed by trajectory R14, where `cut_openings` succeeded after these prerequisites.  

**Unresolved Cases:**  
- **Alternative Order:** Could `resolve_door_positions` be executed before `extrude_walls`? The evidence does not rule this out, as door positions might theoretically be resolved from footprints. However, the trajectory explicitly uses `extrude_walls` first, so this remains untested.  

**Evidence Rules Out:**  
- Reusing incomplete outputs (e.g., `wall_footprints` without `extrude_walls`). Trajectory R14’s success depends on `wall_solids` being generated before `cut_openings`.  

**Caveats:**  
- This sequence assumes starting_stock includes `assembled_plan` and calibrated sheets. Variations in initial inventory may require adjustments (e.g., `stitch_sheets` if fragments are misaligned).  
- The skill does not address cases where door positions conflict with wall geometries, which could invalidate `cut_openings`.  

**Cited Trajectory:** R14 demonstrates the validity of the sequence under the given conditions.
</trajectory_skill>

<trajectory_skill id="R16">


### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required. This is validated by trajectory **R16**, where these steps generated the required output without conflicts.  

**Observations**:  
- `build_wall_footprints` and `extrude_walls` create `wall_solids`, which are prerequisites for `cut_openings`.  
- `resolve_door_positions` provides the necessary coordinates for openings, ensuring `cut_openings` can execute.  
- The starting stock included `wall_network` and `wall_axes`, but the trajectory explicitly used `build_wall_footprints` and `extrude_walls`, indicating these steps are critical in this instance.  

**Untested Possibilities**:  
- Could `resolve_door_positions` be bypassed if door placements are pre-defined? The evidence does not rule this out, but the trajectory’s success relies on this step.  
- Could `walls_with_openings` be generated without `build_wall_footprints` if `wall_solids` exist? The starting stock lacked `wall_solids`, so this remains untested.  

**Reservations**:  
- The sequence assumes `wall_footprints` and `wall_solids` are necessary. Alternative workflows using `wall_network` or `assembled_plan` might exist but are not validated here.  
- The success of R16 does not confirm this sequence is universally applicable, as starting stock and task requirements vary.  

**Citation**: Trajectory R16’s successful completion confirms the sequence’s validity under its specific conditions.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Floor Slabs → Wall Footprints → Wall Solids:** Building floor slabs (`build_floor_slabs`) and wall footprints (`build_wall_footprints`) must precede extruding walls (`extrude_walls`) to generate wall solids. This ensures foundational elements are in place before creating full-height walls.  
2. **Door Position Resolution → Openings Cut:** Resolving door positions (`resolve_door_positions`) is a prerequisite for cutting openings (`cut_openings`), as door placements must be determined before modifying wall solids.  
3. **Final Publication:** The `publish` tool requires all artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`, etc.) to be present in the inventory.  

**Applicability:**  
These rules apply when the target deliverable is a complete model requiring floors, walls with openings, and calibrated assemblies. The sequence ensures dependencies are met (e.g., wall solids must exist before openings are cut).  

**Unresolved Cases:**  
- **Alternative Pathways:** Could wall footprints or axis splitting (`split_intersections`) be optional in other contexts? The evidence here does not rule this out, as the trajectory skips these steps.  
- **Calibration Role:** The starting stock includes `east_metric` and `west_metric`, but their use in this trajectory is untested. They may or may not be required for other workflows.  

**Trajectory ID:** R18 (FP11) confirms the validity of the sequence: `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  

**Note:** This sequence is provisional and applies only to the observed conditions. Other instances may require variations (e.g., calibrating fragments or splitting axes).
</trajectory_skill>