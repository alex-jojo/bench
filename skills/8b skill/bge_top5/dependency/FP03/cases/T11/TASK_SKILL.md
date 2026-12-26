<trajectory_skill id="R01">


### Provisional Skill: **Sequential Calibration and Structural Derivation for Floor Slabs**  
**Supported Rules**:  
1. **Calibration of Fragments**: To assemble a coherent plan, calibrate both east and west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) before stitching (`stitch_sheets`).  
2. **Wall Network Construction**: Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to form a unified wall network (`wall_network`).  
3. **Room Boundaries**: Trace enclosed rooms (`trace_rooms`) to derive room boundaries, which are prerequisites for building floor slabs (`build_floor_slabs`).  
4. **Publication Dependency**: The final deliverable (`floor_slabs`) requires all prior steps to be completed, validated by the `publish` tool.  

**Observations**:  
- The trajectory confirms that calibrating both fragments and stitching them (`stitch_sheets`) is necessary to create the `assembled_plan`, which is a prerequisite for subsequent wall and room processing.  
- The sequence `extract_wall_axes → split_intersections → weld_endpoints` is critical for generating a valid `wall_network`, which is required for `trace_rooms` to produce `room_boundaries`.  
- `build_floor_slabs` depends explicitly on `room_boundaries`, and its successful execution (reward 1) validates the chain of dependencies.  

**Untested Possibilities**:  
- Alternative paths (e.g., skipping `stitch_sheets` and using `assembled_plan` directly) may exist but are not validated here.  
- The necessity of `split_intersections` versus direct use of `wall_axes` for `weld_endpoints` remains untested.  

**Evidence Rules Out**:  
- Reordering steps (e.g., building floor slabs before tracing rooms) would fail, as `room_boundaries` is a strict prerequisite for `build_floor_slabs`.  
- Missing calibration steps (e.g., omitting `calibrate_west_sheet`) would void the `assembled_plan`, blocking downstream operations.  

**Applicability**: This skill applies to tasks requiring floor slab generation from fragmented plans, assuming the same toolset and output dependencies.  
**Unresolved Cases**: Variability in fragment calibration methods or alternative wall-network construction techniques may exist but are not addressed in this instance.  

**Citation**: Trajectory `R01` (FP03) demonstrates the skill’s validity, with all steps contributing to the accepted publication (`task_success`: true).
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: **Floor Slab Construction Dependency**

**Supported Rule:**  
To fulfill the target of delivering floor slabs for every enclosed room, the `build_floor_slabs` tool must be executed **after** wall network formation (`wall_network`) and **before** submission. This step is critical for generating the required output `floor_slabs`.

**Applicability:**  
This rule applies when the starting_stock includes `source_sheets`, and the trajectory involves wall-related operations (e.g., `stitch_sheets`, `extract_wall_axes`, `split_intersections`, `weld_endpoints`). The absence of `floor_slabs` in the final inventory confirms this step was omitted.

**Observations:**  
- **Trajectory R10** failed because `floor_slabs` were never produced.  
- Steps 1–5 focused on wall axes, intersections, and door positions, but skipped `build_floor_slabs`.  
- The failed `resolve_door_positions` (step 5) indirectly highlights missing wall solids (`wall_solids`) or misaligned coordinates, which could have been resolved with proper floor slab integration.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `floor_slabs` be derived from earlier outputs like `assembled_plan` or `wall_network` without explicit construction?  
- **Evidence Rules Out:** The absence of `floor_slabs` in the final inventory (and the task's failure) confirms `build_floor_slabs` was necessary but unexecuted.  

**Alternative Explanations:**  
- The workflow might require `extrude_walls` (`wall_solids`) before `build_floor_slabs`, which was not tested in this trajectory.  
- Resource constraints (e.g., work units) might have prevented completing all steps, but the trajectory used only 7 work units out of 12, leaving room for additional operations.  

**Conclusion:**  
This instance demonstrates that `build_floor_slabs` is a mandatory step for success. Future tasks must include it after wall network formation to ensure compliance with the target deliverable.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill:  
**Sequence of Operations for Floor Slab Generation**  
To produce `floor_slabs` for the required deliverable, the following steps must be executed in sequence:  
1. **Split intersections** (`split_intersections`) to generate `split_axes`.  
2. **Weld endpoints** (`weld_endpoints`) using `split_axes` to form `wall_network`.  
3. **Trace rooms** (`trace_rooms`) with `wall_network` to derive `room_boundaries`.  
4. **Build floor slabs** (`build_floor_slabs`) using `room_boundaries` to create `floor_slabs`.  
5. **Publish** (`publish`) the final output.  

**Observations Establishing Applicability**:  
- The trajectory confirms that each step’s output (`split_axes`, `wall_network`, `room_boundaries`) is a prerequisite for the subsequent step.  
- The `floor_slabs` output is only generated after `room_boundaries` is available, validating the dependency chain.  
- The publication of `floor_slabs` is accepted (`task_success: true`), confirming the sequence meets the deliverable requirements.  

**Untested Possibility vs. Evidence-Ruled Out Cases**:  
- **Untested**: Alternative ordering of `split_intersections` and `weld_endpoints` might work in other contexts (e.g., if `wall_axes` from starting stock suffices for `weld_endpoints`).  
- **Ruled Out**: Replacing `trace_rooms` with direct slab construction is invalid, as `room_boundaries` is explicitly required for `build_floor_slabs` (observed in the trajectory).  

**Alternative Explanations**:  
- The reliance on `split_intersections` could vary if starting stock included pre-split axes, but the trajectory’s starting stock includes `wall_axes` (not `split_axes`), necessitating the split step.  
- The sequence assumes no missing intermediate outputs (e.g., `wall_network` is explicitly generated, not inferred from starting stock).  

This skill is applicable when `assembled_plan`, `east_metric`, `west_metric`, and `wall_axes` are present, but requires validation in cases where starting stock differs.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Floor-Plan Completion Sequence  
**Applicability:** When starting_stock includes `assembled_plan`, `east_metric`, `room_boundaries`, `source_sheets`, `split_axes`, `wall_axes`, `wall_network`, and `west_metric`, and the target is to deliver a `complete_model` with scheduled door openings.  

**Supported Rules:**  
1. **Sequential Dependency:**  
   - `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish` is a validated sequence for achieving the required output.  
   - Each step’s output is a prerequisite for the next (e.g., `wall_solids` from `extrude_walls` is needed for `cut_openings`).  

2. **Critical Path:**  
   - The workflow prioritizes structural elements (`floor_slabs`, `wall_solids`) before addressing openings (`door_positions`, `walls_with_openings`).  

**Untested Possibilities:**  
- Alternative orderings (e.g., resolving door positions before extruding walls) may work in different contexts but are not validated here.  
- The role of `calibrate_mosaic` or `stitch_sheets` in this instance was bypassed, leaving their necessity unresolved.  

**Evidence-Ruled Out:**  
- Repeating steps (e.g., `build_wall_footprints` after `wall_solids` is created) would void the candidate, as confirmed by the irreversible failure mechanism.  
- Skipping `resolve_door_positions` would leave `cut_openings` incomplete, as observed in the trajectory’s step 4.  

**Reservations:**  
- This sequence assumes the starting_stock includes all non-processed artifacts (e.g., `assembled_plan`). Variations with missing inputs may require adjustments.  
- The `publish` tool’s acceptance depends on all required outputs being present, as demonstrated in the terminal step.  

**Citation:** Trajectory R18 (FP03) confirms the sequence’s validity under the given conditions.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill:  
**Sequence for Floor Slab Generation**  
To produce `floor_slabs`, first execute `weld_endpoints` to create `wall_network`, then `trace_rooms` to derive `room_boundaries`, and finally invoke `build_floor_slabs`. Publication is valid once `floor_slabs` is in the inventory.  

### Observations & Applicability:  
- **Supported by Trajectory R20**: The steps `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish` directly produced the required output `floor_slabs` with a successful task outcome (`task_success`: true).  
- **Dependencies Established**:  
  - `weld_endpoints` (produces `wall_network`) and `trace_rooms` (produces `room_boundaries`) are prerequisites for `build_floor_slabs`.  
  - `floor_slabs` is only generated after these intermediate steps.  
- **Rules Out Alternatives**:  
  - No other tool in the inventory (e.g., `calibrate_mosaic`, `cut_openings`, etc.) produces `floor_slabs` directly.  
  - Reordering steps (e.g., skipping `trace_rooms`) would leave `room_boundaries` missing, invalidating `build_floor_slabs`.  

### Unresolved Cases:  
- **Alternative Path**: If `room_boundaries` were derived from a different tool (e.g., `extract_wall_axes`), could `build_floor_slabs` still succeed? The evidence does not address this, so it remains untested.  
- **Edge Case**: If `wall_network` is missing, `build_floor_slabs` would fail, but this is already ruled out by the trajectory’s success.  

This skill applies to instances where `floor_slabs` is the target output and the starting inventory includes `assembled_plan`, `split_axes`, `wall_axes`, and calibrated fragments (`east_metric`, `west_metric`).
</trajectory_skill>