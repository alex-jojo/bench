<trajectory_skill id="R03">


### Provisional Skill: Room Floor Slab Construction Workflow  
**Supported Rules:**  
1. **Sequential Dependency:** To produce `floor_slabs`, the following steps must be executed in order:  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`.  
   - This sequence ensures wall networks are formed, rooms are identified, and slabs are built based on room boundaries.  

2. **Prerequisite Inventory:** The starting stock must include `assembled_plan`, `metric_mosaic`, and `source_sheets` to enable calibration and room tracing.  

**Applicability:**  
Valid when the target deliverable is `floor_slabs` and the initial inventory contains `assembled_plan`, `metric_mosaic`, and `source_sheets`.  

**Unresolved Cases:**  
- **Alternative Room Boundary Methods:** While `trace_rooms` is used here, other tools (e.g., `extract_wall_axes` with custom logic) could theoretically identify rooms. However, this trajectory confirms `trace_rooms` is sufficient for the recorded conditions.  
- **Early Calibration:** The absence of `calibrate_east_sheet`/`calibrate_west_sheet` suggests the `metric_mosaic` in starting stock already provides sufficient alignment, eliminating the need for fragment calibration.  

**Cited Evidence:**  
- Trajectory `R03` (FP04) successfully builds `floor_slabs` via the above sequence without failures.  
- Observations confirm `room_boundaries` are generated before `build_floor_slabs`, validating the dependency.  

**Note:** This skill does not establish an "always" rule; deviations (e.g., missing `room_boundaries`) would invalidate the workflow.
</trajectory_skill>

<trajectory_skill id="R09">


### Skill: Constructing a Complete Model Requires Extruding Walls and Cutting Openings  
**Supported Rules**:  
1. **Extrude Walls First**: To generate `walls_with_openings`, the intermediate step `extrude_walls` (producing `wall_solids`) must precede `cut_openings` (which requires `wall_solids` and `door_positions`).  
2. **Door Position Resolution**: `resolve_door_positions` must be executed before `cut_openings` to ensure openings are correctly placed.  
3. **Inventory Completeness**: The `complete_model` deliverable depends on `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `metric_mosaic` being present in the inventory.  

**Applicability**:  
- This trajectory (R09) failed to call `extrude_walls` or `cut_openings`, leaving `walls_with_openings` missing. The `publish` step was rejected because the required artifact was absent.  
- The sequence `extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs → resolve_door_positions` is insufficient without wall extrusion and opening cuts.  

**Unresolved Cases**:  
- **Alternative Path**: Could `walls_with_openings` be derived without `extrude_walls` (e.g., via direct manipulation of `wall_footprints`)? The evidence does not confirm or refute this.  
- **Tool Dependencies**: The absence of `wall_solids` in the trajectory’s inventory suggests `extrude_walls` is mandatory, but this is not explicitly stated in the public tools’ rules.  

**Cited Observations**:  
- Trajectory R09’s final `publish` failed due to missing `walls_with_openings` (step 7).  
- `door_positions` was available (step 6), but `cut_openings` was never invoked.  
- `wall_solids` was never generated, preventing the creation of `walls_with_openings`.  

**Key Inference**:  
The workflow must include `extrude_walls` and `cut_openings` to fulfill the `complete_model` requirement. This trajectory’s omission of these steps invalidates the deliverable, even though other components (e.g., `floor_slabs`, `room_boundaries`) were present.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill:  
**"To generate `floor_slabs`, first weld wall endpoints into a network (`weld_endpoints`), then trace room boundaries (`trace_rooms`), and finally build the slabs using the derived room data."**  

### Observations & Applicability:  
1. **Supported by R11**: The trajectory confirms that `weld_endpoints` → `trace_rooms` → `build_floor_slabs` is a valid sequence. The starting_stock included `wall_axes` and `split_axes`, which were used to produce `wall_network` (via `weld_endpoints`), then `room_boundaries` (via `trace_rooms`), enabling `build_floor_slabs` to complete successfully.  
2. **Rules Out Alternatives**: The absence of `room_boundaries` in starting_stock and its production via `trace_rooms` rules out skipping this step. Similarly, `wall_network` (from `weld_endpoints`) is a prerequisite for `trace_rooms` to function.  
3. **Unresolved Cases**:  
   - If `room_boundaries` or `wall_network` were already present in starting_stock, this sequence might be shortened.  
   - The dependency on `metric_mosaic` (from starting_stock) for calibration is untested here but implied by the workflow.  

### Cautions:  
- This sequence assumes the presence of `assembled_plan` and `split_axes` for `weld_endpoints`.  
- The order of `weld_endpoints` before `trace_rooms` is critical; reversing them would fail due to missing inputs.  
- The skill does not account for cases where `floor_slabs` might require additional steps (e.g., calibrating fragments via `calibrate_east_sheet`).  

**Trajectory ID**: R11 (FP04) confirms the validity of this workflow under the recorded conditions.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Wall Foundation First:** `build_wall_footprints` → `extrude_walls` → `cut_openings` must precede floor slab construction and door positioning.  
   - Observations from trajectory **R12** confirm that wall solids (`wall_solids`) are generated before resolving door positions (`door_positions`) and cutting openings (`walls_with_openings`). This establishes a dependency chain where wall geometry must be finalized before openings are applied.  
   - *Untested possibility:* Could `resolve_door_positions` be performed before `extrude_walls`? The evidence rules this out, as `cut_openings` requires `wall_solids` as input.  

2. **Room Boundaries and Floor Slabs:** `trace_rooms` → `build_floor_slabs` must occur after wall extrusion.  
   - Trajectory **R12** shows `room_boundaries` are produced after `wall_solids`, ensuring room identification aligns with wall geometry. This sequence is critical for accurate floor slab placement.  
   - *Alternative explanation:* Could `build_floor_slabs` be skipped if rooms are not required? The deliverable explicitly demands "room floors," so this step is mandatory.  

3. **Door Openings as Final Step:** `cut_openings` must precede `publish`.  
   - Trajectory **R12** completes `cut_openings` (step 6) before `publish` (step 7), confirming door openings are integral to the final model.  
   - *Untested possibility:* Could door openings be omitted? The work order’s target explicitly requires "all scheduled door openings," so this is ruled out.  

**Unresolved Cases:**  
- The role of `split_intersections` or `stitch_sheets` is untested, as they are not used in trajectory **R12**. Their absence does not invalidate the current skill but leaves room for alternative workflows.  
- The necessity of `calibrate_east_sheet`/`calibrate_west_sheet` is unclear, as the starting stock includes `metric_mosaic`—suggesting calibration may be redundant in this instance.  

**Note:** This skill is provisional and applies to the observed conditions in trajectory **R12**. A single example cannot generalize to all cases, and alternative paths may exist depending on starting stock or deliverable requirements.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Completing the Floor-Plan Model  
**Supported Rule**: To deliver a complete model (`complete_model`), the following steps must be performed in sequence:  
1. **Resolve door positions** (`resolve_door_positions`) to determine opening locations.  
2. **Cut openings** (`cut_openings`) to create walls_with_openings.  
3. **Build floor slabs** (`build_floor_slabs`) to finalize the floor structure.  

**Applicability**: These steps are required if the deliverable includes scheduled door openings and room floors. The observed trajectory failed to include these steps, leaving the model incomplete.  

**Unresolved Cases**:  
- The trajectory did not test whether `cut_openings` or `build_floor_slabs` could be omitted in cases where door openings are absent or floors are not required.  
- The order of `resolve_door_positions` relative to other steps (e.g., `trace_rooms`) remains untested.  

**Evidence**:  
- Trajectory `R18` failed publication because `walls_with_openings` and `floor_slabs` were missing from the inventory.  
- The starting_stock included `wall_axes` and `assembled_plan`, but no door-related outputs or floor slabs.  
- The sequence of steps (split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → trace_rooms → publish) omitted critical prerequisites for the deliverable.  

**Alternative Explanations**:  
- The rejection might have been due to missing artifacts unrelated to the listed steps (e.g., calibration outputs like `east_metric` or `west_metric`).  
- The `metric_mosaic` might have been insufficient for alignment, though this was not explicitly tested.  

**Conclusion**: The observed failure rules out the possibility of completing the model without `walls_with_openings` and `floor_slabs`. However, this single instance cannot confirm whether these steps are always required or if exceptions exist.
</trajectory_skill>