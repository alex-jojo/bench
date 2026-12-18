<trajectory_skill id="R07">


### Provisional Skill:  
**Sequence of Calibration and Assembly Precedes Floor Slab Construction**  
- **Supported Rule**: Calibration of fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching sheets (`stitch_sheets`) are prerequisites for extracting wall axes (`extract_wall_axes`), which is a prerequisite for generating floor slabs (`build_floor_slabs`).  
- **Observations**:  
  - In trajectory R07, `calibrate_east_sheet` and `stitch_sheets` were executed, producing `east_metric`, `assembled_plan`, and `wall_axes`. However, `build_floor_slabs` was never invoked, leading to the rejection of the final `publish` step.  
  - The absence of `floor_slabs` in the final inventory confirms that the required output was not generated, despite completing earlier steps.  
- **Untested Possibility**:  
  - Whether `extrude_walls` or `resolve_door_positions` must precede `build_floor_slabs` remains unverified. The trajectory does not include these steps, so their necessity cannot be confirmed.  
- **Ruled Out Case**:  
  - The `publish` step cannot succeed without `floor_slabs`, as demonstrated by the rejection in R07. This establishes that `floor_slabs` is a mandatory output for the deliverable.  
- **Alternative Explanations**:  
  - The failure could stem from missing steps (e.g., `extrude_walls`), resource constraints, or incorrect ordering of operations. However, the trajectory’s incomplete sequence does not confirm or deny these possibilities.  

**Applicability**: This skill applies to workflows requiring calibration, assembly, and wall-axis extraction before floor slab generation. It does not generalize to cases where additional steps (e.g., door positioning) are required.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: Floor Slab Construction Sequence  
**Supported Rule**: To produce `floor_slabs`, the sequence `weld_endpoints → trace_rooms → build_floor_slabs` is required.  
**Applicability**: Valid when `wall_network`, `room_boundaries`, and `floor_slabs` are the target outputs, and the starting inventory includes `assembled_plan`, `split_axes`, `wall_axes`, and calibration metrics (`east_metric`, `west_metric`).  
**Unresolved Cases**:  
- Alternative orderings (e.g., `trace_rooms` before `weld_endpoints`) may fail if `wall_network` is missing.  
- If `room_boundaries` are already available externally, `trace_rooms` might be skipped, but this is untested.  
**Cited Evidence**: Trajectory `R13` confirms success with the stated sequence, but does not rule out other valid workflows.  

**Observations**:  
- `weld_endpoints` (step 1) generates `wall_network`, enabling `trace_rooms` (step 2) to produce `room_boundaries`.  
- `build_floor_slabs` (step 3) requires `room_boundaries` as input, validated by the final `floor_slabs` output.  
- The sequence avoids redundant steps (e.g., no need to re-calibrate fragments or extrude walls).  

**Excluded Possibility**:  
- The trajectory rules out building `floor_slabs` without `room_boundaries` or `wall_network`, as those outputs are prerequisites.  
- Reusing unprocessed outputs (e.g., `assembled_plan` directly) is invalid, as shown by the step-by-step dependency chain.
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