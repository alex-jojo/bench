<trajectory_skill id="R01">


### Provisional Skill: Door Position Calibration Workflow

**Established Rules**  
1. **Calibration Prerequisite**: If `east_metric` is not in starting_stock, calibrate the east sheet (`calibrate_east_sheet`) before stitching. This trajectory confirmed `west_metric` was needed but `east_metric` was already present.  
2. **Sheet Assembly**: Stitch fragments (`stitch_sheets`) to produce `assembled_plan` as a prerequisite for wall-axis extraction.  
3. **Wall Network Construction**:  
   - Extract wall axes (`extract_wall_axes`) → split intersections (`split_intersections`) → weld endpoints (`weld_endpoints`) to form `wall_network`.  
   - These steps are required to resolve door positions in model coordinates.  
4. **Door Position Resolution**: Use `resolve_door_positions` on the completed `wall_network` to generate `door_positions`, the target output.  

**Observations from Trajectory R01**  
- `east_metric` was available in starting_stock, so `calibrate_east_sheet` was unneeded here.  
- The sequence `stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions` was valid and sufficient for publication.  

**Untested Possibilities**  
- Could `split_intersections` and `weld_endpoints` be reordered? (Not ruled out; dependency order is inferred but not strictly enforced by the system.)  
- Could `resolve_door_positions` bypass wall-network steps if door data is directly derivable from `assembled_plan`? (Ruled out by this trajectory’s success; wall-network steps were required.)  

**Submission Requirement**  
Publish only when `door_positions` is confirmed in available_outputs, as it was in step 7 of R01.  

**Alternative Explanations**  
- If `east_metric` were missing, calibration would be mandatory.  
- Other paths (e.g., skipping `split_intersections`) might fail silently unless tested.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Floor Slab Construction Workflow

**Supported Rule**:  
To deliver floor slabs for enclosed rooms (`floor_slabs`), the following sequence is required:  
1. **Stitch fragments** (`stitch_sheets`) to assemble the plan.  
2. **Extract wall axes** (`extract_wall_axes`), **split intersections** (`split_intersections`), and **weld endpoints** (`weld_endpoints`) to form a coherent wall network.  
3. **Build wall footprints** (`build_wall_footprints`) and **trace room boundaries** (`trace_rooms`) to define spatial enclosures.  
4. Finally, **construct floor slabs** (`build_floor_slabs`) using the traced room boundaries.  

**Applicability**:  
This workflow was confirmed in trajectory **R02** (observed in steps 1–7). The `floor_slabs` output was achieved only after completing all preceding operations, which established room boundaries as a prerequisite.  

**Unresolved Cases**:  
- **Untested possibilities**: Alternative paths (e.g., reordering `split_intersections` and `weld_endpoints`) or shortcuts (e.g., skipping `trace_rooms` if room boundaries are pre-defined) are not ruled out by this evidence.  
- **Evidence rules out**: Direct construction of `floor_slabs` without first tracing room boundaries (`trace_rooms`), as this step was mandatory in the successful trajectory.  

**Note**: A single trajectory cannot confirm universal dependencies. Future tasks should verify if `trace_rooms` is strictly necessary or if other methods (e.g., using `wall_network` directly) could substitute it.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: **Build Floor Slabs Before Publishing**

**Supported Rules & Observations:**  
- **Necessity of `floor_slabs`:** The trajectory shows that the `publish` action failed despite completing wall-related steps (`walls_with_openings`, `wall_solids`, etc.). The required deliverable (`complete_model`) likely demands both structural walls and floors. Since `floor_slabs` were never produced in the inventory (starting_stock did not include them, and no `build_floor_slabs` action was taken), the missing output directly correlates with the rejected publication.  
- **Dependency Chain:** The steps executed (`weld_endpoints`, `extrude_walls`, `cut_openings`) depend on prior wall network construction but do not address floor generation. The task’s target ("room floors and walls") explicitly requires floors, which were unaddressed here.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or assembling a metric mosaic (`calibrate_mosaic`) is not required for this deliverable, as their outputs (`east_metric`, `west_metric`, `assembled_plan`) were already present in the starting_stock and did not affect the publication outcome.  
- **Untested:** Whether `metric_mosaic` or other calibration steps are indirectly required for `complete_model` remains unproven. This trajectory does not confirm their necessity or exclusion.  

**Applicability:**  
This rule applies to tasks requiring both structural walls and floors. Future steps must include `build_floor_slabs` before `publish`, as evidenced by the failure here. Alternative explanations (e.g., missing `room_boundaries`) are not ruled out but are unrelated to the explicit floor requirement.  

**Cited Trajectory:** R03 (failed publication due to missing `floor_slabs`).
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: **Deliver Walls with Openings Requires `extrude_walls` and `cut_openings`**

#### Observations from Trajectory R04:
- The work order required `walls_with_openings` as the deliverable.  
- The starting inventory included `wall_network` (from prior processing), but **not** `wall_solids` or `walls_with_openings`.  
- Steps taken:  
  - `resolve_door_positions` (produced `door_positions`)  
  - `trace_rooms` (produced `room_boundaries`)  
  - `build_floor_slabs` (produced `floor_slabs`)  
  - `publish` (rejected, as `walls_with_openings` was missing).  
- **Critical gap**: The trajectory omitted `extrude_walls` (to generate `wall_solids`) and `cut_openings` (to generate `walls_with_openings`), which are required to fulfill the deliverable.  

#### What the Evidence Establishes:
- **Necessary operations**: To produce `walls_with_openings`, `extrude_walls` (requires `wall_network`) must first generate `wall_solids`, followed by `cut_openings` (requires `wall_solids` and `door_positions`).  
- **Invalid assumption**: Building `floor_slabs` or tracing rooms does not satisfy the deliverable requirement.  

#### Untested Possibilities vs. Ruled-Out Cases:
- **Ruled out**:  
  - Publishing before completing `extrude_walls` and `cut_openings` is invalid (observed in R04).  
  - `floor_slabs` or `room_boundaries` alone are insufficient for the deliverable.  
- **Untested**:  
  - Whether alternative paths (e.g., reusing `wall_footprints` instead of `wall_network`) could achieve `walls_with_openings` (not confirmed by this trajectory).  

#### Applicability:
- This rule applies to work orders targeting `walls_with_openings`, where dependencies on `extrude_walls` and `cut_openings` are mandatory.  
- **Alternative explanations**: If `wall_solids` were already present in `starting_stock`, `cut_openings` might suffice. However, this trajectory confirms that `extrude_walls` is required when `wall_solids` is missing.  

#### Cited Evidence:
- Trajectory R04: `publish` failed due to missing `walls_with_openings`, despite completing `resolve_door_positions` and `trace_rooms`.  
- `wall_network` was present in `starting_stock`, but `wall_solids` was not, indicating `extrude_walls` was unexecuted.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Door Position Calibration Workflow

**Established Rules**  
- To deliver `door_positions`, the `resolve_door_positions` tool must be executed.  
- This requires prior completion of `wall_solids` (via `extrude_walls`) and `assembled_plan` (via `stitch_sheets`).  
- `resolve_door_positions` depends on wall geometry and scheduled openings, which are not automatically inferred from `split_axes` or `wall_axes` alone.  

**Observations from Trajectory R05**  
- The attempt to `publish` failed because `door_positions` was not in the confirmed inventory.  
- The trajectory included `stitch_sheets`, `extract_wall_axes`, and `split_intersections`, but skipped `extrude_walls` and `resolve_door_positions`.  
- The evidence rules out that `door_positions` can be generated without explicitly calling `resolve_door_positions`.  

**Untested Possibilities**  
- Whether `resolve_door_positions` could use alternative inputs (e.g., `wall_network` from `weld_endpoints`) instead of `wall_solids`.  
- If `cut_openings` (requiring `wall_solids`) is optional for door-positioning tasks.  

**Constraints**  
- A single example (R05) cannot confirm that `resolve_door_positions` is *always* required or *never* sufficient. Alternative paths remain plausible but unvalidated.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Wall Model Construction Workflow

**Supported Rules:**
- To deliver `walls_with_openings`, the sequence **extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings** is required.  
- `cut_openings` depends on `door_positions` (from `resolve_door_positions`) and `wall_solids` (from `extrude_walls`).  
- `extrude_walls` requires `wall_footprints` (from `build_wall_footprints`), which depends on `wall_network` (from `weld_endpoints`).  
- `weld_endpoints` requires `split_axes` (from `split_intersections`) and `wall_axes` (from `extract_wall_axes`).  

**Applicability:**  
This workflow applies when starting with `assembled_plan`, `east_metric`, `west_metric`, and `source_sheets` (as in trajectory R06). It assumes no need for `stitch_sheets` or `calibrate_mosaic` since the required fragments are already calibrated.  

**Unresolved Cases:**  
- Untested: Could `resolve_door_positions` or `build_wall_footprints` be reordered? The evidence does not rule this out.  
- Untested: Are intermediate outputs like `wall_network` or `split_axes` reusable in alternative workflows? Not confirmed here.  

**Observations from R06:**  
- All steps in the sequence completed successfully, confirming dependency order.  
- `publish` was valid after `walls_with_openings` was confirmed in inventory.  

**Evidence-Ruled-Out Possibilities:**  
- Repeating completed steps (e.g., re-running `extract_wall_axes`) would void the candidate.  
- Skipping steps like `split_intersections` or `weld_endpoints` would leave dependencies unmet for `extrude_walls`.  

**Alternative Explanations:**  
- If `assembled_plan` were missing, `stitch_sheets` might be required first.  
- If `door_positions` were precomputed, `resolve_door_positions` could be skipped.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Floor Slab Construction Workflow

**Supported Rules**  
1. **Calibration and Assembly**: To prepare for floor slab generation, calibrate both east and west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitch them into an assembled plan (`stitch_sheets`).  
2. **Wall Axis Extraction**: Extract wall axes from the assembled plan (`extract_wall_axes`) to define structural boundaries.  

**Applicability**  
- These steps are necessary but **insufficient** for delivering `floor_slabs`. The trajectory `R07` failed at publication because `floor_slabs` were never generated.  
- **Missing dependencies**: The workflow requires additional steps to derive room boundaries (e.g., `split_intersections`, `weld_endpoints`, `trace_rooms`) before invoking `build_floor_slabs`.  

**Unresolved Cases**  
- **Untested possibility**: Whether `extract_wall_axes` alone is sufficient for downstream operations (e.g., does `split_intersections` require `wall_axes`?).  
- **Evidence rules out**: Publishing without `floor_slabs` in inventory (observed in `R07` step 4).  

**Alternative Explanations**  
- The failure in `R07` may stem from incomplete processing of wall networks or room boundaries, not the calibration/assembly steps themselves.  

**Cited Trajectory**  
- `R07`: Steps 1–3 completed calibration and axis extraction but omitted `build_floor_slabs` and room boundary derivation.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Floor-Plan Model Assembly

**Established Rules from Observations (Trajectory R08):**  
- **Required Output Dependency:** Submission of `complete_model` requires both `floor_slabs` and `walls_with_openings` in confirmed inventory.  
  - Observed: `floor_slabs` was produced (Step 6), but `walls_with_openings` was **not** generated.  
  - Evidence: `cut_openings` (prerequisite for `walls_with_openings`) was never executed.  

- **Processing Order Constraints:**  
  - `resolve_door_positions` (Step 4) depends on `wall_solids` (from `extrude_walls`), which was **not** completed.  
  - `build_wall_footprints` (Step 3) is independent but insufficient for wall construction without `extrude_walls` → `cut_openings`.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:**  
  - `split_intersections` → `weld_endpoints` → `build_wall_footprints` alone is **insufficient** to satisfy `complete_model` requirements.  
  - `resolve_door_positions` without `walls_with_openings` does not fulfill deliverable criteria.  

- **Untested Possibility:**  
  - Whether `extrude_walls` → `cut_openings` (producing `walls_with_openings`) could have been substituted for `build_wall_footprints` to meet submission requirements.  

**Alternative Explanations Preserved:**  
- The failure to submit might also stem from missing `metric_mosaic` calibration (via `calibrate_mosaic`), though this was not explicitly tested.  
- `trace_rooms` (Step 5) and `build_floor_slabs` (Step 6) were completed, but their sufficiency for `complete_model` remains unproven without `walls_with_openings`.  

**Actionable Insight:**  
To achieve `complete_model`, prioritize:  
1. `extrude_walls` → `cut_openings` (to generate `walls_with_openings`).  
2. Confirm `floor_slabs` and `walls_with_openings` are both present before using `publish`.  

**Trajectory Evidence Cited:**  
- R08: `publish` failed despite `floor_slabs` (Step 6), confirming `walls_with_openings` was missing.  
- No prior execution of `extrude_walls` or `cut_openings` in the trajectory.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Assemble Floor-Plan Model with Door Openings

**Supported Rules & Applicability**  
1. **Extrude walls** (`extrude_walls`) must precede **cutting openings** (`cut_openings`) to generate `wall_solids` as a prerequisite for scheduled openings.  
   - Observed in trajectory R09: `extrude_walls` (step 1) → `resolve_door_positions` (step 2) → `cut_openings` (step 3).  
   - Confirmed by inventory progression: `wall_solids` (produced by `extrude_walls`) was required for `cut_openings` to operate on wall solids.  

2. **Trace rooms** (`trace_rooms`) and **build floor slabs** (`build_floor_slabs`) are independent of wall-opening operations but required for final publication.  
   - Observed in R09: `trace_rooms` (step 4) and `build_floor_slabs` (step 5) were executed after wall-opening steps but before submission.  
   - Inventory confirmed `room_boundaries` and `floor_slabs` as mandatory for `complete_model` deliverable.  

3. **Publication** (`publish`) requires all of:  
   - `walls_with_openings` (from `cut_openings`),  
   - `floor_slabs` (from `build_floor_slabs`),  
   - `room_boundaries` (from `trace_rooms`).  
   - Trajectory R09 validated this via successful `publish` (step 6) after all three were in inventory.  

**Unresolved Cases**  
- **Alternative ordering**: Could `trace_rooms` or `build_floor_slabs` be deferred until after publication?  
  - *Untested*: The evidence does not rule this out, but the successful outcome in R09 assumes they are completed before submission.  
- **Redundancy**: Are `split_axes` or `wall_network` from starting_stock necessary for the deliverable?  
  - *Unconfirmed*: The trajectory did not reuse these, but their presence in starting_stock suggests they might be prerequisites for other steps (e.g., `extrude_walls`).  

**Cited Evidence**  
- Trajectory R09 steps 1–6, with `process_score` progression confirming dependency fulfillment.  
- Final `publish` observation confirmed all required outputs (`walls_with_openings`, `floor_slabs`, `room_boundaries`) were present.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Wall Model Assembly Workflow

**Supported Rule**:  
To deliver `walls_with_openings`, the required sequence is:  
1. **Extrude walls** (`extrude_walls`) to generate `wall_solids` from `wall_footprints` (not present in starting_stock).  
2. **Resolve door positions** (`resolve_door_positions`) to produce `door_positions`.  
3. **Cut openings** (`cut_openings`) using `wall_solids` and `door_positions` to yield `walls_with_openings`.  

**Observations from Trajectory R10**:  
- The attempt failed at `trace_rooms` (step 5), which likely required `room_boundaries` derived from `wall_footprints` (unavailable).  
- The inventory after step 4 included `wall_network` but no `wall_solids` or `door_positions`, confirming missing dependencies for `walls_with_openings`.  

**Untested Possibility**:  
Whether `wall_network` could bypass `extrude_walls` to generate `wall_solids` directly (e.g., via implicit geometry inference).  

**Evidence-Ruled-Out Cases**:  
- Reusing `wall_network` as a substitute for `wall_solids` in `cut_openings` (tool `cut_openings` explicitly requires `wall_solids`).  
- Skipping `resolve_door_positions` (tool `cut_openings` depends on `door_positions`).  

**Alternative Explanations**:  
- The starting_stock lacked `wall_footprints`, necessitating prior generation via `build_wall_footprints` (untested in this trajectory).  
- The failure at `trace_rooms` might have been unrelated to the main goal, but the task success depends on `walls_with_openings`, not room tracing.  

**Applicability**:  
This rule applies to work orders requiring `walls_with_openings` when `wall_footprints` are not pre-supplied. Trajectory R10 confirms the necessity of `extrude_walls` and `resolve_door_positions` as unskippable steps.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Door Position Workflow

**Supported Rule:**  
To deliver scheduled door positions in model coordinates (target `door_positions`), the following processing sequence is required:  
1. **Extract wall axes** (`extract_wall_axes`) from the assembled plan to define structural boundaries.  
2. **Split axes at intersections** (`split_intersections`) to resolve wall segment junctions.  
3. **Weld coincident endpoints** (`weld_endpoints`) to form a continuous wall network.  
4. **Resolve door positions** (`resolve_door_positions`) using the finalized wall network.  

**Applicability:**  
This sequence was validated in trajectory **R11** where `assembled_plan` was already present in `starting_stock`. The steps were executed in order, producing `door_positions` and enabling successful publication.  

**Unresolved Cases:**  
- No evidence confirms whether alternative sequences (e.g., reordering `split_intersections` and `weld_endpoints`) would also work.  
- The rule does not exclude dependencies on untested tools like `trace_rooms` or `cut_openings` in this specific context.  

**Observations from R11:**  
- `extract_wall_axes` → `split_axes` → `wall_network` → `door_positions` was confirmed.  
- `assembled_plan` (from `starting_stock`) was sufficient to initiate the workflow.  

**Alternative Explanations:**  
- If `wall_network` could be derived via other means (e.g., `build_wall_footprints` + `extrude_walls`), this might bypass `split_intersections`/`weld_endpoints`. However, this remains untested.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Floor Slab Construction Workflow

**Established Rules (from trajectory R12):**  
- **`split_intersections` → `split_axes`** is required before **`weld_endpoints` → `wall_network`** to form coherent wall connections.  
- **`wall_network`** and **`wall_axes`** (from starting_stock) are prerequisites for **`build_wall_footprints` → `wall_footprints`**.  
- **`trace_rooms` → `room_boundaries`** depends on **`wall_footprints`** and **`assembled_plan`** (from starting_stock).  
- **`build_floor_slabs` → `floor_slabs`** requires **`room_boundaries`** and **`wall_footprints`** as inputs.  

**Untested Possibilities:**  
- Whether **`split_intersections`** could be omitted if **`wall_axes`** (from starting_stock) already contains split data.  
- If **`weld_endpoints`** could be replaced by **`stitch_sheets`** (if `assembled_plan` implies endpoint alignment).  

**Ruled Out in This Case:**  
- **`calibrate_east_sheet`**/**`calibrate_west_sheet`** (already in starting_stock) are unnecessary for floor slab delivery.  
- **`extrude_walls`**/**`cut_openings`** are irrelevant to this task’s target of room floors.  

**Alternative Explanations Preserved:**  
- The dependency graph assumes **`assembled_plan`** implicitly includes room geometry; this may not hold in cases where **`stitch_sheets`** is required.  
- **`trace_rooms`** might alternatively depend on **`wall_network`** instead of **`wall_footprints`** in other configurations.  

**Submission Triggers:**  
- Only after **`floor_slabs`** is confirmed in available_outputs, alongside **`assembled_plan`** and **`room_boundaries`** (from starting_stock).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Floor Slab Delivery Workflow

**Supported Rule:**  
To deliver floor slabs (`floor_slabs`), the following sequence is required:  
1. Calibrate both drawing fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) to produce `east_metric` and `west_metric`.  
2. Stitch the fragments into an `assembled_plan` using `stitch_sheets`.  
3. Extract wall axes (`extract_wall_axes`) to generate `wall_axes`.  
4. **Trace enclosed rooms** (`trace_rooms`) to obtain `room_boundaries`, which is a prerequisite for building floor slabs.  
5. Use `build_floor_slabs` with `room_boundaries` to produce the required `floor_slabs`.  

**Applicability:**  
- Observed in trajectory **R13**: Calibration (`calibrate_east_sheet`), stitching (`stitch_sheets`), and wall-axis extraction (`extract_wall_axes`) were completed, but **`trace_rooms` was missing**, leading to the absence of `room_boundaries` and thus failure to generate `floor_slabs`.  
- Publication (`publish`) failed because `floor_slabs` were not in the inventory, confirming that **`room_boundaries` is a required input** for `build_floor_slabs`.  

**Unresolved Cases:**  
- **Untested possibility**: Could `trace_rooms` be omitted if `room_boundaries` are already present in `starting_stock`? (Not confirmed here.)  
- **Evidence rules out**: Directly publishing without `floor_slabs` (as attempted in R13) or skipping `trace_rooms` when `room_boundaries` are required.  

**Alternative Explanations Preserved:**  
- The dependency graph might allow parallel processing of wall-related steps (`extrude_walls`, `cut_openings`) alongside room tracing, but this was not tested in R13.  
- The failure in R13 does not prove `trace_rooms` is universally required, but it establishes a **strong correlation** between `room_boundaries` and `floor_slabs` generation.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Wall Model Construction Workflow

**Supported Rule**:  
To deliver `walls_with_openings`, the following sequence is required:  
1. **Split axes** (`split_intersections`) and **weld endpoints** (`weld_endpoints`) to form a coherent wall network.  
2. **Build wall footprints** (`build_wall_footprints`) to define structural boundaries.  
3. **Extrude walls** (`extrude_walls`) to create full-height solids.  
4. **Resolve door positions** (`resolve_door_positions`) to locate openings in model coordinates.  
5. **Cut openings** (`cut_openings`) to finalize the wall geometry.  

**Applicability**:  
- Confirmed by trajectory **R14**, where these steps succeeded with no irreversible failures.  
- All intermediate outputs (`wall_network`, `wall_solids`, `door_positions`) were prerequisites for `cut_openings`.  
- Submission via `publish` was valid only after `walls_with_openings` was confirmed in `available_outputs`.  

**Unresolved Cases**:  
- **Untested possibility**: Could `split_intersections` and `weld_endpoints` be skipped if `wall_axes` already form a network? (Not ruled out; trajectory R14 did not test this.)  
- **Evidence rules out**: Reusing incomplete `wall_axes` (e.g., unsplit or unwelded) to extrude walls, as this would fail `cut_openings` dependency.  

**Alternative Explanations**:  
- Other sequences (e.g., reordering `resolve_door_positions` before `extrude_walls`) might work if `door_positions` depend only on `assembled_plan` (not tested here).  
- The role of `stitch_sheets` or `calibrate_mosaic` is unclear in this instance, as they were not used in R14.  

**Trajectory Reference**:  
- R14 steps 1–6 demonstrate the validated path to `walls_with_openings`.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Resolving Door Positions Requires Wall Solids

**Supported Rule:**  
To generate `door_positions`, the `resolve_door_positions` tool requires `wall_solids` (produced by `extrude_walls`) and a `door_schedule` (not explicitly mentioned in the trajectory). The evidence from trajectory **R15** shows that attempting to publish without `door_positions` failed, as the required output was missing. The available outputs after step 3 included `wall_footprints` but not `wall_solids`, which are necessary for resolving door positions.

**Applicability:**  
- **Untested Possibility:** The `door_schedule` might be implicitly provided in `assembled_plan` or `source_sheets`, but this is not confirmed.  
- **Evidence-Ruled Out:** The trajectory confirms that `extrude_walls` (required for `wall_solids`) was not executed, and `resolve_door_positions` was never called. Without `wall_solids`, `resolve_door_positions` cannot succeed.  

**Unresolved Cases:**  
- Whether `door_schedule` is derived from `assembled_plan` or requires explicit input.  
- If `build_wall_footprints` (used in R15) is sufficient for door positioning, but this is contradicted by the failed publication.  

**Trajectory Reference:**  
- **R15** failed publication due to missing `door_positions`, with `wall_solids` absent from available outputs.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Floor-Plan Assembly Workflow

**Supported Rules**  
- **Wall Assembly Sequence**: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` is required to generate `walls_with_openings`.  
- **Floor Slab Dependency**: `trace_rooms` must precede `build_floor_slabs` to define room boundaries for slab placement.  
- **Publication Readiness**: Submission via `publish` requires confirmed presence of `floor_slabs` and `walls_with_openings` in inventory.  

**Applicability**  
- Starting stock included `wall_network`, `split_axes`, and `assembled_plan`, enabling direct wall footprint construction.  
- Trajectory R16 validated that `calibrate_east_sheet`/`calibrate_west_sheet` were unnecessary here (already provided in starting_stock).  

**Unresolved Cases**  
- Alternative paths (e.g., using `stitch_sheets` or `calibrate_mosaic`) were not tested but not ruled out.  
- No evidence confirms whether `build_wall_footprints` is strictly required if `wall_network` already exists.  

**Observations**  
- Trajectory R16 succeeded by reusing `wall_network` and completing missing steps (`build_wall_footprints`, `trace_rooms`) to satisfy `complete_model` requirements.  
- `process_score` progression confirmed incremental validation of required outputs before submission.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Wall Opening Preparation Workflow

**Supported Rule:**  
To achieve `walls_with_openings`, the sequence `extrude_walls → resolve_door_positions → cut_openings` is required. This is inferred from the failure of direct publication after `build_wall_footprints` (Trajectory R17, Step 8), which lacked the `wall_solids` input needed for `cut_openings`.

**Applicability:**  
- **Confirmed Dependencies:**  
  - `extrude_walls` (produces `wall_solids`) must precede `cut_openings`.  
  - `resolve_door_positions` (produces `door_positions`) is required to define opening locations for `cut_openings`.  

- **Observations from R17:**  
  - `build_wall_footprints` alone (Step 7) was insufficient for publication, as `walls_with_openings` depends on `wall_solids` and `door_positions`.  
  - The trajectory omitted `extrude_walls` and `resolve_door_positions`, which are critical for generating `walls_with_openings`.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `trace_rooms` or `build_floor_slabs` indirectly influence `cut_openings`?  
  - **Evidence Rules Out:** No, as `walls_with_openings` depends directly on `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  

**Alternative Explanations:**  
- If `wall_footprints` could be used as input for `extrude_walls`, but this is not explicitly stated in the tool definitions.  
- The `publish` step might have failed due to missing `metric_mosaic` calibration, but this is unrelated to the `walls_with_openings` workflow.  

**Actionable Insight:**  
Prioritize `extrude_walls` and `resolve_door_positions` before attempting `cut_openings` to ensure all prerequisites for `walls_with_openings` are met.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Floor Slab Production Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms, the sequence **weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs** is effective when:  
- `wall_axes` and `split_axes` are already available (from starting_stock).  
- `assembled_plan` and metric calibrations (`east_metric`, `west_metric`) are preprocessed.  

**Applicability:**  
This workflow was successful in trajectory **R18** (task_success: true). The required output `floor_slabs` was generated after creating `room_boundaries` via `trace_rooms`, which depends on `wall_footprints` (from `build_wall_footprints`) and a connected wall network (from `weld_endpoints`).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `trace_rooms` bypass `build_wall_footprints` if `wall_network` alone suffices?  
- **Evidence-Ruled Out:** Repeating prior steps (e.g., re-running `weld_endpoints`) would void the candidate, as confirmed by the irreversible_failure=false status and inventory tracking.  

**Alternative Explanations Preserved:**  
- The order of `weld_endpoints` and `build_wall_footprints` might be flexible if `wall_network` and `wall_footprints` are independent.  
- `split_axes` and `wall_axes` in starting_stock may have been sufficient for `trace_rooms`, but this was not tested.  

**Cited Trajectory:** R18 (steps 1–5).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Floor-Plan Model Completion Workflow

**Supported Rules:**
- To deliver a complete floor-plan model (`complete_model`), **both** `floor_slabs` and `walls_with_openings` must be present in the confirmed inventory before submission.
- The sequence `calibrate_east_sheet → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints` prepares the structural framework but does **not** satisfy publication requirements alone (observed in trajectory R19, step 6: `publish` failed despite completing these steps).

**Applicability:**
- This rule applies when the target is `complete_model` and the starting_stock includes only partial components (e.g., `source_sheets`, `west_metric` in R19). Missing dependencies like `floor_slabs` and `walls_with_openings` must be explicitly generated via `build_floor_slabs` and `cut_openings` (which require `wall_solids` and `door_positions`, respectively).

**Unresolved Cases:**
- Whether `trace_rooms` or `build_wall_footprints` are required for `floor_slabs`/`walls_with_openings` (not tested in R19).
- If `metric_mosaic` (from `calibrate_mosaic`) is ever required for publication (not tested in R19).

**Evidence:**
- Trajectory R19 failed at step 6 (`publish`) because `floor_slabs` and `walls_with_openings` were absent despite completing structural preparation steps.
- The evidence **rules out** publication before generating `floor_slabs` and `walls_with_openings` but does **not test** alternative orders involving `trace_rooms` or `build_wall_footprints`.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Wall Model Construction with Openings

**Supported Rule:**  
To deliver `walls_with_openings`, perform the sequence:  
1. `build_wall_footprints` (requires no prior outputs, produces `wall_footprints`)  
2. `extrude_walls` (requires `wall_footprints`, produces `wall_solids`)  
3. `cut_openings` (requires `wall_solids` and `door_positions`, produces `walls_with_openings`).  

**Applicability:**  
This sequence was validated in trajectory **R20**, where the starting inventory included `door_positions` and `wall_network` (presumably precomputed). The steps completed successfully with no voided candidates, confirming the dependency chain.  

**Observations:**  
- `build_wall_footprints` was the first actionable step, as it generated `wall_footprints` (missing in starting_stock).  
- `extrude_walls` depended on `wall_footprints` (produced in step 1).  
- `cut_openings` required `wall_solids` (from step 2) and `door_positions` (present in starting_stock).  
- `publish` was valid only after `walls_with_openings` was confirmed.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `wall_network` (in starting_stock) could bypass `build_wall_footprints` or `extrude_walls` (e.g., if `wall_solids` were precomputed).  
- **Ruled Out:** Repeating steps (e.g., re-running `build_wall_footprints`) or using unlisted dependencies (e.g., `split_axes` or `stitch_sheets`) to generate `walls_with_openings`.  

**Note:** This rule applies to this instance only. Alternative paths may exist in other cases, as a single trajectory cannot establish universal dependencies.
</trajectory_skill>