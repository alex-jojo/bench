<trajectory_skill id="R01">


### Provisional Skill: Door Position Workflow

**Supported Rule**:  
To deliver `door_positions` for a floor plan, process the `assembled_plan` through the sequence:  
1. `calibrate_mosaic` (produces `metric_mosaic`)  
2. `extract_wall_axes` (produces `wall_axes`)  
3. `split_intersections` (produces `split_axes`)  
4. `weld_endpoints` (produces `wall_network`)  
5. `resolve_door_positions` (produces `door_positions`)  

**Applicability**:  
This sequence was successful in **trajectory R01** where `assembled_plan` was already in starting_stock. The steps infer that calibrating the mosaic first ensures metric consistency before extracting and processing wall axes.  

**Unresolved Cases**:  
- Untested whether `calibrate_east_sheet`/`calibrate_west_sheet` could substitute for `calibrate_mosaic` if source_sheets required individual calibration.  
- No evidence confirms if `split_intersections` is strictly required if wall axes are already non-intersecting.  

**Observations**:  
- `resolve_door_positions` depended on `wall_network` (produced by `weld_endpoints`), confirming the need for a connected wall structure.  
- `metric_mosaic` (from `calibrate_mosaic`) was critical for coordinate alignment, as `door_positions` were accepted after this step.  

**Trajectory ID**: R01 (task success).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: **Room Boundaries Enable Floor Slab Construction**

**Supported Rule:**  
To deliver floor slabs for enclosed rooms, the `trace_rooms` operation must first generate `room_boundaries` (observed in step 7 of trajectory R02). This output is required to trigger `build_floor_slabs` (which produces the target `floor_slabs`). The failure to submit in R02 occurred because `floor_slabs` were never generated, despite completing `trace_rooms`.

**Applicability:**  
- **Required Precondition:** `room_boundaries` must be in the inventory before invoking `build_floor_slabs`.  
- **Observed Dependency:** In R02, `trace_rooms` was executed (producing `room_boundaries`), but `build_floor_slabs` was omitted. This explains the missing `floor_slabs` and the rejected submission.  

**Unresolved Cases:**  
- The trajectory does not confirm whether `build_floor_slabs` requires additional inputs beyond `room_boundaries` (e.g., `wall_solids` or `walls_with_openings`).  
- Alternative paths (e.g., reusing `wall_footprints` instead of `room_boundaries`) are not tested here.  

**Evidence:**  
- Trajectory R02 shows `trace_rooms` succeeded (step 7) but `build_floor_slabs` was never called.  
- The submission failed because `floor_slabs` were absent from the inventory.  

**Actionable Insight:**  
In future tasks, after confirming `room_boundaries` via `trace_rooms`, invoke `build_floor_slabs` to satisfy the deliverable.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: **Extrude Walls Before Cutting Openings**

**Supported Rules:**  
- To produce `walls_with_openings`, **`extrude_walls` must first generate `wall_solids`**, which is a prerequisite for `cut_openings`.  
- The trajectory confirms that `resolve_door_positions` (producing `door_positions`) and `wall_network` are insufficient for submission without `walls_with_openings`.  

**Applicability:**  
- This rule applies when the required output is `walls_with_openings` and the inventory includes `wall_network` and `door_positions` but not `walls_with_openings`.  

**Unresolved Cases:**  
- The evidence does not confirm whether `extrude_walls` depends on prior steps like `weld_endpoints` or `split_intersections`.  
- No observation confirms whether `cut_openings` requires additional inputs beyond `wall_solids` and `door_positions`.  

**Cited Trajectory:**  
- **R03**: Submission failed due to missing `walls_with_openings`, despite having `door_positions` and `wall_network`.  

**Alternative Explanations Preserved:**  
- Untested: Could `extrude_walls` be skipped if `wall_solids` are already present in `starting_stock`?  
- Evidence rules out: `cut_openings` cannot proceed without `wall_solids` (as `walls_with_openings` was not generated in R03).
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: **Verify Complete Model Inventory Before Submission**

**Supported Rules:**  
- **Publishing requires all artifacts in `required_output` (e.g., `complete_model`)**. The trajectory shows that even with `floor_slabs`, `wall_network`, and `door_positions` present, `publish` failed, indicating missing components (likely `walls_with_openings` or `wall_footprints`).  
- **Processing order matters**: `resolve_door_positions` must precede `cut_openings` to ensure openings align with calibrated positions.  

**Applicability:**  
- Use `inspect` to confirm inventory contains `floor_slabs`, `walls_with_openings`, and `room_boundaries` before `publish`.  
- If `wall_solids` or `wall_footprints` are missing, invoke `extrude_walls` or `build_wall_footprints` first.  

**Unresolved Cases:**  
- **Untested possibility**: Whether `metric_mosaic` (already in starting_stock) is required for `complete_model` validation.  
- **Evidence rules out**: The failure to publish after `build_floor_slabs` confirms that floors alone are insufficient; walls with openings are mandatory.  

**Trajectory Evidence:**  
- **R04**: `publish` failed despite `floor_slabs` and `door_positions`, implying `walls_with_openings` (produced by `cut_openings`) was missing.  
- **Starting_stock** included `split_axes` and `wall_axes`, but no `wall_solids` or `wall_footprints`, suggesting prior steps were skipped.  

**Alternative Explanations:**  
- The `complete_model` might require `metric_mosaic` calibration, but this was already in starting_stock.  
- `cut_openings` may depend on `wall_solids` (from `extrude_walls`), which was never executed in this trajectory.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Floor Slab Generation for Enclosed Rooms  
**Rule**: To deliver floor slabs for enclosed rooms, process `weld_endpoints` → `trace_rooms` → `build_floor_slabs` in sequence if starting_stock includes `assembled_plan`, `split_axes`, and `wall_axes`.  

**Observations from R05**:  
- `weld_endpoints` (producing `wall_network`) was required to infer room boundaries via `trace_rooms`.  
- `trace_rooms` output `room_boundaries`, which directly enabled `build_floor_slabs` to generate `floor_slabs`.  
- Submission via `publish` succeeded only after `floor_slabs` was confirmed in inventory.  

**Untested Possibilities**:  
- Whether `extrude_walls` or `build_wall_footprints` could substitute for `weld_endpoints`/`trace_rooms` (evidence does not rule this out).  
- Alternative calibration steps (e.g., `calibrate_east_sheet`/`calibrate_west_sheet`) may be redundant here but are not proven unnecessary.  

**Limitations**:  
- This sequence is validated for this instance but may not generalize to cases requiring wall solids or door positioning (e.g., `resolve_door_positions`/`cut_openings` are untested here).  
- Starting_stock assumptions (e.g., pre-existing `assembled_plan`) may not hold in other scenarios.  

**Applicability**:  
- Use this rule when the target is `floor_slabs` and starting_stock includes plan geometry (`assembled_plan`, `split_axes`).  
- Reorder steps only if dependencies (e.g., `wall_network` → `room_boundaries`) are preserved.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Wall Opening Fabrication Workflow

**Supported Rule**:  
To deliver `walls_with_openings`, process wall axes through the sequence:  
`split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings`  
*(Observed in trajectory R06, steps 1–6)*  

**Applicability**:  
- Requires `wall_axes` in starting_stock (confirmed in R06).  
- Depends on prior calibration of drawing fragments (`assembled_plan` and `metric_mosaic` in starting_stock).  
- Outputs `walls_with_openings` only after resolving door positions (via `resolve_door_positions`) and extruding walls.  

**Unresolved Cases**:  
- **Untested**: Whether `split_intersections` and `weld_endpoints` could be replaced by alternative axis-processing methods (e.g., direct `wall_network` generation).  
- **Evidence Rules Out**: Using `cut_openings` before `extrude_walls` (R06 failed if `wall_solids` were missing).  

**Alternative Explanations**:  
- The sequence might depend on specific input geometries (e.g., `assembled_plan` requiring prior `stitch_sheets`).  
- `resolve_door_positions` may implicitly require `door_positions` data from earlier steps (not explicitly listed in starting_stock).  

**Cited Trajectory**: R06 (successful outcome with `walls_with_openings` confirmed).
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Resolve Door Positions After Wall Footprints

**Supported Rules:**  
- To deliver `door_positions`, **resolve_door_positions** must be executed after `wall_footprints` is available.  
- The sequence `split_intersections → weld_endpoints → build_wall_footprints → resolve_door_positions` is required to generate the required output.  
- **Publication** is only valid when `door_positions` is confirmed in the inventory.  

**Applicability:**  
- This rule applies to tasks requiring door-position data derived from wall footprints.  
- Observed in trajectory **R07**: Attempting to publish without `door_positions` (after steps 1–3) failed, confirming the necessity of `resolve_door_positions`.  

**Unresolved Cases:**  
- No evidence confirms whether `resolve_door_positions` depends on other outputs (e.g., `wall_solids` or `split_axes`).  
- Alternative paths (e.g., reordering `split_intersections` or `weld_endpoints`) remain untested.  

**Cited Evidence:**  
- Trajectory R07: `door_positions` was missing in available_outputs after step 3, causing publication rejection.  
- The starting_stock included `wall_axes` but not `door_positions`, requiring explicit processing.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: **Build Floor Slabs Before Submission**

**Observations from Trajectory R08:**  
- The work order required a `complete_model` (rooms + walls with door openings).  
- All wall-related artifacts (`walls_with_openings`, `wall_solids`, etc.) were generated, but **`floor_slabs`** were never produced.  
- The `publish` step failed despite having `walls_with_openings` in the inventory, implying **`floor_slabs`** are also required for the deliverable.  

**Supported Rule:**  
- To satisfy the `complete_model` target, **both `floor_slabs` and `walls_with_openings`** must be present in the inventory.  
- The `build_floor_slabs` tool must be executed **before submission**, as it is the only producer of `floor_slabs`.  

**Unresolved Cases:**  
- The starting_stock did not include `floor_slabs`, but it is unclear if they were implicitly generated by another step (no evidence of this in the trajectory).  
- Alternative explanations (e.g., `floor_slabs` being part of `assembled_plan`) are not confirmed by the provided tools or observations.  

**Actionable Insight:**  
In future tasks, ensure `build_floor_slabs` is called **after** wall-related steps but **before** `publish` to avoid rejection. This trajectory does not rule out other dependencies but confirms the necessity of `floor_slabs` for the deliverable.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules & Applicability**  
- **Sequence Dependency**: In this instance, `resolve_door_positions` (door_positions) was executed before `cut_openings` (walls_with_openings), implying door positioning is a prerequisite for modifying wall solids. This aligns with the observed workflow where door data is needed to cut openings.  
- **Final Assembly Order**: `build_floor_slabs` (floor_slabs) was performed after `trace_rooms` (room_boundaries), suggesting room boundary identification precedes floor slab creation. This may ensure spatial accuracy in floor placement.  
- **Submission Readiness**: `publish` was triggered only after `floor_slabs` and `walls_with_openings` were confirmed in the inventory, confirming these are required for the `complete_model` deliverable.  

**Unresolved Cases & Alternatives**  
- **Order Flexibility**: The trajectory does not rule out alternative sequences (e.g., `trace_rooms` before `resolve_door_positions`), as long as dependencies like `wall_solids` (from `extrude_walls`) and `door_positions` are met.  
- **Unused Starting Stock**: `assembled_plan`, `metric_mosaic`, and `split_axes` were present in starting_stock but unused in this path. Their relevance to the deliverable remains untested.  

**Cited Trajectory**  
- **ID**: R09  
- **Observations**: `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish` with all required outputs confirmed.  

**Note**: This skill reflects observed dependencies in R09. Other trajectories may reveal additional constraints or optimizations.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Wall Opening Preparation Workflow

**Supported Rule:**  
To produce `walls_with_openings`, the required sequence is:  
1. **`extrude_walls`** (to generate `wall_solids`)  
2. **`resolve_door_positions`** (to define `door_positions`)  
3. **`cut_openings`** (using `wall_solids` and `door_positions` to produce `walls_with_openings`).  

**Applicability:**  
- Observed failure in trajectory **R10** occurred when attempting to `publish` without completing `cut_openings`.  
- The trajectory included `split_axes` and `calibrate_mosaic` (for plan calibration), but **no wall construction steps** (`extrude_walls`, `build_wall_footprints`) were executed.  
- `walls_with_openings` depends on `wall_solids` (from `extrude_walls`), which was never produced in R10.  

**Unresolved Cases:**  
- **Untested possibility:** Could `build_wall_footprints` precede `extrude_walls`? (Not ruled out by evidence.)  
- **Evidence rules out:** Skipping `extrude_walls` or `cut_openings` when `walls_with_openings` is required.  

**Alternative Explanations:**  
- The `stitch_sheets` → `calibrate_mosaic` workflow may be optional for wall modeling, depending on whether the assembled plan is needed for `resolve_door_positions`.  
- Trajectory R10’s failure highlights that **publication requires explicit completion of all steps in the wall-opening pipeline**, not just plan calibration.  

**Cited Trajectory:** R10 (publication rejected due to missing `walls_with_openings`).
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Floor Slab Fabrication Workflow

**Supported Rule**:  
To deliver `floor_slabs` for enclosed rooms, process wall axes (`extract_wall_axes` → `split_intersections` → `weld_endpoints`) to form a `wall_network`, then trace rooms (`trace_rooms`) to derive `room_boundaries`, and finally execute `build_floor_slabs`. This sequence is confirmed by trajectory **R11**, where these steps succeeded with `floor_slabs` in the inventory before `publish`.

**Applicability**:  
- **Prerequisites**: `assembled_plan` and `metric_mosaic` must be present in `starting_stock` (as in R11).  
- **Dependencies**: `wall_network` and `room_boundaries` are required inputs for `build_floor_slabs`.  
- **Ordering**: While independent operations may be reordered, wall-axis processing (`extract_wall_axes`, `split_intersections`, `weld_endpoints`) must precede room tracing and slab construction.

**Unresolved Cases**:  
- **Untested Alternatives**: Could `trace_rooms` be executed before `weld_endpoints`? The evidence does not rule this out, though R11’s success relied on the current sequence.  
- **Resource Constraints**: The impact of `work_units` depletion on intermediate steps (e.g., if `weld_endpoints` failed due to insufficient work units) remains untested here.  

**Evidence Rules Out**:  
- Direct construction of `floor_slabs` without prior `wall_network` or `room_boundaries` (as these were explicitly generated before slab building in R11).  
- Reuse of incomplete or uncalibrated outputs (e.g., `source_sheets` alone cannot replace `assembled_plan` for room tracing).  

**Trajectory Reference**:  
- **R11** confirms the workflow’s validity but does not establish it as universally applicable (e.g., other instances may require `calibrate_east_sheet`/`calibrate_west_sheet` if fragments are uncalibrated).
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Floor-Plan Assembly Workflow

**Supported Rules**  
1. **Wall Assembly Sequence**:  
   - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` is required to generate `walls_with_openings`.  
   - *Observation*: Trajectory R12 successfully used this sequence (Steps 1–4) to produce walls_with_openings, which was critical for the deliverable.  

2. **Floor Slab Dependency**:  
   - `trace_rooms` must precede `build_floor_slabs` to define room boundaries.  
   - *Observation*: Step 5 (`trace_rooms`) generated `room_boundaries`, which was prerequisite for Step 6 (`build_floor_slabs`).  

3. **Submission Triggers**:  
   - `publish` is valid only when `floor_slabs` and `walls_with_openings` are confirmed (along with other intermediate outputs).  
   - *Observation*: Step 7 (`publish`) succeeded after all required artifacts (including floor_slabs and walls_with_openings) were in the inventory.  

**Applicability**  
- This workflow applies to instances where the starting_stock includes `wall_network` and `split_axes` (as in R12).  
- Assumes no need to recalibrate fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or stitch sheets (`stitch_sheets`), as these were already present in starting_stock.  

**Unresolved Cases**  
- **Untested Possibilities**:  
  - Could `extrude_walls` be skipped if `wall_solids` were already in starting_stock?  
  - Might `resolve_door_positions` be reordered relative to `cut_openings`?  
- **Ruled Out by Evidence**:  
  - Repeating operations (e.g., re-running `build_wall_footprints`) is invalid, as confirmed by the "single-use processing" rule.  
  - Directly publishing without `floor_slabs` or `walls_with_openings` would fail (per R12’s terminal outcome).  

**Citations**  
- Trajectory R12 Steps 1–7, observations confirming sequential processing and submission validity.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Door Position Calibration Dependency

**Rule Supported by Observations (Trajectory R13):**  
To generate the `door_positions` output required for the "Door-position table" deliverable, the `resolve_door_positions` tool must be executed after wall solids are extruded. This step was omitted in the failed trajectory, leading to publication rejection despite completing `extrude_walls`.

**Applicability:**  
- **Required Preconditions:**  
  - `wall_solids` (produced by `extrude_walls`) must be available.  
  - `resolve_door_positions` must be called explicitly to produce `door_positions`.  

**Unresolved Cases:**  
- No evidence confirms whether `resolve_door_positions` depends on other artifacts (e.g., `split_axes` or `metric_mosaic`).  
- Alternative paths (e.g., reusing `door_positions` from prior steps) are untested but ruled out by the absence of such outputs in `starting_stock`.  

**Key Inference:**  
The failure to call `resolve_door_positions` directly caused the missing `door_positions` artifact, demonstrating its necessity. However, this single example does not confirm whether other tools or inputs might indirectly enable this output.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Wall Model Construction with Openings

**Supported Rule:**  
To deliver `walls_with_openings`, **extrude walls** after building footprints, then **resolve door positions** to define openings, followed by **cutting openings**. Reuse pre-existing `assembled_plan`, `wall_network`, and `split_axes` from starting_stock. Confirm inventory includes `wall_solids` and `door_positions` before finalizing with `cut_openings`.

**Applicability:**  
- **Required Order:**  
  `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`  
  (Trajectory R14, steps 1–5).  
- **Preconditions:**  
  Starting_stock must include `assembled_plan`, `wall_network`, and `split_axes` (as in R14).  

**Unresolved Cases:**  
- **Untested Possibilities:**  
  Could `resolve_door_positions` be deferred until after `extrude_walls`? (Not tested here; R14 resolved positions before extrusion).  
  Might `stitch_sheets` or `calibrate_mosaic` be required if `assembled_plan` were missing? (Not applicable here).  

**Evidence-Ruled-Out Scenarios:**  
- Repeating operations (e.g., rerunning `build_wall_footprints` after completion) voids the candidate (per common_instructions).  
- Submitting before `walls_with_openings` is confirmed in inventory (R14 only published after step 4).  

**Alternative Explanations:**  
Other sequences (e.g., using `trace_rooms` first) might work if starting_stock differs, but this trajectory confirms the above workflow.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Build Floor Slabs for Enclosed Rooms  
**Supported Rule**: To deliver floor slabs for enclosed rooms, the `build_floor_slabs` tool must be executed after wall and room boundary processing is complete.  

**Applicability**:  
- Observed in trajectory **R15**: The work order failed at submission because `floor_slabs` (the required output) was never generated. The steps completed included wall extrusion (`wall_solids`), door positioning (`door_positions`), and cutting openings (`walls_with_openings`), but `build_floor_slabs` was not invoked.  
- The starting inventory included `assembled_plan`, `wall_network`, and `room_boundaries` (implied by `starting_stock`), which are prerequisites for identifying room boundaries needed to build slabs.  

**Untested Possibility**:  
- Whether `build_floor_slabs` requires additional inputs (e.g., `room_boundaries`) not explicitly listed in the starting stock.  

**Evidence-Ruled-Out Cases**:  
- The failure to submit (`publication_rejected`) confirms that `floor_slabs` was missing from the inventory, ruling out the possibility that the deliverable could be completed without executing `build_floor_slabs`.  

**Alternative Explanations**:  
- The trajectory does not confirm whether `room_boundaries` were explicitly generated or reused from prior steps. If `trace_rooms` was omitted, this could also block `build_floor_slabs`, but this remains unresolved.  

**Actionable Insight**:  
In future tasks, prioritize `build_floor_slabs` after confirming `room_boundaries` and `wall_solids` are present.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Generate Floor Slabs and Walls with Openings for Complete Model Delivery**

#### Supported Rules:
- **Required Outputs for Publication**: The trajectory shows that `walls_with_openings` (produced by `cut_openings`) and `floor_slabs` (produced by `build_floor_slabs`) are necessary for the `complete_model` deliverable. The failed `publish` step (observation: `publication_rejected`) indicates that `floor_slabs` were missing from the inventory, despite `walls_with_openings` being present.
- **Order of Operations**: The steps `split_intersections`, `weld_endpoints`, `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings` were executed in sequence, but `build_floor_slabs` was never invoked. This suggests that floor slab generation is an independent but required step not addressed in the trajectory.

#### Applicability:
- **Mandatory Processing**: To satisfy the `complete_model` target, both `floor_slabs` and `walls_with_openings` must be in the confirmed inventory. The evidence rules out the possibility of omitting `build_floor_slabs` (as it was not in starting_stock or generated in the trajectory).
- **Untested Possibility**: Whether `floor_slabs` can be derived from `room_boundaries` (produced by `trace_rooms`) or other intermediate outputs remains untested in this instance.

#### Unresolved Cases:
- **Alternative Paths**: The trajectory does not confirm if `floor_slabs` could be generated via a different workflow (e.g., using `room_boundaries` directly). This requires further testing.
- **Resource Constraints**: The trajectory used 12/12 work units, leaving zero for additional steps. However, the failure to include `floor_slabs` suggests that resource allocation or prioritization may have been suboptimal.

#### Cited Trajectory:
- **ID**: R16  
- **Observation**: `publish` failed with `publication_rejected` despite `walls_with_openings` being present, confirming `floor_slabs` were missing.  
- **Inventory at Failure**: `available_outputs` included `walls_with_openings` but not `floor_slabs`.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rule:**  
To deliver a complete floor-plan model with rooms, walls, and door openings, perform the following sequence:  
1. **Build wall footprints** (`build_wall_footprints`) to establish foundational wall geometry.  
2. **Extrude walls** (`extrude_walls`) to create full-height wall solids.  
3. **Cut scheduled openings** (`cut_openings`) using prelocated door positions (`door_positions`).  
4. **Trace enclosed rooms** (`trace_rooms`) to define room boundaries.  
5. **Construct floor slabs** (`build_floor_slabs`) based on room boundaries.  
6. **Publish** the final model once all required artifacts (`walls_with_openings`, `floor_slabs`, `room_boundaries`) are confirmed in inventory.  

**Applicability:**  
This sequence was successful in trajectory **R17**, where starting_stock included `assembled_plan`, `door_positions`, and `wall_network`. Each step relied on prior outputs (e.g., `cut_openings` required `wall_solids` from `extrude_walls`).  

**Unresolved Cases:**  
- **Untested possibilities:** Could `trace_rooms` precede `cut_openings` if door positions are already resolved? Not ruled out here.  
- **Evidence-based exclusions:** Repeating prior steps (e.g., rerunning `extrude_walls`) would void the candidate, as confirmed by the irreversible failure rule.  

**Alternative Explanations:**  
The success of this sequence might depend on specific input configurations (e.g., prealigned `door_positions` and `wall_network`). Other trajectories may require different dependencies (e.g., calibrating fragments via `stitch_sheets` or `calibrate_east_sheet`).  

**Cited Trajectory:** R17 (task success).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Wall Model Construction Sequence

**Supported Rule:**  
To deliver walls with scheduled openings cut (`walls_with_openings`), the sequence **`build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`** is effective when starting from an inventory containing `wall_network`, `split_axes`, and `assembled_plan` (as in trajectory R18). This sequence produces the required output in 4 processing steps and 1 submission call.

**Applicability:**  
- **Confirmed prerequisites:** `wall_network` (from starting_stock) enables `extrude_walls`; `assembled_plan` (from starting_stock) supports `resolve_door_positions`.  
- **Order dependency:** `resolve_door_positions` must occur after `extrude_walls` to position openings in the solid wall geometry.  

**Unresolved Cases:**  
- **Untested possibilities:** Could `resolve_door_positions` precede `extrude_walls` if door coordinates are precomputed? The evidence does not rule this out.  
- **Alternative paths:** The trajectory did not test whether `cut_openings` could be bypassed via direct modification of `wall_solids`.  

**Instance-Specific Context:**  
Trajectory R18 succeeded with the above sequence, but a single example cannot establish universal rules. Reordering steps (e.g., `stitch_sheets` or `trace_rooms`) or varying starting_stock may alter requirements.  

**Cited Evidence:**  
- Trajectory R18 steps 1–4 (actions: `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, `cut_openings`) produced `walls_with_openings` with no voided candidates.  
- Starting_stock included `wall_network` and `split_axes`, which are not explicitly required by the tools but were available for prior processing.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Cut Openings in Wall Solids After Extrusion**

**Supported Rule:**  
To produce `walls_with_openings`, the `cut_openings` tool must be executed **after** `extrude_walls` has generated `wall_solids`. This is confirmed by the trajectory's failure to submit: the required output `walls_with_openings` was never produced, as `cut_openings` was not called despite `wall_solids` being available (observed in step 1 of trajectory R19).

**Applicability:**  
- **Required for deliverable:** `cut_openings` is the only tool producing `walls_with_openings`, which is explicitly required by the work order.  
- **Dependency:** `extrude_walls` must precede `cut_openings` (as `wall_solids` is input for `cut_openings`).  

**Unresolved Cases:**  
- The trajectory did not test whether `resolve_door_positions` or `trace_rooms` are required prior to `cut_openings`. These steps might be optional or context-dependent.  
- No evidence rules out the possibility that `cut_openings` could fail due to missing inputs (e.g., `door_positions` or `room_boundaries`).  

**Alternative Explanations Preserved:**  
- The failure to submit might also stem from missing calibration steps (e.g., `calibrate_east_sheet`/`calibrate_west_sheet`) if the `assembled_plan` or `metric_mosaic` were invalid. However, the starting_stock already included these outputs, so this remains untested.  

**Cited Evidence:**  
- Trajectory R19: `extrude_walls` succeeded (step 1), but `cut_openings` was never invoked, leaving `walls_with_openings` absent when `publish` was attempted (step 4).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor-Plan Model Completion

**Established Rules from Observations (Trajectory R20):**  
1. **Sequence Dependency**:  
   - `build_floor_slabs` must precede `build_wall_footprints` and `extrude_walls` to ensure foundational elements are in place before wall construction.  
   - `resolve_door_positions` must occur before `cut_openings` to define openings in model coordinates.  

2. **Required Artifacts for Submission**:  
   - The deliverable `complete_model` requires:  
     - `floor_slabs` (produced by `build_floor_slabs`).  
     - `walls_with_openings` (produced by `cut_openings`).  
   - All intermediate outputs (e.g., `wall_solids`, `door_positions`) must be confirmed in inventory before calling `publish`.  

3. **Irreversible Processing**:  
   - Repeating any step (e.g., re-running `build_floor_slabs`) voids the candidate.  
   - Steps like `extrude_walls` and `cut_openings` consume work units and cannot be skipped.  

**Untested Possibilities**:  
- Could `resolve_door_positions` be deferred until after `extrude_walls`? (Not ruled out, but trajectory R20 resolved positions before extrusion.)  
- Might `stitch_sheets` or `calibrate_mosaic` be required for `assembled_plan`? (Starting stock included `assembled_plan`, so untested.)  

**Evidence-Ruled-Out Cases**:  
- Repeating `build_wall_footprints` after `extrude_walls` would void the candidate (per trajectory R20’s irreversible failure rule).  
- Submitting before `walls_with_openings` is confirmed would fail (trajectory R20 only called `publish` after all required outputs were present).  

**Alternative Explanations Preserved**:  
- The order of `split_intersections` and `weld_endpoints` might vary if `wall_network` were not pre-existing in starting stock.  
- `calibrate_east_sheet`/`calibrate_west_sheet` may be optional if `metric_mosaic` is already validated.  

This skill applies to instance `FP02` and similar floor-plan tasks requiring slab/wall construction with openings. Further testing is needed to confirm generalizability.
</trajectory_skill>