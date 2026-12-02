<trajectory_skill id="R01">


### Provisional Skill: Floor Slab Fabrication Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms, the following sequence is required:  
1. **Stitch fragments** (`stitch_sheets`) to assemble the plan.  
2. **Extract and split wall axes** (`extract_wall_axes` → `split_intersections`).  
3. **Weld endpoints** (`weld_endpoints`) to form a connected wall network.  
4. **Trace room boundaries** (`trace_rooms`) using the network.  
5. **Build floor slabs** (`build_floor_slabs`) from the room boundaries.  

**Applicability:**  
This workflow applies when starting with calibrated fragments (`east_metric`, `west_metric`) and source sheets, as in trajectory **R01**. The required output `floor_slabs` depends on `room_boundaries`, which in turn requires a complete wall network derived from processed axes.

**Unresolved Cases:**  
- **Untested possibility:** Could `stitch_sheets` be skipped if `assembled_plan` is already present in `starting_stock`?  
- **Evidence rules out:** Building `floor_slabs` without first tracing rooms (`trace_rooms`) or welding wall endpoints (`weld_endpoints`).  

**Cited Trajectory:**  
- **R01** confirms the necessity of processing axes, welding, and room tracing before slab generation.  

**Alternative Explanations:**  
- If `assembled_plan` were pre-supplied, `stitch_sheets` might be redundant.  
- Other deliverables (e.g., `metric_mosaic`) may require calibration steps not tested here.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: **Floor Plan Completion Requires Both Floor Slabs and Wall Openings**

**Supported Rules from Observations (Trajectory R02):**
- **Necessary Components:** The deliverable `complete_model` requires both `floor_slabs` and `walls_with_openings` to be present in the inventory. The trajectory successfully generated `walls_with_openings` but **did not execute** `build_floor_slabs`, leading to a rejected publication.
- **Processing Order:** `build_floor_slabs` must be executed after `cut_openings` (as seen in the tool dependencies: walls_with_openings → publish, but floor_slabs is independent). The failure to include `floor_slabs` in the final inventory directly caused the task to fail.

**Untested Possibilities vs. Ruled-Out Cases:**
- **Ruled Out:** The trajectory confirms that `walls_with_openings` alone are **insufficient** for the deliverable. The publication was explicitly rejected despite their presence.
- **Untested:** Whether `build_floor_slabs` could be executed **after** `cut_openings` (as a parallel or later step) to satisfy the deliverable. The evidence does not confirm or deny this alternative workflow.

**Alternative Explanations Preserved:**
- The `complete_model` might require additional unmentioned outputs (e.g., calibrated metrics or room boundaries). However, the trajectory’s `room_boundaries` and `metric_mosaic` were not explicitly tied to the publication failure. 

**Applicability:**  
This rule applies to tasks requiring a "complete_model" in this instance. Future steps must ensure both `floor_slabs` and `walls_with_openings` are generated before submission.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rules**  
1. **Prerequisite Processing Chain**:  
   To generate `door_positions`, the following steps are required in sequence:  
   - Process `wall_axes` via `split_intersections` → `weld_endpoints` to produce `wall_network`.  
   - Use `build_wall_footprints` to create `wall_footprints`.  
   - Apply `trace_rooms` on `assembled_plan` and `wall_network` to derive `room_boundaries`.  
   - Finally, invoke `resolve_door_positions` to produce the target `door_positions`.  

2. **Inventory Dependencies**:  
   - Starting stock must include `assembled_plan`, `wall_axes`, and calibrated metrics (`east_metric`, `west_metric`).  
   - Intermediate outputs (`split_axes`, `wall_network`, `wall_footprints`, `room_boundaries`) must be confirmed in inventory before proceeding.  

3. **Submission Timing**:  
   - Use `publish` only when `door_positions` is explicitly listed in `available_outputs`.  

**Applicability**  
- This workflow applies to tasks requiring door-position tables from fragmented plans with pre-calibrated metrics.  
- Assumes `assembled_plan` is already stitched and validated (e.g., via `stitch_sheets`).  

**Unresolved Cases**  
- **Untested Possibility**: Could `resolve_door_positions` bypass `trace_rooms` if room boundaries are redundant? (Not ruled out by this trajectory.)  
- **Evidence-Ruled-Out**: Direct calibration of `assembled_plan` (via `calibrate_mosaic`) is unnecessary here, as `assembled_plan` was already in starting_stock.  

**Cited Trajectory**  
- **ID**: R03  
- **Observations**: Steps 1–5 confirm the processing chain leading to `door_positions`; step 6 validates submission.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: **Extrude Walls Before Cutting Openings**

**Observations:**  
- The trajectory failed to produce `walls_with_openings` because `cut_openings` was attempted without first generating `wall_solids` via `extrude_walls`.  
- `resolve_door_positions` produced `door_positions`, but this alone does not enable `cut_openings` without `wall_solids`.  
- The starting inventory included `wall_footprints`, which is a prerequisite for `extrude_walls`.  

**Supported Rules:**  
- To achieve `walls_with_openings`, **`extrude_walls` must precede `cut_openings`**. This sequence is necessary to generate the wall solids required for cutting openings.  
- `resolve_door_positions` is insufficient without `wall_solids` to define where openings are cut.  

**Untested Possibility:**  
- Whether `extrude_walls` could be skipped if `wall_solids` were already present in the starting inventory (not tested here).  

**Unresolved Cases:**  
- No evidence confirms whether `extrude_walls` is universally required across all instances (this example alone cannot establish an "always" rule).  
- Alternative paths (e.g., reusing existing `wall_solids` if present) remain unvalidated.  

**Cited Trajectory:**  
- **R04**: Failed publication due to missing `walls_with_openings`; `cut_openings` was not executed because `wall_solids` were never generated.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: **Extrude walls before cutting openings**

**Supported Rules:**  
- To produce `walls_with_openings`, the required sequence is:  
  `wall_network` → `extrude_walls` (produces `wall_solids`) → `cut_openings` (produces `walls_with_openings`).  
- The failure at **step 7** (calling `trace_rooms` after `wall_network`) confirms that tracing rooms is not required for this deliverable and may interfere with subsequent steps.  

**Applicability:**  
- Observed in **trajectory R05**: After building `wall_network` (step 6), the next valid step is `extrude_walls`, not `trace_rooms`.  
- `cut_openings` depends on `wall_solids`, which requires `extrude_walls` to run first.  

**Unresolved Cases:**  
- Whether `trace_rooms` is ever valid for this instance (e.g., if room boundaries are needed for opening placement).  
- Alternative paths using `build_wall_footprints` or `build_floor_slabs` (not tested here).  

**Evidence:**  
- Trajectory R05 failed at step 7 when calling `trace_rooms` after `wall_network`, indicating this step is invalid for the target `walls_with_openings`.  
- No prior use of `extrude_walls` or `cut_openings` in the trajectory, implying they are missing steps.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Wall Model Construction Workflow

**Supported Rules**  
- To deliver `walls_with_openings`, the sequence **split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings** is required.  
- `split_intersections` must precede `weld_endpoints` to generate `split_axes` (needed for wall_network).  
- `resolve_door_positions` must precede `cut_openings` to provide `door_positions` for scheduled openings.  
- `extrude_walls` depends on `wall_footprints` (produced by `build_wall_footprints`).  

**Applicability**  
- Starting from `wall_axes` (in starting_stock), splitting intersections and welding endpoints creates a valid wall network.  
- `cut_openings` is the final step to produce the target `walls_with_openings`.  

**Unresolved Cases**  
- **Untested possibility**: Whether `trace_rooms` or `build_floor_slabs` are required for `walls_with_openings` (not needed in this trajectory).  
- **Ruled out**: Calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`) are unnecessary here, as their outputs (`east_metric`, `west_metric`, `metric_mosaic`) were already in starting_stock.  

**Observations**  
- Trajectory **R06** confirms the above sequence with `walls_with_openings` achieved via `cut_openings` (step 7).  
- `inspect` was not needed, as starting_stock and operation order inferred prior steps.  

**Alternative Explanations**  
- `trace_rooms` (step 5) may be part of a parallel workflow for room boundaries but does not affect the wall model delivery.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Resolve Door Positions Before Publication

**Supported Rules:**  
- To deliver `door_positions`, the `resolve_door_positions` tool must be executed. This step is required for publication, as evidenced by the failed attempt in trajectory **R07** where `door_positions` were absent from `available_outputs` during the final `publish` call.  
- The `resolve_door_positions` tool likely depends on prior steps like `stitch_sheets` (to assemble the plan) and `split_intersections` (to process axes), as these were completed before the failed publication.  

**Applicability:**  
- This rule applies to tasks requiring `door_positions` in model coordinates. The trajectory confirms that omitting `resolve_door_positions` blocks publication, even if other steps (e.g., `split_intersections`) are complete.  

**Unresolved Cases:**  
- The exact input dependencies for `resolve_door_positions` are not fully tested. While `assembled_plan` and `split_axes` were available in trajectory **R07**, it is unclear if these alone suffice to trigger `resolve_door_positions` or if additional steps (e.g., `trace_rooms`) are required. Alternative explanations include the possibility of missing inputs or incorrect ordering.  

**Observations from R07:**  
- `resolve_door_positions` was never invoked, leading to the absence of `door_positions` in `available_outputs`.  
- The `publish` tool rejected the submission due to incomplete inventory, confirming that `door_positions` are mandatory for the deliverable.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Trace Rooms Before Building Floor Slabs

**Supported Rule**:  
To generate `floor_slabs`, the `trace_rooms` tool must first be used to produce `room_boundaries`. This is required because the `build_floor_slabs` tool depends on room boundary data to define slab geometry.  

**Applicability**:  
Observed in trajectory **R08**: After calibrating fragments (`calibrate_west_sheet`), stitching sheets (`stitch_sheets`), and extracting wall axes (`extract_wall_axes`), the attempt to submit via `publish` failed. The inventory lacked `floor_slabs`, which could only be generated by `build_floor_slabs` after `room_boundaries` were available.  

**Untested Possibility**:  
Whether `trace_rooms` could be skipped if `room_boundaries` were already present in `starting_stock` (not tested here).  

**Evidence-Ruled-Out Cases**:  
- Direct submission without `floor_slabs` (trajectory R08’s failed `publish` confirms this).  
- Reusing incomplete data (e.g., `wall_axes` alone cannot substitute for `room_boundaries`).  

**Alternative Explanations**:  
If `room_boundaries` were implicitly derived from `assembled_plan` or `wall_axes`, but this is not supported by the tool definitions. The `trace_rooms` tool explicitly produces `room_boundaries`, which is required for `build_floor_slabs`.  

**Action Required for Future Tasks**:  
Run `trace_rooms` to generate `room_boundaries`, then use `build_floor_slabs` to create the deliverable before submitting.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Model Completion

**Supported Rules**  
- **Required Sequence**: To deliver `complete_model`, the workflow must include:  
  1. **Extrude walls** (`extrude_walls`) from `wall_network` to produce `wall_solids`.  
  2. **Cut openings** (`cut_openings`) using `door_positions` to generate `walls_with_openings`.  
  3. Ensure `floor_slabs` (produced by `build_floor_slabs`) and `walls_with_openings` are in the inventory before submission.  

**Applicability**  
- Observed in **trajectory R09**:  
  - `build_floor_slabs` and `resolve_door_positions` were executed, but `extrude_walls` and `cut_openings` were missing.  
  - `publish` failed because `walls_with_openings` (required for `complete_model`) were not in the inventory.  
- **Starting_stock** included `wall_network`, which is a prerequisite for `extrude_walls`.  

**Unresolved Cases**  
- **Untested possibility**: Whether `extrude_walls` requires additional inputs (e.g., `wall_axes` or `split_axes`) beyond `wall_network`.  
- **Evidence rules out**: Direct use of `wall_footprints` (produced by `build_wall_footprints`) to bypass `extrude_walls` and `cut_openings`.  

**Alternative Explanations**  
- The failure to submit in R09 might also depend on unverified dependencies of `cut_openings` (e.g., whether `door_positions` alone suffices or if `wall_solids` must be explicitly generated).  

**Trajectory Evidence**  
- **R09**: `publish` rejected due to missing `walls_with_openings`, confirming the necessity of `extrude_walls` → `cut_openings` for deliverable completeness.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules:**  
- **Sequence of Processing:** To deliver `complete_model` (room floors + walls with door openings), the trajectory confirms the necessity of:  
  1. **`extrude_walls`** (generates `wall_solids` from `wall_network` in starting_stock).  
  2. **`trace_rooms`** (identifies `room_boundaries` for floor slab alignment).  
  3. **`build_floor_slabs`** (produces `floor_slabs` using `room_boundaries`).  
  4. **`resolve_door_positions`** (maps openings to model coordinates via `door_positions`).  
  5. **`cut_openings`** (applies `door_positions` to `wall_solids`, yielding `walls_with_openings`).  
  6. **`publish`** (requires all of `floor_slabs`, `walls_with_openings`, and `assembled_plan` from starting_stock).  

**Applicability:**  
- This sequence assumes `wall_network` and `assembled_plan` are pre-existing (from starting_stock). The steps are ordered to ensure dependencies (e.g., `wall_solids` must precede `cut_openings`).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `trace_rooms` be deferred until after `cut_openings`? The evidence does not rule this out, but reordering might risk misalignment of room boundaries with post-cut wall geometry.  
- **Evidence-Ruled-Out Case:** Repeating prior steps (e.g., re-running `extrude_walls`) is invalid, as confirmed by the "single-use" processing rule and the trajectory’s avoidance of voiding the candidate.  

**Citations:**  
- Trajectory **R10** (steps 1–6) demonstrates the successful application of this sequence. Observations confirm that all required outputs (`floor_slabs`, `walls_with_openings`) were present in `available_outputs` before `publish`.  

**Note:** This skill is provisional; alternative paths (e.g., using `split_axes` or `stitch_sheets` earlier) remain untested in this instance.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rules:**
- To resolve door positions (`door_positions`), the workflow must first generate `wall_solids` via `extrude_walls` and then cut openings using `cut_openings`. These steps provide the necessary geometric context for positioning doors.

**Applicability:**
- Observed in **trajectory R11**: The attempt to call `resolve_door_positions` directly after constructing `wall_network` failed (candidate voided). This rules out resolving door positions without prior wall solidification and opening cuts. The required inputs for `resolve_door_positions` likely depend on `walls_with_openings`, which necessitates `extrude_walls` → `cut_openings`.

**Unresolved Cases:**
- Alternative paths (e.g., resolving door positions from `wall_network` alone) remain untested. The failure in R11 does not definitively prove such paths are invalid, but the evidence strongly suggests they are not viable here.

**Key Observations:**
- Trajectory R11 failed at step 6 (`resolve_door_positions`) after completing `wall_network` but missing `wall_solids` and `walls_with_openings`.
- The `cut_openings` tool (producing `walls_with_openings`) was never invoked, indicating a missing prerequisite for door positioning. 

**Actionable Insight:**
- Always prioritize `extrude_walls` → `cut_openings` before `resolve_door_positions` when generating door-position data.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rule:**  
To generate `door_positions` for a floor plan, the following sequence is required:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to resolve axis crossings.  
3. **Weld endpoints** (`weld_endpoints`) to form a connected wall network (`wall_network`).  
4. **Trace rooms** (`trace_rooms`) to identify enclosed spaces (`room_boundaries`).  
5. **Resolve door positions** (`resolve_door_positions`) using the processed wall network and room data.  

**Applicability:**  
This sequence was successful in trajectory **R12** (instance `FP07`), where `door_positions` were produced after these steps. The starting inventory included `assembled_plan`, `east_metric`, and `west_metric`, implying pre-calibrated fragments were sufficient for wall processing.  

**Unresolved Cases:**  
- **Untested possibility:** Could `split_intersections` or `weld_endpoints` be skipped if the input `assembled_plan` already contains resolved wall junctions?  
- **Evidence rules out:** Reusing unprocessed `wall_axes` (without splitting/welding) directly for `resolve_door_positions`—this would fail due to missing `wall_network` and `room_boundaries` dependencies.  

**Alternative Explanations:**  
The order of `trace_rooms` and `resolve_door_positions` might be flexible if room boundaries are not strictly required for door positioning. However, this trajectory confirms the current sequence as valid.  

**Cited Trajectory:** R12 (successful `door_positions` generation).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Room Floor Slab Generation

**Supported Rule:**  
To deliver floor slabs for enclosed rooms, first weld wall endpoints into a network (`weld_endpoints`), then construct wall footprints (`build_wall_footprints`), trace room boundaries (`trace_rooms`), and finally generate floor slabs (`build_floor_slabs`). This sequence was confirmed in trajectory **R13**, where these steps produced the required `floor_slabs` output and succeeded on submission.

**Applicability:**  
This rule applies when the starting inventory includes pre-calibrated fragments (`assembled_plan`, `split_axes`, `wall_axes`) and the task requires floor slabs for enclosed spaces. The steps assume wall structure data is already processed (e.g., no need to recalibrate sheets or extrude walls).

**Unresolved Cases:**  
- **Untested Possibility:** Could `trace_rooms` be bypassed if room boundaries are inferred from `wall_network` directly?  
- **Evidence-Ruled-Out Case:** No need to calibrate east/west sheets (`calibrate_east_sheet`, `calibrate_west_sheet`) or stitch fragments (`stitch_sheets`) in this task, as `assembled_plan` was already present in starting_stock.  

**Caveat:** A single trajectory cannot confirm universal dependencies. Alternative paths (e.g., using `extrude_walls` → `cut_openings`) might exist for different configurations.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: **Resolve Door Positions Before Cutting Openings**

**Supported Rules:**  
- To produce `walls_with_openings`, the `cut_openings` tool must be executed **after** `resolve_door_positions` has generated `door_positions`. This sequence was confirmed in trajectory **R14**, where `resolve_door_positions` (step 2) preceded `cut_openings` (step 3), enabling the successful publication of the deliverable.  
- The `wall_solids` input for `cut_openings` was already present in the starting_stock, so no additional steps were required to generate it.  

**Applicability:**  
- This rule applies when `door_positions` are not pre-existing in the inventory and must be derived from the model. The `resolve_door_positions` step is necessary to locate openings in model coordinates before cutting.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `cut_openings` bypass `resolve_door_positions` if `door_positions` are precomputed or derived from another source (e.g., `wall_network` or `room_boundaries`)?  
- **Ruled Out:** The trajectory does not support skipping `resolve_door_positions`, as it was explicitly required to generate `door_positions` for `cut_openings`.  

**Alternative Explanations:**  
- The `trace_rooms` step (step 1) may have been executed to prepare room boundaries for door positioning, but its direct role in `cut_openings` is not confirmed. Other workflows might reorder or omit it.  

**Observations:**  
- Trajectory **R14** confirms the sequence: `resolve_door_positions` → `cut_openings` → `publish`.  
- No irreversibly failed steps were observed in this path.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Floor Slab Construction Dependency

**Observations from Trajectory R15:**  
- The `build_floor_slabs` tool was never invoked, despite the required output `floor_slabs` being explicitly stated in the work order.  
- The trajectory successfully generated `wall_solids` (via `extrude_walls`) and `wall_network` (via `weld_endpoints`), but these were not used to produce `floor_slabs`.  
- The `publish` action failed because `floor_slabs` were not present in the confirmed inventory.  

**Supported Rule:**  
To deliver `floor_slabs`, the `build_floor_slabs` tool must be executed **after** generating `wall_network` or `wall_solids` (as these are prerequisites for defining room boundaries and structural context). The absence of `floor_slabs` in the inventory directly caused the failed publication.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Whether `build_floor_slabs` requires explicit `room_boundaries` (produced by `trace_rooms`) as input. The trajectory did not attempt this step, so its necessity remains unresolved.  
- **Ruled Out:** The failure to publish was not due to missing `wall_solids` or `wall_network` (both were present), but specifically due to the absence of `floor_slabs`.  

**Applicability:**  
This rule applies to work orders targeting `floor_slabs` where `build_floor_slabs` is the only valid producer. Reordering steps to include `build_floor_slabs` before `publish` is critical.  

**Cited Trajectory:**  
- R15: Steps 1–7 confirm prerequisites for `build_floor_slabs` were met, but the tool was unexecuted, leading to publication failure.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Construct Floor Slabs and Cut Wall Openings for Complete Model**

**Supported Rules:**  
- **Floor slabs** must be built after identifying **room boundaries** (via `trace_rooms`) to ensure alignment with enclosed spaces.  
- **Scheduled door openings** require resolving their positions (`resolve_door_positions`) before cutting them into wall solids (`cut_openings`).  
- **Wall solids** (already present in starting_stock) are modified directly for openings, bypassing the need to re-extrude walls.  

**Applicability:**  
This sequence applies when the starting inventory includes `wall_solids`, `room_boundaries`, and `door_positions` (derived from `resolve_door_positions`). The steps ensure all required components (`floor_slabs`, `walls_with_openings`) are present for submission.  

**Unresolved Cases:**  
- Untested: Whether `extrude_walls` could be used instead of relying on pre-existing `wall_solids`.  
- Evidence rules out: Reusing `wall_footprints` or `wall_network` for openings, as `cut_openings` acts directly on `wall_solids`.  

**Cited Trajectory:** R16 (steps 1–5). Observations confirm that `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish` achieves the target with minimal calls.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Wall Opening Workflow

**Supported Rules:**
- To deliver `walls_with_openings`, the sequence **`build_wall_footprints → weld_endpoints → extrude_walls → resolve_door_positions → cut_openings`** is required. This is inferred from the failure in trajectory R17, where `publish` was attempted without completing these steps. The required output `walls_with_openings` depends on `cut_openings`, which necessitates `door_positions` (from `resolve_door_positions`) and `wall_solids` (from `extrude_walls`).

**Applicability:**
- This rule applies when the starting_stock includes `assembled_plan` (via `stitch_sheets`) and `east_metric`/`west_metric` (via calibration). The trajectory R17 demonstrates that omitting `build_wall_footprints` or `resolve_door_positions` prevents fulfillment of the target output.

**Unresolved Cases:**
- Alternative paths to `walls_with_openings` are not ruled out. For example, if `wall_footprints` could be derived from `room_boundaries` (via `trace_rooms`) or `wall_axes` (via `split_intersections`), but this was untested in R17. The evidence does not confirm whether `build_wall_footprints` is strictly necessary or if other tools (e.g., `trace_rooms`) could substitute.

**Cited Trajectory:**
- R17 failed at `publish` due to missing `walls_with_openings`, confirming that intermediate steps like `cut_openings` and its dependencies were unexecuted.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Room Floor Slab Generation from Traced Boundaries

**Supported Rules & Observations:**
- **Observation R18** confirms that `trace_rooms` (producing `room_boundaries`) is a necessary precursor to `build_floor_slabs` when starting from `wall_axes` and `wall_footprints`. The trajectory successfully delivered `floor_slabs` after tracing rooms, indicating that room boundary identification is a required intermediate step for floor slab generation in this instance.
- **Starting_stock** included `wall_axes` and `wall_footprints`, which were used without requiring recalibration or reprocessing. This establishes that these inputs are sufficient for tracing rooms and building slabs when already present in the inventory.

**Applicability:**
- This rule applies when the required deliverable is `floor_slabs` and the inventory contains `wall_axes`, `wall_footprints`, and `room_boundaries`. The sequence `split_intersections → weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs` is valid for this task.

**Unresolved Cases:**
- **Untested Possibility:** Could `build_floor_slabs` bypass `trace_rooms` if `room_boundaries` are derived from alternative sources (e.g., `assembled_plan` or `source_sheets`)? The evidence does not rule this out.
- **Evidence-Ruled-Out Possibility:** Recalibrating wall axes (`calibrate_east_sheet`, `calibrate_west_sheet`) was unnecessary here, as the starting_stock already included valid `wall_axes` and no errors were reported during processing. However, this does not preclude scenarios where recalibration might be required for incomplete or uncalibrated inputs. 

**Alternative Explanations Preserved:**
- The trajectory did not test whether `split_intersections` and `weld_endpoints` could be reordered or omitted if `wall_network` was already present. Other sequences (e.g., `weld_endpoints` first) might also work but were not validated here.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Floor and Wall Assembly Dependency

**Supported Rules:**  
- To deliver the `complete_model` (room floors + walls with door openings), **both** `floor_slabs` and `walls_with_openings` must be present in the confirmed inventory.  
- `walls_with_openings` requires:  
  1. `wall_solids` (from `extrude_walls`)  
  2. `door_positions` (from `resolve_door_positions`)  
  3. `cut_openings` applied to `wall_solids`.  
- `floor_slabs` requires `room_boundaries` (from `trace_rooms`).  

**Applicability:**  
- Trajectory **R19** failed at `publish` because neither `floor_slabs` nor `walls_with_openings` were present. The available outputs included `wall_footprints` (not `wall_solids`) and no door positioning data.  
- The starting stock included `west_metric` but not `room_boundaries` or `door_positions`, which are prerequisites for floors and wall openings.  

**Unresolved Cases:**  
- Whether `trace_rooms` or `resolve_door_positions` could have been inferred from earlier steps (e.g., `assembled_plan` or `wall_network`).  
- Whether `extrude_walls` (to generate `wall_solids`) could have been executed without `wall_footprints` (though `build_wall_footprints` was completed in R19).  

**Evidence-Ruled-Out Possibilities:**  
- Publishing without `floor_slabs` and `walls_with_openings` is invalid (confirmed by R19’s `publication_rejected`).  
- Reusing `wall_footprints` as a substitute for `wall_solids` in `cut_openings` is not supported by the tool definitions.  

**Untested Alternatives:**  
- Could `trace_rooms` have been run earlier to generate `room_boundaries` for `floor_slabs`?  
- Could `resolve_door_positions` have been executed before `cut_openings` to ensure door data was available?  

**Actionable Insight:**  
Prioritize generating `room_boundaries` (via `trace_rooms`) and `door_positions` (via `resolve_door_positions`) before attempting `floor_slabs` or `walls_with_openings`.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rule:**  
To generate `door_positions` for a floor plan, the sequence **weld_endpoints → build_wall_footprints → trace_rooms → resolve_door_positions** is required when starting with `assembled_plan`, `split_axes`, and `wall_axes` in inventory. This sequence establishes wall connectivity, room boundaries, and opening coordinates necessary for resolving door positions.

**Applicability:**  
- **Confirmed** in trajectory R20:  
  - `weld_endpoints` (producing `wall_network`) was required to connect wall segments.  
  - `build_wall_footprints` (producing `wall_footprints`) followed to define wall bases.  
  - `trace_rooms` (producing `room_boundaries`) identified enclosed spaces.  
  - `resolve_door_positions` (producing `door_positions`) finalized the deliverable.  

**Unresolved Cases:**  
- **Untested possibilities:** Whether alternative sequences (e.g., `extrude_walls` or `cut_openings`) could bypass intermediate steps.  
- **Evidence rules out:** Reusing `split_axes` directly without `weld_endpoints` (as `wall_network` is explicitly required for room tracing).  

**Alternative Explanations:**  
- The need for `wall_network` might stem from dependencies in `trace_rooms`, but this trajectory does not test scenarios where `wall_network` is pre-existing.  
- The role of `room_boundaries` in `resolve_door_positions` is inferred but not explicitly documented in tool descriptions.  

**Cited Trajectory:** R20 (steps 1–5).
</trajectory_skill>