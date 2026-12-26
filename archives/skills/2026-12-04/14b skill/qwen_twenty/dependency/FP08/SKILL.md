<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rule:**  
To deliver scheduled door positions in model coordinates (`door_positions`), the following sequence is required:  
1. Calibrate the assembled plan (`calibrate_mosaic`) to establish metric alignment.  
2. Extract wall axes (`extract_wall_axes`) and split intersections (`split_intersections`) to define structural geometry.  
3. Weld endpoints into a connected wall network (`weld_endpoints`) and generate wall footprints (`build_wall_footprints`).  
4. Trace enclosed rooms (`trace_rooms`) to contextualize openings.  
5. Resolve door positions (`resolve_door_positions`) using the processed geometry.  

**Applicability:**  
This workflow applies when the starting inventory includes `assembled_plan` (from prior sheet stitching) and `source_sheets`, with no need for fragment-specific calibration (`calibrate_east_sheet`/`calibrate_west_sheet`). The sequence assumes `metric_mosaic` (from `calibrate_mosaic`) is sufficient for alignment.  

**Unresolved Cases:**  
- **Untested Possibility:** Could fragment calibration (`calibrate_east_sheet`, `calibrate_west_sheet`) be bypassed if `assembled_plan` is already metric-aligned?  
- **Evidence-Ruled Out:** Fragment calibration is unnecessary here, as `calibrate_mosaic` succeeded without prior east/west calibration.  

**Observations from Trajectory R01:**  
- `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `resolve_door_positions` produced `door_positions` successfully.  
- No conflicts arose from reusing `assembled_plan` or intermediate outputs like `wall_network`.  

**Alternative Explanations Preserved:**  
- If `assembled_plan` required prior east/west calibration, this workflow might fail. However, this case did not require it.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Floor Slab Fabrication Workflow  
**Instance:** FP08-R02  
**Supported Rule:** To deliver floor slabs for enclosed rooms, process wall axes (extract → split → weld) to form a wall network, then build wall footprints and trace room boundaries before generating floor slabs.  

**Observations Establish:**  
- The sequence `extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs` successfully produces `floor_slabs` (observed in step 6).  
- Starting inventory included `assembled_plan`, which is prerequisite for wall axis extraction.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Alternative paths (e.g., skipping `split_intersections` or reordering `weld_endpoints` and `build_wall_footprints`) are not evaluated here.  
- **Ruled Out:** Directly building floor slabs without prior wall network construction (e.g., step 6 would fail if `wall_network` or `room_boundaries` were missing).  

**Limitations:**  
- A single trajectory cannot confirm universal dependencies (e.g., whether `assembled_plan` is strictly required).  
- Alternative explanations (e.g., `split_intersections` might be redundant in some cases) remain plausible without further evidence.  

**Cited Trajectory:** R02 (steps 1–7, outcome: task_success).
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Instance FP08

**Rule Established:**  
In this instance, the `complete_model` deliverable requires both `floor_slabs` and `walls_with_openings` to be present in the inventory. The trajectory shows that `walls_with_openings` were successfully generated, but `floor_slabs` were never produced, leading to the rejected publication. This establishes that **`build_floor_slabs` must be executed** to fulfill the deliverable.

**Observations:**  
- The starting_stock included `assembled_plan`, `wall_network`, and other intermediate outputs but **no `floor_slabs`**.  
- The trajectory explicitly omitted `build_floor_slabs`, and the final publication failed despite having `walls_with_openings`.  
- The required output `complete_model` likely depends on both floor and wall components, as implied by the task description ("Deliver the room floors and walls...").

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** The absence of `floor_slabs` in the inventory **prevents publication** in this case. The evidence confirms that `floor_slabs` are necessary here.  
- **Untested:** Whether alternative methods (e.g., deriving `floor_slabs` from `room_boundaries` or other outputs) could bypass the need for `build_floor_slabs` is unproven. This trajectory does not test such alternatives.

**Applicability & Limitations:**  
This rule applies to **this instance** based on the observed failure. A single example cannot confirm universal dependencies (e.g., whether `floor_slabs` are always required). Other instances might have different starting_stock or deliverables.  

**Trajectory Reference:**  
- Trajectory R03: `publish` failed due to missing `floor_slabs` (observed in step 6).  
- Key unexecuted tool: `build_floor_slabs` (no action in the steps).  

**Actionable Insight:**  
For future tasks in this instance, **execute `build_floor_slabs`** before attempting to publish, as it is critical for the `complete_model` deliverable.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: **Extrude walls to generate solids, then cut openings using door positions to produce `walls_with_openings`**

#### Observations:
- **Required Output**: `walls_with_openings` (target of work order).
- **Starting Stock**: Includes `wall_footprints` (input for `extrude_walls`) and `door_positions` (output of `resolve_door_positions`).
- **Missing Steps in Trajectory R04**:
  - `extrude_walls` (needed to generate `wall_solids` from `wall_footprints`).
  - `cut_openings` (requires `wall_solids` and `door_positions` to produce `walls_with_openings`).
- **Publication Failure**: Attempted to submit before `walls_with_openings` was generated, confirming that this output is required for acceptance.

#### Applicability:
- **Supported Rule**: To deliver `walls_with_openings`, first generate `wall_solids` via `extrude_walls` (using `wall_footprints`), then apply `cut_openings` with `door_positions`.
- **Untested Possibility**: Could `trace_rooms` or `build_floor_slabs` be redundant here? (Not ruled out, but unrelated to the direct path to `walls_with_openings`.)
- **Evidence-Ruled-Out**: Direct submission without `walls_with_openings` is invalid (as seen in R04's rejected publication).

#### Unresolved Cases:
- Whether `resolve_door_positions` must precede `cut_openings` (assumed here but not explicitly validated in this trajectory).
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: **Construct Wall Openings in a Floor Plan**

**Supported Rules**  
1. **Dependency Chain for Wall Openings**:  
   To produce `walls_with_openings`, the following sequence is required:  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `resolve_door_positions` → `cut_openings`.  
   This ensures wall geometry is fully defined (`wall_solids`) and openings are positioned (`door_positions`) before cutting.  

2. **Inventory Validation**:  
   - `publish` can only be used when `walls_with_openings` is confirmed in `available_outputs`.  
   - Intermediate outputs like `wall_network` and `room_boundaries` are prerequisites for resolving door positions.  

**Applicability**  
- This sequence applies when the starting inventory includes `assembled_plan`, `wall_axes`, and `metric_mosaic` (as in this instance).  
- Reordering steps like `trace_rooms` or `resolve_door_positions` may be possible if dependencies are met, but this trajectory confirms the observed order.  

**Unresolved Cases**  
- **Untested Possibility**: Could `split_intersections` and `weld_endpoints` be skipped if `wall_network` is already present?  
- **Evidence Rules Out**: Skipping `extrude_walls` or `resolve_door_positions` would prevent `walls_with_openings` from being generated.  

**Trajectory Reference**  
- **ID**: R05  
- **Observations**: All steps in the chain were executed sequentially, with `cut_openings` producing `walls_with_openings` as the final output.  

**Alternative Explanations**  
- If `door_positions` are precomputed, `resolve_door_positions` might be redundant. However, this instance required it, suggesting it is a standard dependency.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Extrude Walls Before Cutting Openings**

**Supported Rules and Observations**  
- **Required Output**: `walls_with_openings` (target of task FP08).  
- **Critical Path**:  
  - `stitch_sheets` → `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` (produces `wall_network`).  
  - **Missing Step**: `extrude_walls` (required to generate `wall_solids`, input for `cut_openings`).  
  - **Failure Cause**: Attempting `trace_rooms` (not required for `walls_with_openings`) led to irreversible voiding.  

**Applicability**  
- **Untested Possibility**: Whether `extrude_walls` can be applied directly to `wall_network` (observed in R06) to produce `wall_solids`.  
- **Evidence-Ruled-Out**: `trace_rooms` is unnecessary for this task and risks voiding the candidate.  

**Alternative Explanations**  
- The `wall_network` might require prior `extrude_walls` to generate solids before cutting openings.  
- `calibrate_mosaic` (applied to `assembled_plan`) is necessary to align metrics for subsequent operations.  

**Cited Trajectory**: R06 (failed attempt).  
**Action Plan**: After `wall_network`, use `extrude_walls` → `cut_openings` → `publish`.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Resolve Door Positions After Wall Extrusion

**Supported Rule**:  
To generate the required `door_positions` output for a door-position table, execute the `resolve_door_positions` tool **after** `extrude_walls` has completed. This sequence ensures wall solids are fully defined before locating openings.

**Applicability**:  
- Observed in trajectory **R07**: The attempt to publish failed because `door_positions` was not in the inventory. The available outputs after `extrude_walls` included `wall_solids`, but `resolve_door_positions` was never invoked.  
- The `resolve_door_positions` tool directly produces `door_positions`, which is the target deliverable.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `resolve_door_positions` require intermediate steps like `cut_openings` or `build_wall_footprints` as prerequisites? The evidence does not confirm this, as those tools were used in R07 without resolving the door positions.  
- **Evidence-Ruled Out**: The trajectory confirms that `extrude_walls` alone is insufficient to generate `door_positions` without explicitly calling `resolve_door_positions`.  

**Alternative Explanations**:  
- If `cut_openings` were required before `resolve_door_positions`, the failure in R07 might have been due to missing prior steps. However, the tools’ descriptions do not specify such dependencies, and `cut_openings` was not used in this case.  

**Actionable Insight**:  
Future tasks requiring `door_positions` should prioritize:  
1. `extrude_walls` → 2. `resolve_door_positions` → 3. `publish`.  
This sequence avoids voiding the candidate and ensures the deliverable is complete.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: `build_floor_slabs` is required to produce `floor_slabs` for the deliverable.

**Observations from Trajectory R08:**  
- The starting inventory included `assembled_plan`, `metric_mosaic`, `source_sheets`, and `wall_axes`, but not `floor_slabs`.  
- Steps executed: `split_intersections` → `split_axes`, `weld_endpoints` → `wall_network`, `build_wall_footprints` → `wall_footprints`.  
- The `publish` action failed because `floor_slabs` were not in the confirmed inventory.  

**Supported Rules:**  
- To deliver `floor_slabs`, the `build_floor_slabs` tool must be executed (not tested in this trajectory).  
- Intermediate steps like `split_intersections`, `weld_endpoints`, and `build_wall_footprints` are insufficient for the deliverable.  

**Untested Possibility:**  
- Whether `build_floor_slabs` requires prior steps like `trace_rooms` to identify room boundaries (not confirmed here).  

**Evidence Rules Out:**  
- The assumption that `wall_footprints` or `wall_network` alone suffice for `floor_slabs`.  

**Alternative Explanations Preserved:**  
- The failure might also depend on missing inputs (e.g., room boundaries from `trace_rooms`) or uncalibrated metrics (e.g., `metric_mosaic`).  

**Applicability:**  
- This skill applies to tasks requiring `floor_slabs` when `build_floor_slabs` is untested but logically necessary.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: **Extrude Walls Before Cutting Openings**

**Supported Rules**:  
- To produce `walls_with_openings`, **`extrude_walls` must be executed before `cut_openings`**.  
  - *Observation*: In trajectory **R09**, `cut_openings` was never called, and `walls_with_openings` was absent from `available_outputs` at submission. The required `wall_solids` (input for `cut_openings`) were never generated, as `extrude_walls` was not executed.  
  - *Inference*: The failure to submit the deliverable (`publication_rejected`) confirms that `walls_with_openings` is required for `complete_model`, and this depends on `extrude_walls` → `cut_openings`.  

**Applicability**:  
- This rule applies when the target deliverable includes **walls with scheduled door openings**.  
- Required sequence:  
  `build_wall_footprints` → `extrude_walls` (produces `wall_solids`) → `resolve_door_positions` → `cut_openings` (produces `walls_with_openings`).  

**Unresolved Cases**:  
- Whether `extrude_walls` can be skipped if `wall_solids` are already present in `starting_stock` (not tested here).  
- Whether alternative workflows (e.g., reordering `trace_rooms` or `build_floor_slabs`) could avoid this dependency (not ruled out by evidence).  

**Cited Trajectory**:  
- **R09**: Missing `extrude_walls` → missing `wall_solids` → `cut_openings` never executed → `walls_with_openings` absent → `publish` failed.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Completion Workflow

**Supported Rules:**  
- **Trace rooms** (`trace_rooms`) must precede floor slab construction to define room boundaries.  
- **Build floor slabs** (`build_floor_slabs`) requires `room_boundaries` (produced by `trace_rooms`) as input.  
- **Resolve door positions** (`resolve_door_positions`) and **cut openings** (`cut_openings`) are required to finalize wall solids with openings before submission.  
- **Publish** (`publish`) is valid only when `floor_slabs` and `walls_with_openings` are in inventory, alongside pre-existing `wall_solids` (from starting_stock).  

**Applicability:**  
This sequence applies when starting_stock includes `assembled_plan`, `wall_solids`, and `wall_network`, as in trajectory **R10**. The steps `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish` achieve the target `complete_model` with minimal calls.  

**Unresolved Cases:**  
- Untested: Whether `calibrate_east_sheet`/`calibrate_west_sheet` could be omitted if `metric_mosaic` (from starting_stock) suffices for calibration.  
- Evidence rules out: Repeating `extrude_walls` (already in starting_stock) or reusing incomplete outputs like `wall_footprints` (pre-existing but unused in this path).  

**Cited Trajectory:** R10 (successful outcome with observed steps).
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Door Position Resolution Dependency

**Supported Rule:**  
To successfully resolve door positions (`resolve_door_positions`), the `walls_with_openings` artifact must be present in the inventory. This requires executing `cut_openings` after `extrude_walls` to define openings in the wall solids.  

**Applicability:**  
- **Required Sequence:** `extrude_walls` → `cut_openings` → `resolve_door_positions`  
- **Evidence:** In trajectory **R11**, `resolve_door_positions` failed when invoked directly after `extrude_walls`, without prior execution of `cut_openings`. The inventory at that step included `wall_solids` but not `walls_with_openings`, indicating the missing dependency.  

**Unresolved Cases:**  
- Whether `resolve_door_positions` can operate on `wall_solids` alone (without `walls_with_openings`) remains untested. This instance only confirms that the current workflow fails without `cut_openings`.  

**Alternative Explanations:**  
- The failure might also stem from incomplete wall network topology or missing room boundary data, but the trajectory does not provide evidence for these factors.  

**Trajectory Reference:**  
- **R11** (Step 4): `resolve_door_positions` triggered irreversible failure, with `walls_with_openings` absent from `available_outputs`.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Floor Slab Generation for Enclosed Rooms

**Supported Rules:**  
- **Prerequisite Sequence:** To generate `floor_slabs`, the workflow must first establish `wall_network` (via `weld_endpoints`), then `wall_footprints` (via `build_wall_footprints`), and finally `room_boundaries` (via `trace_rooms`). These steps are necessary to define room enclosures before slab creation.  
- **Inventory Dependency:** The `starting_stock` includes `assembled_plan`, `split_axes`, and `wall_axes`, which are preconditions for `weld_endpoints` and `trace_rooms`. Reusing these avoids redundant processing.  
- **Submission Trigger:** Use `publish` only when `floor_slabs` and all required intermediate outputs (e.g., `room_boundaries`) are confirmed in `available_outputs`.  

**Applicability:**  
This sequence was validated in trajectory **R12** (observed steps 1–4). The `floor_slabs` were successfully generated after completing `weld_endpoints`, `build_wall_footprints`, and `trace_rooms`, confirming the dependency chain.  

**Unresolved Cases:**  
- **Alternative Paths:** The evidence does not rule out substituting `weld_endpoints` with `extrude_walls` + `cut_openings` if `wall_solids` were available (not tested here).  
- **Resource Constraints:** The impact of `work_units` on processing order is unspecified; this trajectory used 12 units without exhaustion.  

**Cited Observations:**  
- Trajectory **R12** steps 1–4 confirm the sequence `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs` succeeds.  
- The `inspect` tool could verify `episode_completed_operations` to infer missing prerequisites if inventory is incomplete.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Wall and Floor Assembly Workflow

**Supported Rule**:  
To deliver a complete floor-plan model with rooms and door openings, **weld_endpoints → extrude_walls → trace_rooms → build_floor_slabs → resolve_door_positions → cut_openings** is a valid processing sequence. This workflow produces `floor_slabs` and `walls_with_openings`, satisfying the required `complete_model` output.  

**Applicability**:  
- **Confirmed** by trajectory R13, where this sequence was executed successfully with no irreversible failures.  
- **Inputs** must include `wall_axes` (from starting_stock) and `split_axes` (from starting_stock or prior processing).  
- **Dependencies**: `weld_endpoints` requires `wall_axes`; `extrude_walls` requires `wall_footprints` (built in step 2).  

**Unresolved Cases**:  
- **Untested alternatives**: Could `trace_rooms` be skipped if `room_boundaries` are not explicitly required? (Not ruled out here.)  
- **Missing validation**: No evidence confirms whether `metric_mosaic` or `assembled_plan` are strictly necessary for success.  

**Observations from R13**:  
- All steps consumed 1 work unit each, aligning with resource constraints.  
- Final submission via `publish` succeeded only after `walls_with_openings` and `floor_slabs` were in inventory.  

**Note**: A single trajectory cannot confirm this is the *only* valid sequence, but it establishes a working pattern for this instance.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: `Resolve door positions before cutting openings`

**Supported Rule:**  
To produce `walls_with_openings`, first execute `resolve_door_positions` to locate scheduled openings in model coordinates, then apply `cut_openings` on `wall_solids` (which must already exist in the inventory). This sequence is confirmed by trajectory **R14**, where `resolve_door_positions` (step 2) generated `door_positions`, enabling `cut_openings` (step 3) to successfully produce the target output.

**Applicability:**  
This rule applies when the required deliverable is `walls_with_openings` and `wall_solids` are already present (as in starting_stock). The `resolve_door_positions` step ensures the openings are correctly mapped before modifying the wall solids.

**Unresolved Cases:**  
- Whether `trace_rooms` (step 1 in R14) is strictly necessary or redundant when `wall_solids` and `wall_network` are already in inventory. The evidence does not rule out skipping this step, as the success of R14 may have relied on prior setup.  
- Alternative methods for obtaining `door_positions` (e.g., deriving from `wall_axes` or `split_axes`) are not tested here.  

**Observations from R14:**  
- `resolve_door_positions` and `cut_openings` were critical for achieving the target.  
- Reusing existing `wall_solids` (from starting_stock) avoided redundant processing.  
- `trace_rooms` was executed but its necessity for this specific deliverable remains unproven.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: **Build Floor Slabs After Room Boundaries Are Traced**

**Supported Rules**  
- **Observations**: In trajectory `R15`, the `trace_rooms` operation (producing `room_boundaries`) was completed before attempting to publish. However, the required output `floor_slabs` was never generated, leading to a rejected publication. This establishes that `build_floor_slabs` must be executed **after** `trace_rooms` to fulfill the deliverable.  
- **Applicability**: The `build_floor_slabs` tool is necessary to generate `floor_slabs`, which is explicitly required for the task. The existing inventory (`starting_stock`) already includes `assembled_plan`, `split_axes`, and `wall_network`, implying room geometry is pre-established.  

**Unresolved Cases**  
- **Untested Possibility**: Could `build_floor_slabs` require additional prerequisites (e.g., `wall_footprints` or `room_boundaries`)? While `trace_rooms` was executed, the direct dependency between `room_boundaries` and `build_floor_slabs` is inferred but not explicitly validated in this trajectory.  
- **Evidence Rules Out**: Repeating prior steps (e.g., `extrude_walls`, `cut_openings`) or omitting `build_floor_slabs` permanently voids the candidate, as seen in the failed submission.  

**Action Plan**  
1. Execute `build_floor_slabs` **after** `trace_rooms` confirms `room_boundaries`.  
2. Verify `floor_slabs` is in the inventory before using `publish`.  

**Cited Trajectory**: R15 (failed publication due to missing `floor_slabs`).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Floor-Plan Model Completion Workflow

**Supported Rules**  
- **Extrude walls** (`extrude_walls`) must precede **cutting openings** (`cut_openings`) to generate `wall_solids`, which are required for door positioning and final wall modification.  
- **Trace rooms** (`trace_rooms`) is necessary to define `room_boundaries` before building floor slabs (`build_floor_slabs`), ensuring spatial coherence.  
- **Resolve door positions** (`resolve_door_positions`) must occur after `wall_solids` are available but before `cut_openings` to align openings with model coordinates.  
- **Publish** (`publish`) is valid only when `floor_slabs` and `walls_with_openings` are confirmed in inventory, alongside pre-existing `assembled_plan` and `metric_mosaic` from starting stock.  

**Applicability**  
This sequence applies to tasks requiring a complete floor-plan model with rooms, floors, and scheduled door openings. Pre-existing components (`assembled_plan`, `wall_network`, etc.) in starting stock eliminate redundant steps like calibration or sheet stitching.  

**Unresolved Cases**  
- No evidence confirms whether `split_axes` or `wall_axes` influence the workflow, though they were present in starting stock.  
- Alternative orders (e.g., `trace_rooms` after `cut_openings`) are untested but not ruled out by this trajectory.  

**Trajectory Evidence**  
- **R16** successfully used `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish` with no voided candidates.  
- Submission was blocked until `walls_with_openings` and `floor_slabs` were confirmed.  

**Untested Possibility**  
Whether `calibrate_east_sheet`/`calibrate_west_sheet` could be omitted if `metric_mosaic` is already validated in starting stock.  

**Evidence-Ruled-Out Cases**  
- Repeating operations (e.g., re-running `extrude_walls`) is invalid, as confirmed by the irreversible failure condition in instructions.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Wall Opening Preparation Workflow

**Supported Rule:**  
To produce `walls_with_openings`, the `cut_openings` tool must be executed **after** `resolve_door_positions` to obtain `door_positions`. This sequence is required because `cut_openings` depends on `door_positions` as input, which is not generated by any other operation in the provided toolset.

**Applicability:**  
- Observed in trajectory **R17**: The steps included `extrude_walls` (producing `wall_solids`) but omitted `resolve_door_positions` and `cut_openings`. The final `publish` failed because `walls_with_openings` was not in the available outputs.  
- Confirmed by tool dependencies: `cut_openings` requires `door_positions` (produced by `resolve_door_positions`), which was never triggered in the trajectory.

**Unresolved Cases:**  
- **Untested possibility**: Could `door_positions` be inferred from `assembled_plan` or `metric_mosaic` without explicit `resolve_door_positions`? The evidence does not rule this out, but the toolset explicitly names `resolve_door_positions` as the only producer of `door_positions`.  
- **Alternative explanation**: If `door_positions` were already present in `starting_stock` (not stated in the task), the workflow might succeed. However, the provided `starting_stock` lists only `assembled_plan`, `metric_mosaic`, and `source_sheets`.

**Actionable Insight:**  
For future tasks requiring `walls_with_openings`, prioritize:  
1. `resolve_door_positions` → 2. `cut_openings`  
after wall solids are generated. Omitting these steps will permanently block submission.  

**Cited Trajectory:** R17 (failed publication due to missing `walls_with_openings`).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Floor-Plan Completion Workflow

**Supported Rules:**  
- To deliver a complete floor-plan model (`complete_model`), **both** `floor_slabs` and `walls_with_openings` are required.  
- The sequence `extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → extrude_walls` generates `wall_solids` but **does not include door openings** (requires `resolve_door_positions + cut_openings`).  
- `build_floor_slabs` must be executed separately to generate floor outputs.  

**Applicability:**  
- Observed in trajectory **R18**: The failed `publish` step occurred because `walls_with_openings` and `floor_slabs` were absent from the inventory.  
- The starting stock included `assembled_plan` and `metric_mosaic`, but these alone are insufficient for submission.  

**Unresolved Cases:**  
- **Untested possibility**: Could `cut_openings` be applied directly to `wall_solids` without prior `resolve_door_positions`?  
- **Ruled out**: The workflow in R18 (focusing on wall axes and extrusion) **cannot** produce `walls_with_openings` without explicitly resolving door positions and cutting openings.  

**Inventory Requirements for Submission:**  
- `floor_slabs` (from `build_floor_slabs`)  
- `walls_with_openings` (requires `resolve_door_positions` + `cut_openings`)  
- All intermediate steps (e.g., `wall_network`, `wall_solids`) are prerequisites but not sufficient alone.  

**Note**: A single trajectory cannot confirm universal dependencies, but this pattern aligns with the task’s stated requirements.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Cutting Scheduled Openings in Walls**

**Supported Rule**:  
To deliver `walls_with_openings`, the sequence **`extrude_walls` → `resolve_door_positions` → `cut_openings`** is required. This is established by trajectory **R19**, where:  
- `extrude_walls` generated `wall_solids` (needed as input for `cut_openings`).  
- `resolve_door_positions` produced `door_positions` (required to define openings in `cut_openings`).  
- `cut_openings` directly yielded the target `walls_with_openings`.  

**Applicability**:  
This sequence applies when the starting stock includes `wall_footprints` (as in R19) and the deliverable requires openings in walls. The steps are irreversible and depend on prior processing of wall geometry.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled out**: Reordering `resolve_door_positions` before `extrude_walls` is invalid, as `door_positions` depend on wall solids (trajectory R19’s success depends on this order).  
- **Untested**: Whether alternative inputs (e.g., precomputed `door_positions`) could bypass `resolve_door_positions` is unknown.  

**Unresolved Cases**:  
This trajectory does not confirm if `extrude_walls` is strictly necessary if `wall_solids` are already present in starting_stock. Alternative paths (e.g., reusing existing `wall_solids`) remain plausible but untested here.  

**Cited Evidence**: Trajectory R19 (steps 1–3).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Assemble Complete Floor-Plan Model

**Supported Rules**  
- **Sequence Dependency**: To deliver `complete_model`, **build_floor_slabs** must precede **extrude_walls** (trajectory R20: steps 1→2).  
- **Precondition for Openings**: **resolve_door_positions** must occur before **cut_openings** (trajectory R20: steps 3→4).  
- **Inventory Utilization**: Reuse `wall_footprints` (from starting_stock) as input for **extrude_walls** to generate `wall_solids`.  

**Applicability**  
- Starting_stock must include `assembled_plan`, `wall_footprints`, `wall_network`, and `split_axes` (as in R20).  
- Required outputs: `floor_slabs`, `walls_with_openings`, and `complete_model` (via **publish**).  

**Unresolved Cases**  
- **Untested Possibility**: Could `calibrate_east_sheet`/`calibrate_west_sheet` be skipped if `metric_mosaic` is already in starting_stock? (Not ruled out by evidence.)  
- **Evidence Rules Out**: No need to **stitch_sheets** or **trace_rooms** if `assembled_plan` and `room_boundaries` are already present in starting_stock (as in R20).  

**Trajectory Reference**  
- R20: Steps 1–5 confirm the sequence: `build_floor_slabs` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  

**Alternative Explanations**  
- If `wall_solids` were already in starting_stock, **extrude_walls** could be skipped.  
- **resolve_door_positions** might be redundant if `door_positions` are precomputed in starting_stock.  

---  
This skill assumes the provided starting_stock and required_output match the context of R20. Adjustments may be needed for variants with missing preconditions.
</trajectory_skill>