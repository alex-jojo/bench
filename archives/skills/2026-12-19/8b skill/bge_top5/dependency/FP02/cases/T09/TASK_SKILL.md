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

<trajectory_skill id="R08">


### Provisional Skill: **Build Floor Slabs After Extruding Walls**

#### **Supported Rules**
1. **Mandatory Step**: `build_floor_slabs` must be executed **after** `extrude_walls` and **before** `publish` to ensure the complete model includes both walls and floors.  
   - **Applicability**: Required when the target deliverable (`complete_model`) explicitly includes "room floors and walls" with scheduled openings.  
   - **Observation**: Trajectory `R08` failed publication due to missing `floor_slabs` in the inventory. The `publish` step was attempted without this output, indicating a dependency gap.  

2. **Order Dependency**: The sequence `extrude_walls → build_floor_slabs → cut_openings → publish` is critical.  
   - **Evidence**: The trajectory successfully generated `wall_solids` (via `extrude_walls`) and `walls_with_openings` (via `cut_openings`), but the absence of `floor_slabs` invalidated the final output.  

#### **Unresolved Cases**
- **Alternative Explanation**: Could `floor_slabs` be derived from existing outputs like `source_sheets` or `metric_mosaic`?  
  - **Rule Out**: The trajectory’s starting stock includes `source_sheets` and `metric_mosaic`, but these are fragments, not structural components. The `build_floor_slabs` tool explicitly produces `floor_slabs`, which are required for the `complete_model`.  
- **Untested Possibility**: Might `build_floor_slabs` be redundant if the model is 2D?  
  - **Rule Out**: The target deliverable explicitly mentions "room floors and walls," implying 3D structural elements.  

#### **Caveats**
- A single trajectory cannot confirm an "always" rule, but this case establishes that `build_floor_slabs` is **necessary** when `complete_model` includes floors.  
- The skill assumes the starting stock does not include `floor_slabs`, which aligns with the trajectory’s initial inventory.  

#### **Citation**
- **Trajectory**: `R08` (failed publication due to missing `floor_slabs`).  
- **Observation**: Step 8 (`publish`) was executed without `floor_slabs`, confirming its critical role.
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

<trajectory_skill id="R16">


### Skill: **Mandatory Floor Slab Construction Before Publication**  
**Supported Rule**:  
- **`build_floor_slabs` must be executed prior to `publish`** to ensure `floor_slabs` are included in the inventory.  
- **Applicability**: Required when the target deliverable explicitly includes "room floors" (e.g., `complete_model`).  

**Observations from Trajectory R16**:  
- The trajectory failed at `publish` despite having `walls_with_openings`, `room_boundaries`, and other wall-related outputs.  
- **`floor_slabs` were absent** from the final inventory, as `build_floor_slabs` was never called.  
- The `required_output` (`complete_model`) depends on both floors and walls, but the absence of `floor_slabs` invalidated the deliverable.  

**Unresolved Cases**:  
- **Alternative Explanation**: Could `floor_slabs` be derived implicitly from other outputs (e.g., `wall_solids` or `metric_mosaic`)?  
  - **Evidence Rules This Out**: No tool in the context produces `floor_slabs` without explicitly calling `build_floor_slabs`.  
- **Untested Possibility**: Could the order of operations (e.g., `trace_rooms` before `build_floor_slabs`) affect success?  
  - **Evidence Does Not Rule Out**: The trajectory’s step order may not be optimal, but the failure was definitive due to missing `floor_slabs`.  

**Caveat**: A single failure does not confirm a "never" rule. If `floor_slabs` were redundant in another context, this skill might not apply. However, in this instance, the absence of `floor_slabs` directly caused rejection.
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