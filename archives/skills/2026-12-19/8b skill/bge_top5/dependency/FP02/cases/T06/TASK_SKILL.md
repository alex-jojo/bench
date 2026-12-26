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

<trajectory_skill id="R07">


### Skill: Resolving Door Positions Requires Explicit Tool Use  
**Supported Rule**: To deliver `door_positions`, the `resolve_door_positions` tool must be applied after wall structures are defined (e.g., `wall_network` or `wall_solids`) and before publication.  
**Applicability**: This rule applies when the target output is `door_positions` and the inventory lacks this artifact.  
**Unresolved Case**: If `wall_solids` or `wall_network` are absent, alternative paths (e.g., deriving positions from `assembled_plan`) might exist, but the evidence here rules out such shortcuts.  
**Cited Evidence**:  
- Trajectory R07 failed publication because `door_positions` was missing from `available_outputs` (step 4).  
- No step in the trajectory used `resolve_door_positions`, which is the sole tool producing this output.  
- The inventory after step 3 included `wall_network` but not `door_positions`, confirming the tool’s necessity.  

**Alternative Explanation**: If `wall_solids` were present instead of `wall_network`, could `cut_openings` indirectly infer door positions? However, `cut_openings` produces `walls_with_openings`, not positional data, so this is ruled out.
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

<trajectory_skill id="R10">


### Provisional Skill: **"walls_with_openings" requires resolving door positions and cutting openings after axis splitting**

#### **Supported Rules**  
1. **Axis Splitting Precedes Openings**: Splitting wall axes (`split_intersections`) is a prerequisite for locating openings. The trajectory confirms that `split_axes` is generated, but the subsequent step to resolve door positions (`resolve_door_positions`) is missing.  
2. **Door Position Resolution**: The `resolve_door_positions` tool is necessary to determine opening coordinates, which is a prerequisite for `cut_openings`.  
3. **Missing Critical Steps**: The trajectory fails to produce `walls_with_openings` because it skips `resolve_door_positions` and `cut_openings`, which are required to cut openings into wall solids.  

#### **Observations**  
- **Trajectory R10** (ID: FP02) completes steps up to `split_intersections` but does not execute `resolve_door_positions` or `cut_openings`.  
- **Publication Rejection**: The final `publish` step fails because `walls_with_openings` is absent from the inventory, confirming the necessity of the missing steps.  

#### **Unresolved Cases**  
- **Alternative Path**: Could `cut_openings` be applied directly to unsplit axes (e.g., `wall_axes`)? The trajectory does not test this, so it remains unverified.  
- **Tool Dependencies**: The order of `resolve_door_positions` relative to `split_intersections` is untested; the current workflow assumes splitting must precede door resolution.  

#### **Applicability**  
This skill applies to workflows requiring `walls_with_openings` as a deliverable. It is invalid if the target is to produce `assembled_plan` or `metric_mosaic` alone.  

#### **Citation**  
- **Trajectory R10** (FP02) demonstrates that omitting `resolve_door_positions` and `cut_openings` leads to publication rejection.  
- **Tool Dependencies**: `cut_openings` depends on `door_positions`, which depends on `split_axes`.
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