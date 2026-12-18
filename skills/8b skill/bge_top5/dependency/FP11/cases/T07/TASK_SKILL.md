<trajectory_skill id="R04">


### Provisional Skill: Wall Openings Require Extrusion and Cutting  
**Supported Rules**:  
1. **Extrude walls** to generate `wall_solids` before cutting openings.  
   - **Applicability**: Missing in trajectory R04; `wall_solids` is not produced, preventing `cut_openings` (required for `walls_with_openings`).  
   - **Observation**: Trajectory R04 skips `extrude_walls` and `cut_openings`, leading to publication rejection.  

2. **Door positions** (`door_positions`) are resolved independently of wall openings.  
   - **Applicability**: `resolve_door_positions` is executed but does not depend on `walls_with_openings`.  
   - **Observation**: `door_positions` is available in the inventory before publication, indicating no direct link to the missing output.  

**Unresolved Cases**:  
- **Alternative pathway**: Could `walls_with_openings` be generated without `wall_solids`?  
  - **Ruled out**: No tool in the inventory produces `walls_with_openings` directly. `cut_openings` explicitly requires `wall_solids` as input.  
- **Untested possibility**: Could `assembled_plan` or `source_sheets` implicitly encode openings?  
  - **Evidence**: Trajectory R04’s `assembled_plan` is present but not used to derive openings, and `source_sheets` are not processed further.  

**Conclusion**: The failure in R04 confirms that `extrude_walls` → `cut_openings` is mandatory. Other steps (e.g., `trace_rooms`, `resolve_door_positions`) are orthogonal. Future tasks must ensure `wall_solids` is generated before attempting openings.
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

<trajectory_skill id="R19">


### Skill: **Mandatory Wall and Floor Construction Before Publication**

**Supported Rules:**  
1. **Floor and Wall Solids are prerequisites for complete_model:**  
   - The `build_floor_slabs` and `extrude_walls` tools must be used to generate `floor_slabs` and `wall_solids` before any openings or final assembly.  
   - The trajectory (R19) failed to include these steps, leaving critical components missing when `publish` was called.  

2. **Door Openings Require Explicit Processing:**  
   - `cut_openings` and `resolve_door_positions` must be executed to create `walls_with_openings` and `door_positions`.  
   - The absence of these outputs in the final inventory (`available_outputs`) directly caused the publication rejection.  

**Applicability:**  
This rule applies to all instances where the target deliverable includes "room floors and walls with scheduled door openings." It ensures that structural elements (floors, walls) and their modifications (openings) are explicitly constructed.  

**Unresolved Cases:**  
- **Alternative Path:** Could `wall_network` or `room_boundaries` implicitly represent sufficient wall/floor data?  
  - **Evidence Rules Out:** The publication rejection (step 7) confirms missing `walls_with_openings` and `floor_slabs`, which are explicitly required by the work order.  
- **Untested Possibility:** Could `stitch_sheets` or `calibrate_mosaic` substitute for wall/floor construction?  
  - **Evidence Rules Out:** These tools handle plan registration and calibration, not structural element creation.  

**Citation:**  
Trajectory R19’s failure (step 7) validates that omitting `build_floor_slabs`, `extrude_walls`, and `cut_openings` results in an incomplete model.
</trajectory_skill>