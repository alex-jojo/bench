<trajectory_skill id="R05">


### Provisional Skill: Wall Openings Workflow  
**Rule**: To produce `walls_with_openings`, first extrude walls (`extrude_walls`) to generate `wall_solids`, then resolve door positions (`resolve_door_positions`) to obtain `door_positions`. These two outputs are required inputs for `cut_openings`, which directly generates the target output. Finally, use `publish` once all dependencies are satisfied.  

**Applicability**:  
- **Established by evidence**: The trajectory (R05) confirms this sequence works for the task "Deliver the walls with all scheduled openings cut." The steps `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish` were executed in order, and the final publication was accepted (`task_success`: true).  
- **Untested possibilities**: Alternative workflows (e.g., using `build_wall_footprints` or `split_intersections` before extruding walls) may exist but are not ruled out here. This sequence is valid but not proven universal.  
- **Excluded possibilities**: Operations like `calibrate_east_sheet` or `stitch_sheets` are irrelevant to this task, as they relate to fragment calibration or assembly, not wall openings.  

**Unresolved cases**:  
- If `door_positions` were missing, `cut_openings` would fail, but this case did not test such a scenario.  
- The role of `wall_network` or `room_boundaries` in this workflow remains unexplored.  

**Caveat**: This skill applies to the specific instance (FP12, R05) and its conditions. Other instances may require additional steps or different orderings.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rules:**  
1. **Assemble Plan and Calibrate Mosaic First:** The trajectory begins with `assembled_plan` (from `stitch_sheets`) and `metric_mosaic` (from `calibrate_mosaic`), which are prerequisites for subsequent steps. These outputs are explicitly listed in the starting stock, indicating they are foundational.  
2. **Weld Endpoints Before Tracing Rooms:** The `weld_endpoints` tool produces `wall_network`, which is required for `trace_rooms` to generate `room_boundaries`. This sequence is critical for defining room boundaries.  
3. **Build Floors and Walls Sequentially:** `build_floor_slabs` (floors) and `build_wall_footprints` (walls) are executed before `extrude_walls` to generate `wall_solids`, ensuring structural components are in place before extrusion.  
4. **Resolve Door Positions Before Cutting Openings:** `resolve_door_positions` produces `door_positions`, which are necessary for `cut_openings` to create `walls_with_openings`. This ensures openings align with scheduled door locations.  
5. **Final Publication Requires All Artifacts:** The `publish` tool depends on `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `metric_mosaic` being present in the inventory.  

**Applicability:**  
This sequence is valid for the given instance (trajectory R10) and aligns with the required output `complete_model`. The steps are interdependent, and their order is inferred from the trajectory’s success.  

**Unresolved Cases:**  
- **Alternative Order for Wall Extrusion:** Could `extrude_walls` be performed earlier if wall footprints were not explicitly built? The evidence does not rule this out, but the trajectory’s success supports the observed sequence.  
- **Redundancy of Split Axes:** `split_axes` (from starting stock) is unused in the final deliverable. Its presence does not invalidate other sequences but is not critical here.  

**Citations:**  
- Trajectory R10’s success confirms the sequence’s validity.  
- The `process_score` increments linearly with each step, indicating no skipped dependencies.  

**Note:** This skill is context-specific to the instance and does not establish universal rules. Other trajectories may vary based on starting stock or required outputs.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill:  
**"Build floor slabs after establishing wall networks and room boundaries."**  

#### Supported Rules:  
1. **Dependency Chain**:  
   - `weld_endpoints` → `trace_rooms` → `build_floor_slabs` is a validated sequence for this instance.  
   - The trajectory confirms that `wall_network` (from `weld_endpoints`) and `room_boundaries` (from `trace_rooms`) are prerequisites for `build_floor_slabs`.  

2. **Publication Trigger**:  
   - `build_floor_slabs` directly produces the required output (`floor_slabs`), enabling `publish` as the final step.  

#### Applicability:  
- **Valid in this context**: The steps are necessary for the target deliverable (`floor_slabs`) given the starting stock (`assembled_plan`, `split_axes`, etc.).  
- **Unresolved Cases**:  
  - Other workflows might require additional steps (e.g., `calibrate_east_sheet` or `stitch_sheets`) if fragments are misaligned.  
  - The absence of `wall_solids` or `door_positions` in starting_stock suggests this skill assumes prior calibration or opening resolution.  

#### Excluded Possibilities:  
- **Rule Out**: `build_floor_slabs` cannot be executed without `wall_network` or `room_boundaries` in this instance (evidenced by the trajectory’s success).  
- **Untested**: If `wall_network` is absent, alternative steps like `extrude_walls` might be required, but this case does not explore such scenarios.  

#### Note:  
This skill is provisional and applies only to the observed conditions. Variations in starting stock or deliverables may necessitate adjustments.
</trajectory_skill>

<trajectory_skill id="R19">


### Skill: Floor-Plan Completion Sequence  
**Supported Rules**:  
1. **Extrude walls before cutting openings**: `extrude_walls` produces `wall_solids`, which is a prerequisite for `cut_openings` to generate `walls_with_openings`.  
2. **Resolve door positions before cutting openings**: `resolve_door_positions` (producing `door_positions`) is required to locate openings, ensuring `cut_openings` operates correctly.  
3. **Publication dependency**: `publish` requires all intermediate outputs (`assembled_plan`, `floor_slabs`, `walls_with_openings`, etc.) from the starting stock and processed steps.  

**Applicability**:  
This sequence applies when the starting inventory includes `assembled_plan`, `floor_slabs`, `wall_footprints`, `wall_network`, and `metric_mosaic`. It assumes the target deliverable (`complete_model`) necessitates walls with openings, resolved door positions, and validated floor slabs.  

**Unresolved Cases**:  
- **Alternative paths**: If `walls_with_openings` could be generated without `resolve_door_positions` (e.g., via direct geometric rules), this trajectory’s steps would be invalid. However, the evidence here rules out such a possibility, as `door_positions` is explicitly required.  
- **Missing dependencies**: If `wall_solids` were absent from the starting stock, `extrude_walls` would be mandatory, but this case already includes `wall_footprints` and `wall_network` as starting assets.  

**Citation**: Trajectory `R19` (FP12) demonstrates successful execution of this sequence, with `publish` accepting the deliverable after all steps. The process score (1.0) confirms no missing required operations.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Wall Construction Hierarchy:**  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` is a required sequence to generate `wall_solids` and `walls_with_openings`.  
   - *Applicability:* When `wall_footprints` and `floor_slabs` are present in starting_stock, these steps are mandatory to produce walls with openings.  
   - *Unresolved Case:* No evidence rules out alternative wall construction paths (e.g., using `split_intersections` or `weld_endpoints` first), but this trajectory validates the direct hierarchy.  

2. **Door Position Resolution Dependency:**  
   - `resolve_door_positions` must precede `cut_openings` to enable accurate opening placement.  
   - *Applicability:* Validated by trajectory R20, where `door_positions` was available before `walls_with_openings`.  
   - *Untested Possibility:* Could `cut_openings` operate without resolved door positions? This trajectory rules out success in this case, but other contexts might vary.  

3. **Publication Trigger:**  
   - `publish` requires `assembled_plan`, `floor_slabs`, `walls_with_openings`, and `metric_mosaic` (from starting_stock).  
   - *Applicability:* Confirmed by R20’s terminal step, where all required artifacts were present.  
   - *Alternative Explanation:* If `metric_mosaic` were missing, publication would fail, but this instance’s success validates the dependency.  

**Observations from R20:**  
- The sequence of operations (build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → publish) achieved a score of 1.0, indicating full compliance with the work order’s requirements.  
- No irreversible failures occurred, and all intermediate outputs were reused efficiently.  

**Limitations:**  
- This skill applies only to instances with starting_stock including `assembled_plan`, `floor_slabs`, and `metric_mosaic`.  
- The absence of `wall_axes` or `split_axes` in the required outputs means this skill does not address axis-based workflows.  
- The trajectory does not test parallelism or alternative tool combinations (e.g., `stitch_sheets` instead of `assembled_plan`).  

**Citation:** Trajectory R20 (FP12) demonstrates the validated sequence, while untested possibilities (e.g., omitting `resolve_door_positions`) are excluded by the observed success.
</trajectory_skill>