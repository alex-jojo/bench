<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rule:**  
To resolve door positions in model coordinates (`door_positions`), the following sequence is required:  
1. Calibrate the west sheet (`calibrate_west_sheet`) to produce `west_metric`.  
2. Stitch sheets (`stitch_sheets`) to assemble `assembled_plan`.  
3. Extract wall axes (`extract_wall_axes`) to generate `wall_axes`.  
4. Split intersections (`split_intersections`) to create `split_axes`.  
5. Weld endpoints (`weld_endpoints`) to form `wall_network`.  
6. Resolve door positions (`resolve_door_positions`) using the processed geometry.  

**Applicability:**  
This workflow is confirmed by trajectory **R01**, where all steps were executed in this order, leading to successful publication of `door_positions`. The starting stock included `east_metric` and `source_sheets`, but calibration of the west sheet was explicitly required to proceed.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `calibrate_east_sheet` be omitted if `east_metric` is already in starting stock? The evidence does not confirm this.  
- **Evidence-Ruled-Out Possibility:** Skipping `stitch_sheets` or `weld_endpoints` would leave incomplete geometry, which the trajectory rules out as valid paths (observed failure risk in missing intermediate outputs).  

**Alternative Explanations Preserved:**  
- Reordering `split_intersections` and `weld_endpoints` might be possible if wall network topology is independent of axis splitting.  
- Direct use of `assembled_plan` without `wall_network` for door positioning is untested.  

**Cited Trajectory:** R01 (successful outcome).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Floor Slab Construction from Room Boundaries

**Observations from Trajectory R02**  
- The `build_floor_slabs` tool was successfully executed **after** `trace_rooms` produced `room_boundaries`.  
- The presence of `room_boundaries` in the inventory (confirmed via `inspect` or prior steps) was a necessary precondition for triggering `build_floor_slabs`.  
- No alternative paths to `floor_slabs` were tested in this instance; the trajectory explicitly used `trace_rooms` → `build_floor_slabs`.  

**Supported Rule**  
When `room_boundaries` are confirmed in the inventory, `build_floor_slabs` can be executed to produce the required `floor_slabs` deliverable.  

**Untested Possibilities**  
- Could `floor_slabs` be generated directly from `wall_network` or `assembled_plan` without `trace_rooms`? (Not ruled out by this evidence.)  
- Might `room_boundaries` be inferred from `split_axes` or `wall_network` without explicit `trace_rooms` processing? (Unconfirmed.)  

**Evidence-Ruled-Out Cases**  
- Repeating `build_floor_slabs` after submission would void the candidate (per rules).  
- Attempting `publish` before `floor_slabs` was in inventory would fail (observed in R02: `publish` was only valid after `floor_slabs` was confirmed).  

**Applicability**  
This rule applies to tasks requiring `floor_slabs` as a deliverable, assuming `room_boundaries` are derivable via `trace_rooms` or equivalent methods. Alternative workflows (e.g., using `wall_footprints` instead of `trace_rooms`) remain untested.  

**Cited Trajectory**  
- R02: Steps 6–8 (key sequence: `trace_rooms` → `build_floor_slabs` → `publish`).
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Build Floor Slabs Before Final Publication

**Observations:**  
In trajectory **R03**, the steps `weld_endpoints`, `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings` were executed successfully, producing `walls_with_openings` and other intermediate outputs. However, the final `publish` step failed, indicating the deliverable `complete_model` was incomplete. The starting_stock did **not** include `floor_slabs`, and no action was taken to generate them. The required output `complete_model` likely demands both **floor slabs** and **walls with openings**.

**Supported Rule:**  
The deliverable `complete_model` requires **both** floor slabs and walls with scheduled openings. The absence of `floor_slabs` in the final inventory (confirmed by the rejected `publish` step) rules out the possibility that floor slabs were already present or unnecessary. Thus, **`build_floor_slabs` must be executed** before submission to satisfy the task.

**Untested Possibility vs. Evidence-Ruled-Out Cases:**  
- **Untested:** Whether `floor_slabs` could be derived from `assembled_plan` or other starting_stock items (e.g., `source_sheets`).  
- **Ruled Out:** The assumption that walls alone suffice for `complete_model` (since the task failed despite walls_with_openings being present).  

**Applicability:**  
This rule applies when the target deliverable explicitly requires floor slabs (as in this instance). If future tasks omit this requirement, `build_floor_slabs` may be unnecessary.  

**Unresolved Cases:**  
- Whether `floor_slabs` could be generated via an alternative path (e.g., from `room_boundaries` or `wall_footprints`).  
- Whether the failure to publish was due to other missing artifacts (e.g., calibration metrics).  

**Cited Trajectory:** R03 (failed publication due to missing `floor_slabs`).
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: **Extrude Walls Then Cut Openings for Final Output**

**Supported Rules:**  
- To produce `walls_with_openings`, the required sequence is:  
  `extrude_walls` (to generate `wall_solids`) → `cut_openings` (to produce `walls_with_openings`).  
- `resolve_door_positions` and `trace_rooms` are preparatory but not directly linked to the final output.  
- `build_floor_slabs` does not contribute to `walls_with_openings` (observed in **R04** step 3: publication failed despite `floor_slabs`).  

**Applicability:**  
- This rule applies when the deliverable is `walls_with_openings` and `wall_footprints` are present (as in **R04**).  
- `extrude_walls` must precede `cut_openings`; skipping it voids the candidate (as seen in **R04**).  

**Unresolved Cases:**  
- No evidence confirms whether `weld_endpoints` or `split_intersections` are required for `extrude_walls`.  
- Alternative paths (e.g., using `wall_network` directly) remain untested.  

**Observations from R04:**  
- Attempting to publish without `walls_with_openings` failed (step 4).  
- `floor_slabs` (produced in step 3) are irrelevant to the required output.  
- The evidence **rules out** `build_floor_slabs` as part of the critical path for `walls_with_openings`.  

**Untested Possibility:**  
- Whether `extrude_walls` requires prior processing like `weld_endpoints` (not in starting_stock for **R04**).
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Opening Preparation Workflow

**Supported Rules:**  
- To produce `walls_with_openings`, the sequence **`extrude_walls` → `resolve_door_positions` → `cut_openings`** is effective when starting from `wall_footprints` (already built) and `assembled_plan` (in starting_stock).  
- `cut_openings` requires both `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
- Pre-existing outputs in `starting_stock` (e.g., `assembled_plan`, `split_axes`, `wall_network`) bypass earlier calibration/stitching steps.  

**Applicability:**  
- This workflow applies when `wall_footprints` and `assembled_plan` are available, and the target is `walls_with_openings`.  
- No need to rebuild `wall_footprints` or recalibrate fragments (e.g., `calibrate_east_sheet`) if they are already in starting_stock.  

**Unresolved Cases:**  
- **Untested possibility:** Could `resolve_door_positions` be deferred until after `cut_openings`? (Not ruled out by this trajectory.)  
- **Ruled out:** Reusing `wall_footprints` without `extrude_walls` would fail, as `cut_openings` requires `wall_solids`.  

**Evidence:**  
- Trajectory R05 successfully used this sequence (Steps 2–4).  
- `starting_stock` included `assembled_plan` and `wall_network`, avoiding redundant operations.  

**Alternative Explanations:**  
- Other paths (e.g., recalibrating fragments or re-extracting axes) might work but were not tested here.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Trace Rooms Before Building Floor Slabs**

**Supported Rules:**
- To produce `floor_slabs`, the `trace_rooms` tool must first generate `room_boundaries` (observed in trajectory R06, where `floor_slabs` were never built despite completing `extract_wall_axes`).
- `trace_rooms` is required to infer room boundaries, which are prerequisites for `build_floor_slabs` (tool dependency implied by output requirements).

**Applicability:**
- This rule applies when the target deliverable is `floor_slabs` and `room_boundaries` are not present in the inventory. The trajectory R06 failed because `trace_rooms` was never executed, leaving `room_boundaries` missing.

**Unresolved Cases:**
- Alternative pathways to `room_boundaries` (e.g., via `split_intersections` or `weld_endpoints`) are untested in this instance. The evidence does not rule out such possibilities, though `trace_rooms` is the only explicitly listed tool producing `room_boundaries`.

**Observations:**
- Trajectory R06 attempted `publish` without `floor_slabs`, which was rejected (observation: `publication_rejected`). This confirms that `floor_slabs` are required for submission but were never generated due to missing `room_boundaries`.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Resolve Door Positions for Scheduled Openings

**Supported Rules:**  
- To produce `door_positions`, the `resolve_door_positions` tool **must be executed** after wall axes or assembled plan data is available.  
- The trajectory confirms that skipping `resolve_door_positions` (as in **R07**) prevents fulfillment of the `door_positions` target, even with `split_axes` and `assembled_plan` in inventory.  

**Applicability:**  
- Required when the deliverable is `door_positions` and `resolve_door_positions` is not in `starting_stock`.  
- Depends on prior completion of `stitch_sheets` (for `assembled_plan`) and `split_intersections` (for `split_axes`).  

**Unresolved Cases:**  
- Untested: Whether `resolve_door_positions` requires `wall_solids` or `door_positions` from another source.  
- Evidence rules out: Using `publish` before `resolve_door_positions` (as in **R07**, where publication failed despite `split_axes`).  

**Alternative Explanations:**  
- The failure in **R07** could also stem from missing inputs to `resolve_door_positions`, but the trajectory does not confirm this.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: **Wall Processing Required for Complete Model**

**Observations from Trajectory R08:**  
- The trajectory successfully completed steps to assemble the plan (`stitch_sheets`), extract and process wall axes (`extract_wall_axes`, `split_intersections`, `weld_endpoints`), resolve door positions (`resolve_door_positions`), trace rooms (`trace_rooms`), and build floor slabs (`build_floor_slabs`).  
- However, the `publish` step failed with a `publication_rejected` status, indicating the required `complete_model` was not fully realized.  

**Supported Rules:**  
1. **Floor slabs alone are insufficient** for the `complete_model` deliverable. The inventory after step 7 included `floor_slabs`, but the submission failed, implying additional wall-related artifacts (e.g., `walls_with_openings`) were missing.  
2. **Wall processing steps** (`extrude_walls`, `cut_openings`) were not executed in this trajectory. These steps are logically required to generate `walls_with_openings`, which likely constitute the "walls with scheduled door openings" specified in the task target.  

**Untested Possibility vs. Evidence-Ruled-Out Cases:**  
- **Untested:** Whether `extrude_walls` and `cut_openings` could be reordered or omitted if door positions are already resolved.  
- **Ruled Out:** The assumption that `floor_slabs` alone satisfy the `complete_model` requirement. The failure to publish after building floors confirms this.  

**Applicability:**  
This skill applies to tasks requiring both floor and wall elements. Future trajectories must ensure wall solids are extruded, openings are cut, and these outputs are included in the inventory before submission.  

**Cited Trajectory:**  
- R08: Failed submission after `build_floor_slabs` but missing `walls_with_openings`.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Assembly Workflow

**Supported Rules**  
- **Walls → Openings → Rooms → Floors**: To deliver `complete_model`, first build wall footprints (`build_wall_footprints`), extrude walls (`extrude_walls`), resolve door positions (`resolve_door_positions`), and cut openings (`cut_openings`) to produce `walls_with_openings`. Then trace rooms (`trace_rooms`) to define boundaries, followed by building floor slabs (`build_floor_slabs`). This sequence ensures structural integrity and spatial coherence.  
- **Inventory Dependency**: All operations reuse existing `starting_stock` artifacts (e.g., `assembled_plan`, `wall_network`) and only execute missing steps. For example, `split_axes` and `wall_axes` were already present, so no recalibration was needed.  

**Applicability**  
- This workflow applies when the target is `complete_model` and the starting stock includes `assembled_plan`, `wall_network`, and calibrated fragments (`east_metric`, `west_metric`).  
- Trajectory **R09** confirms success with this sequence, using 7 calls and 6 work units.  

**Unresolved Cases**  
- **Untested Possibility**: Could `trace_rooms` be deferred until after `cut_openings`? The evidence does not rule this out, as room boundaries might still be inferable post-cutting.  
- **Alternative Paths**: If `stitch_sheets` or `calibrate_mosaic` were required, they would need to be tested separately. The current trajectory assumes `assembled_plan` is already validated.  

**Observations from R09**  
- All steps completed without voiding the candidate.  
- Final inventory included `walls_with_openings` and `floor_slabs`, satisfying the `complete_model` target.  
- No conflicts arose from reusing `starting_stock` artifacts.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Model Completion

**Supported Rules**  
1. **Sequence Dependency**: To deliver `complete_model`, the steps `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish` are effective when starting from the provided `starting_stock` (which includes `assembled_plan`, `wall_network`, and calibrated metrics).  
2. **Inventory Reuse**: Outputs in `starting_stock` (e.g., `wall_footprints`, `split_axes`) are reused implicitly, avoiding redundant processing.  
3. **Submission Condition**: `publish` succeeds only when all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are confirmed in inventory.  

**Applicability**  
- This sequence applies to instances where the starting_stock includes pre-calibrated fragments (`assembled_plan`, `east_metric`, `west_metric`) and wall network data.  
- The order ensures dependencies (e.g., `cut_openings` requires `door_positions`, which depends on `resolve_door_positions`).  

**Unresolved Cases**  
- **Untested Possibilities**: Alternative sequences (e.g., `trace_rooms` before `cut_openings`) or methods (e.g., using `stitch_sheets` to regenerate `assembled_plan`) are not ruled out but untested here.  
- **Evidence-Ruled-Out**: Repeating steps (e.g., re-running `extrude_walls`) or submitting before `floor_slabs` and `walls_with_openings` are confirmed would void the candidate.  

**Observations**  
- Trajectory **R10** confirms that the sequence completes the target deliverable with 6 calls and 7 work units.  
- The `starting_stock` already included `wall_network` and `split_axes`, bypassing earlier steps like `weld_endpoints` or `extract_wall_axes`.  

**Alternative Explanations**  
- If `assembled_plan` were missing, `stitch_sheets` might be required before `calibrate_mosaic`.  
- `trace_rooms` might be optional if `room_boundaries` are already in `starting_stock`.  

---  
This skill is provisional and context-specific to the instance rules inferred from **R10**.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Assembling Wall Models with Scheduled Openings

**Supported Rules:**
- **Publishing requires full wall model completion**: The attempt to `publish` in trajectory R11 failed because the required output `walls_with_openings` was not yet available. This establishes that publication is contingent on completing all processing steps necessary to generate the target deliverable, including wall construction and openings.
- **Calibration and stitching are prerequisites for plan assembly**: The successful execution of `calibrate_east_sheet`, `calibrate_west_sheet`, and `stitch_sheets` produced `assembled_plan`, confirming these steps are required to align drawing fragments before further processing.

**Applicability:**
- To deliver `walls_with_openings`, the sequence must include:  
  1. `build_wall_footprints` (to create wall footprints),  
  2. `extrude_walls` (to generate wall solids),  
  3. `resolve_door_positions` (to locate openings),  
  4. `cut_openings` (to finalize walls_with_openings).  
  These steps were unexecuted in R11, leading to publication failure.

**Unresolved Cases:**
- **Alternative paths**: The trajectory does not test whether `trace_rooms` or `extract_wall_axes` might be required for wall footprint generation. These could be dependencies not ruled out by the evidence.  
- **Resource constraints**: The example does not clarify if insufficient work units or calls could block completion of the full sequence, though the initial resource allocation (12 work units) suggests capacity was available.

**Observations from R11:**
- `publish` failed at step 4 because `walls_with_openings` was missing from `available_outputs`.  
- `assembled_plan` was confirmed, but no subsequent steps toward wall construction were taken.  
- The evidence rules out premature publication but does not confirm the full sequence of wall-building steps as required.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Floor Slab Fabrication Workflow

**Supported Rule**:  
To deliver floor slabs for enclosed rooms, first assemble the plan by stitching fragments (`stitch_sheets`), process wall geometry (extract axes → split intersections → weld endpoints), trace room boundaries (`trace_rooms`), then build slabs (`build_floor_slabs`). This sequence ensures room boundaries are defined before slab generation.

**Applicability**:  
- **Required Inputs**: Starting stock must include `east_metric`, `west_metric`, and `source_sheets` (as in trajectory R12).  
- **Dependencies**: `trace_rooms` requires `split_axes` and `wall_network` (produced by prior steps).  
- **Submission**: `publish` is valid only after `floor_slabs` is in inventory.  

**Unresolved Cases**:  
- **Untested Alternatives**: Calibration of the assembled plan (`calibrate_mosaic`) or individual fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) was not required here, but their necessity in other cases remains untested.  
- **Alternative Paths**: The trajectory did not test whether `trace_rooms` could bypass `split_intersections` or `weld_endpoints` if wall geometry were preprocessed differently.  

**Evidence**:  
- Trajectory R12 successfully produced `floor_slabs` after `trace_rooms` (step 5 → step 6).  
- Reuse of `assembled_plan` (from `stitch_sheets`) and `wall_network` (from `weld_endpoints`) implies these are prerequisites for room boundary detection.  

**Limitations**:  
This rule applies to this instance’s configuration. Other cases (e.g., missing metrics, unaligned fragments) may require calibration steps or different tool ordering.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Resolve Door Positions for Scheduled Openings

**Supported Rule**:  
To deliver door positions in model coordinates (`door_positions`), the `resolve_door_positions` tool must be executed **after** establishing a wall network (`wall_network`). This step is required to locate scheduled openings in model coordinates, as demonstrated by the failure in trajectory `R13` where `publish` was rejected due to missing `door_positions`.

**Applicability**:  
- **Observations**: In trajectory `R13`, the steps `extract_wall_axes`, `split_intersections`, `weld_endpoints`, and `build_wall_footprints` were completed, producing `wall_network` (step 3). However, `resolve_door_positions` was never invoked, and `door_positions` were absent from `available_outputs` when `publish` was called (step 5).  
- **Evidence Rules Out**: The existing workflow (axes extraction, splitting, welding, and footprint building) does not generate `door_positions`. The publication failure confirms that `resolve_door_positions` is a missing dependency for the deliverable.  
- **Untested Possibility**: Alternative workflows (e.g., calibrating fragments or extruding walls) may not contribute to `door_positions` but were not explored in this instance.

**Unresolved Cases**:  
A single trajectory cannot confirm whether `resolve_door_positions` always depends on `wall_network` or if other prerequisites (e.g., `wall_solids`, `room_boundaries`) might also be valid. Future tasks should verify if `resolve_door_positions` requires `wall_network` or if `door_positions` can be derived from other intermediate outputs.  

**Action Plan**:  
1. After generating `wall_network` (via `weld_endpoints`), invoke `resolve_door_positions` to produce `door_positions`.  
2. Confirm `door_positions` is in `available_outputs` before calling `publish`.  

**Cited Trajectory**:  
- `R13`: Failed due to missing `door_positions` after completing `wall_network` but skipping `resolve_door_positions`.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Wall Opening Fabrication Workflow

**Supported Rule**:  
To deliver `walls_with_openings`, process the wall axes → split intersections → weld endpoints → build wall footprints → extrude walls → resolve door positions → cut openings. This sequence is valid when starting with `assembled_plan`, `east_metric`, and `west_metric` (as in trajectory R14).

**Applicability**:  
- **Required Input**: `assembled_plan` (already present in starting_stock).  
- **Intermediate Outputs**: `wall_axes`, `split_axes`, `wall_network`, `wall_solids`, `door_positions` must be generated in order.  
- **Final Output**: `walls_with_openings` is produced by `cut_openings` after resolving door positions.  

**Observations from R14**:  
- All steps completed successfully with no irreversible failures.  
- `cut_openings` was the last processing step before `publish`, confirming it satisfies the deliverable.  

**Untested Possibilities**:  
- Alternative ordering of `split_intersections` and `weld_endpoints` (not ruled out by this trajectory).  
- Whether `resolve_door_positions` could be deferred until after `extrude_walls` (not tested here).  

**Limitations**:  
- A single trajectory cannot confirm this is the *only* valid sequence.  
- No evidence yet about handling missing inputs (e.g., if `assembled_plan` were absent).  

**Cited Evidence**:  
- Trajectory R14 steps 1–7 (actions: `extract_wall_axes`, `split_intersections`, `weld_endpoints`, `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, `cut_openings`).  
- Final `publish` confirmed `walls_with_openings` was in inventory.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: **Construct Floor Slabs After Wall Solids**

**Supported Rule**:  
To deliver `floor_slabs` for enclosed rooms, the `build_floor_slabs` tool must be executed **after** generating `wall_solids` (via `extrude_walls`) and resolving door positions (`resolve_door_positions`). This ensures wall geometry and openings are finalized before slab creation.

**Applicability**:  
- **Required Inputs**: `wall_solids` (from `extrude_walls`), `door_positions` (from `resolve_door_positions`), and `room_boundaries` (implied by `trace_rooms` in starting_stock).  
- **Ordering**: `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `build_floor_slabs` → `publish`.  

**Observations from R15**:  
- The trajectory failed at `publish` because `floor_slabs` were never generated.  
- `build_floor_slabs` was not called, despite `wall_solids` and `door_positions` being available.  

**Untested Possibility**:  
Whether `build_floor_slabs` requires `room_boundaries` (not explicitly in starting_stock) remains unresolved.  

**Evidence-Ruled-Out Cases**:  
- `floor_slabs` cannot be generated without explicitly calling `build_floor_slabs`.  
- Reusing incomplete wall data (e.g., `wall_footprints` instead of `wall_solids`) fails to meet slab construction prerequisites.  

**Alternative Explanations**:  
If `room_boundaries` were missing, `trace_rooms` might need prior execution. However, starting_stock implied its availability.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rule:**  
To generate `door_positions`, the wall structure must first be processed through `split_intersections` and `weld_endpoints` to create a coherent `wall_network`. This sequence ensures the spatial relationships required for accurate door positioning.

**Applicability:**  
- **Required Inputs:** `wall_axes` (from starting_stock) must be split (`split_intersections`) and welded (`weld_endpoints`) to form `wall_network`.  
- **Direct Output:** `resolve_door_positions` produces `door_positions` only after `wall_network` is confirmed in the inventory.  
- **Observation Evidence (Trajectory R16):**  
  - `split_intersections` → `split_axes` (step 1).  
  - `weld_endpoints` → `wall_network` (step 2).  
  - `resolve_door_positions` → `door_positions` (step 3).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Could `resolve_door_positions` bypass `split_intersections`/`weld_endpoints` if `wall_network` is already present in starting_stock? (Not confirmed here.)  
- **Ruled Out:** `resolve_door_positions` cannot succeed without prior wall structure processing (e.g., no `wall_network` in starting_stock).  

**Alternative Explanations:**  
- If `wall_network` is pre-existing in starting_stock, `split_intersections` and `weld_endpoints` might be skipped.  
- Other tools (e.g., `extrude_walls` → `wall_solids` → `cut_openings`) might theoretically generate `door_positions` indirectly, but this trajectory does not test that path.  

**Note:** This rule is provisional and derived from a single trajectory. Further validation is needed to confirm generalizability.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Wall Opening Workflow Dependency**

**Supported Rule:**  
To produce `walls_with_openings`, the sequence `extrude_walls → resolve_door_positions → cut_openings` is required. This is inferred from the failure of the trajectory, where `publish` was attempted without `walls_with_openings` (which depends on `cut_openings`). The trajectory shows that `split_axes` and `assembled_plan` were completed, but no steps toward wall solids or openings were executed.

**Applicability:**  
- **Required for Success:** `extrude_walls` (to generate `wall_solids`), `resolve_door_positions` (to locate openings), and `cut_openings` (to finalize `walls_with_openings`) must precede `publish`.  
- **Current Inventory Limitations:** The starting stock included `east_metric` and `source_sheets`, but not `wall_solids` or `door_positions`, which are prerequisites for `cut_openings`.

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Whether `stitch_sheets` or `split_intersections` could be skipped if `assembled_plan` is otherwise available (not ruled out by this trajectory).  
- **Ruled Out:** Skipping `extrude_walls` or `cut_openings` to reach `walls_with_openings` (evidenced by the failed `publish` attempt).

**Unresolved Cases:**  
This single trajectory does not confirm whether alternative paths (e.g., reordering `trace_rooms` or `build_wall_footprints`) could satisfy dependencies. Further evidence is needed to generalize beyond this instance.  

**Cited Trajectory:** R17 (failed `publish` due to missing `walls_with_openings`).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Wall Model Construction Workflow

**Supported Rules**  
1. **Sequence Dependency**: To produce `walls_with_openings`, the following steps are required in order:  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
   - *Observation*: Trajectory R18 confirms this sequence successfully generates `walls_with_openings` (step 6) with no irreversibility failures.  

2. **Input Availability**:  
   - `split_intersections` requires `wall_axes` (present in starting_stock).  
   - `resolve_door_positions` depends on `assembled_plan` (from starting_stock).  
   - *Observation*: Starting_stock includes prerequisites for the first steps, avoiding voided candidates.  

3. **Submission Timing**:  
   - `publish` must be called only after `walls_with_openings` is confirmed in available_outputs (step 7).  
   - *Observation*: Trajectory R18 ends with successful publication after all required artifacts are present.  

**Unresolved Cases**  
- **Alternative Paths**: No evidence rules out reordering `split_intersections`/`weld_endpoints` with `build_wall_footprints` (e.g., could `build_wall_footprints` use `wall_axes` directly?).  
- **Redundancy**: Unused starting_stock items (`east_metric`, `west_metric`) may have alternate roles not tested here.  

**Applicability**  
This workflow applies to instances requiring `walls_with_openings` from `assembled_plan` and calibrated fragments. Test cases with missing `wall_axes` or conflicting `door_positions` would require divergence.  

**Cited Trajectory**  
- R18: Confirmed sequence and submission logic.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Assemble Floor and Wall Structure for Publication

**Supported Rules:**  
- **Prerequisite Inventory for Publication:** To successfully publish the `complete_model`, the inventory must include `floor_slabs` and `walls_with_openings`. These outputs are produced by `build_floor_slabs` and `cut_openings`, respectively.  
- **Dependency Chain:**  
  1. **Wall Solids and Openings:** Before `cut_openings` can generate `walls_with_openings`, `extrude_walls` must first produce `wall_solids` from `wall_network`.  
  2. **Door Positioning:** `resolve_door_positions` must precede `cut_openings` to ensure openings are mapped to model coordinates.  
  3. **Floor Slabs:** `build_floor_slabs` requires `room_boundaries`, which are derived from `trace_rooms` (not explicitly executed in this trajectory).  

**Applicability:**  
- The trajectory R19 failed publication because `floor_slabs` and `walls_with_openings` were absent. The steps executed (e.g., `weld_endpoints`) prepared the wall network but did not trigger downstream operations to construct floors or cut openings.  

**Unresolved Cases:**  
- **Alternative Paths:** The trajectory did not test whether `trace_rooms` (to generate `room_boundaries`) or `build_wall_footprints` (to generate `wall_footprints`) could substitute for missing dependencies.  
- **Untested Possibility:** If `trace_rooms` had been executed, it might have enabled `build_floor_slabs` without relying on `wall_network`.  

**Observations from R19:**  
- After `weld_endpoints` (step 5), the inventory included `wall_network` but not `wall_solids` or `door_positions`, blocking `cut_openings`.  
- The failure to publish confirms that `complete_model` requires both `floor_slabs` and `walls_with_openings`, which were never generated in this instance.  

**Action Plan for Future Tasks:**  
1. Execute `extrude_walls` to generate `wall_solids` from `wall_network`.  
2. Run `resolve_door_positions` to map openings.  
3. Use `cut_openings` to produce `walls_with_openings`.  
4. Ensure `trace_rooms` or another method provides `room_boundaries` for `build_floor_slabs`.  
5. Submit via `publish` only after all required outputs are confirmed in inventory.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Room Floor Slab Workflow  
**Rule Supported:** To deliver floor slabs for enclosed rooms, first weld wall endpoints into a network (`weld_endpoints`), then trace room boundaries (`trace_rooms`), and finally build floor slabs (`build_floor_slabs`). This sequence was successful in **trajectory R20**, where `wall_network` (from `weld_endpoints`) and `room_boundaries` (from `trace_rooms`) were prerequisites for `build_floor_slabs`.  

**Applicability:**  
- **Required Inputs:** Starting stock must include `assembled_plan`, `split_axes`, and `wall_axes` (as in R20).  
- **Order Dependency:** `weld_endpoints` → `trace_rooms` → `build_floor_slabs` ensures room boundaries are defined before slab generation.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `trace_rooms` bypass `weld_endpoints` if `wall_network` is inferred from `split_axes` or `assembled_plan`? (Not ruled out by this trajectory.)  
- **Alternative Paths:** No evidence confirms whether `build_floor_slabs` could directly use `room_boundaries` without prior `weld_endpoints`.  

**Evidence from R20:**  
- `weld_endpoints` produced `wall_network` (needed for room boundary inference).  
- `trace_rooms` generated `room_boundaries` (direct input for `build_floor_slabs`).  
- Submission succeeded after `build_floor_slabs` confirmed `floor_slabs` in inventory.  

**Note:** This rule applies to this instance but may not generalize to cases requiring different preprocessing (e.g., missing `split_axes` or `assembled_plan`).
</trajectory_skill>