<trajectory_skill id="R02">


### Skill: Floor Slab Construction Dependency Chain  
**Applicability:** When the target deliverable is `floor_slabs` and the starting inventory includes `assembled_plan` and `metric_mosaic`.  
**Supported Rules:**  
1. **Sequential Processing:**  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs` is a required chain to produce `floor_slabs`.  
   - *Observation:* Trajectory R02 confirms this sequence (steps 1–6) generates `floor_slabs` as the final output before publication.  

2. **Intermediate Outputs:**  
   - `wall_network` (from `weld_endpoints`) and `room_boundaries` (from `trace_rooms`) are critical intermediates.  
   - *Observation:* These outputs are explicitly listed in the inventory after their respective steps, validating their necessity.  

**Unresolved Cases:**  
- **Alternative Path:** Could `build_wall_footprints` be skipped if `wall_network` is pre-existing?  
  - *Evidence Rules Out:* In R02, `build_wall_footprints` is executed after `weld_endpoints`, implying `wall_network` alone is insufficient.  
- **Calibration Role:** Is `calibrate_east_sheet`/`calibrate_west_sheet` required if `assembled_plan` is already present?  
  - *Evidence Rules Out:* R02 skips calibration tools, relying on `assembled_plan` and `metric_mosaic` directly.  

**Caveats:**  
- This chain is validated in R02 but may not generalize to all scenarios (e.g., if wall data is incomplete).  
- `metric_mosaic` and `assembled_plan` are prerequisites, but their calibration steps are not tested here.  

**Citation:** Trajectory R02 (steps 1–7) demonstrates the sequence leading to successful publication of `floor_slabs`.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Floor Slabs as Required Component for Complete Model

**Supported Rule**:  
If the target deliverable explicitly includes "room floors," the `build_floor_slabs` tool must be executed **before** the final `publish` step. This is necessary to ensure the complete_model artifact includes the required floor slabs.

**Applicability**:  
This rule applies to work orders where the `required_output` is `complete_model` and the target explicitly mentions "room floors and walls." It is derived from the observation that the trajectory **R03** failed to include `build_floor_slabs`, even though the target required room floors. The publication rejection (task_success: false) implies that missing floor slabs invalidated the deliverable.

**Observations**:  
- **Trajectory R03** executed steps up to `cut_openings` but omitted `build_floor_slabs`.  
- The final `publish` step was rejected, suggesting that the absence of `floor_slabs` in the inventory (as it was not produced) caused the failure.  
- Starting_stock did not include `floor_slabs`, and no prior steps generated them.  

**Unraveled Possibilities**:  
- **Tested**: The sequence of steps (extracting axes, splitting, welding, building walls, resolving doors, cutting openings) is valid for wall and door components.  
- **Ruled Out**: The absence of `floor_slabs` directly caused the publication rejection, confirming their necessity for the complete_model.  
- **Unresolved**: Whether `build_floor_slabs` is always required for all `complete_model` deliverables (e.g., if the target excludes floors). This requires further testing with variations of the work order.  

**Alternative Explanations**:  
- The rejection might have been due to other missing outputs (e.g., `room_boundaries` or `wall_network`), but the trajectory’s inventory after `cut_openings` included all required wall-related artifacts.  
- The `metric_mosaic` and `assembled_plan` from starting_stock may have been sufficient for calibration, but floor slabs were explicitly required by the target.  

**Actionable Insight**:  
When the target includes "room floors," ensure `build_floor_slabs` is called **before** `publish`. This avoids publication rejections due to incomplete artifacts.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Floor Slab Construction Dependency**

**Supported Rule**:  
To fulfill the task of delivering floor slabs for enclosed rooms, the `build_floor_slabs` tool must be executed **after** establishing wall networks and footprints. This step is critical for generating the required output `floor_slabs`, which is explicitly mandated by the work order.

**Applicability**:  
This rule applies when the starting inventory includes `assembled_plan`, `metric_mosaic`, and `wall_axes` (as in this instance), and the target deliverable is `floor_slabs`. It assumes that wall structures (e.g., `wall_network`, `wall_footprints`) are already processed, as these are prerequisites for defining room boundaries and slab geometries.

**Unresolved Cases**:  
- **Alternative Path**: If `floor_slabs` could be derived indirectly (e.g., via `metric_mosaic` calibration), this trajectory’s rejection might suggest a missing step. However, the tools list explicitly ties `floor_slabs` to `build_floor_slabs`, ruling out such an alternative in this context.  
- **Tool Availability**: If `build_floor_slabs` were unavailable or redundant in another workflow, this rule might not hold. However, the current tools do not support such a scenario.  

**Evidence from Trajectory R07**:  
- The trajectory omitted `build_floor_slabs`, leading to a publication rejection despite completing wall-related steps.  
- The `floor_slabs` output was never generated, directly linking the missing tool to task failure.  

**Caveat**:  
This single instance does not establish a universal "always" rule. For example, if `floor_slabs` were already present in `starting_stock`, this step might be unnecessary. However, in this case, the evidence definitively rules out task completion without it.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Completion Sequence  
**Applicability:** When starting stock includes `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, `wall_footprints`, `wall_network`, and `wall_solids`, the sequence `resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs → publish` reliably produces a valid `complete_model`.  

**Observations:**  
- The trajectory (R10) confirms that resolving door positions (`door_positions`) enables `cut_openings` to generate `walls_with_openings`, which is a prerequisite for `trace_rooms` to identify `room_boundaries`.  
- `build_floor_slabs` requires no prior dependencies beyond the starting stock, but its execution here aligns with the target deliverable of "room floors and walls."  
- The final `publish` succeeds only after all required outputs (including `floor_slabs`, `walls_with_openings`, and `room_boundaries`) are in the inventory.  

**Untested Possibilities:**  
- Alternative orderings (e.g., `trace_rooms` before `cut_openings`) might work if door positions are not required for room tracing.  
- The absence of `calibrate_east_sheet`/`calibrate_west_sheet` in the trajectory suggests their outputs (`east_metric`, `west_metric`) are not critical for this instance’s workflow.  

**Evidence Rules Out:**  
- Repeating steps (e.g., `resolve_door_positions` again) would void the candidate, as confirmed by the irreversible failure rule.  
- Missing inputs (e.g., `wall_solids` absent) would prevent `cut_openings` from completing, as seen in the trajectory’s dependency chain.  

**Limitation:** This sequence is validated for FP06 but cannot be generalized as an "always" rule. Other instances may require calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`) or different processing orders.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor-Plan Completion Workflow  
**Supported Rules:**  
1. **Sequential Dependency:**  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish`  
   - Each step's output is a prerequisite for the next (e.g., `wall_solids` from `extrude_walls` is required for `cut_openings`).  
   - **Applicability:** When starting_stock includes `assembled_plan`, `door_positions`, `metric_mosaic`, `split_axes`, `wall_axes`, and `wall_network` (as in trajectory R20).  

2. **Publication Trigger:**  
   - `publish` is valid only when all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) are in `available_outputs`.  
   - **Applicability:** After completing all non-publication steps, as observed in R20.  

**Unresolved Cases:**  
- **Alternative Paths:** If `assembled_plan` or `metric_mosaic` were missing, calibrating sheets (`calibrate_east_sheet`, `calibrate_west_sheet`, `stitch_sheets`) might be required, but this is ruled out in R20 due to starting_stock.  
- **Missing Steps:** If `room_boundaries` were absent, `trace_rooms` would be mandatory, but R20’s success implies it was already present.  

**Caveats:**  
- This sequence assumes starting_stock includes `assembled_plan` and `door_positions`, which may not hold in other instances.  
- A single successful trajectory (R20) does not confirm this is the only valid workflow; alternative orders (e.g., `weld_endpoints` before `extrude_walls`) could exist but are not tested here.  

**Citation:** Trajectory R20 (FP06) demonstrates the workflow’s validity under the given conditions.
</trajectory_skill>