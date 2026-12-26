<trajectory_skill id="R01">


### Provisional Skill: Floor Slab Construction Workflow

**Established Rules:**  
1. **Assemble fragments first**: Stitching sheets (`stitch_sheets`) is required to create `assembled_plan` before wall-axis extraction.  
2. **Wall-axis pipeline**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` is necessary to generate `room_boundaries`, which directly enables `build_floor_slabs`.  
3. **Final delivery**: `publish` requires `floor_slabs` and all intermediate outputs (e.g., `room_boundaries`, `wall_footprints`) to be confirmed in inventory.  

**Observations from R01:**  
- Starting stock (`east_metric`, `west_metric`, `source_sheets`) required `stitch_sheets` to assemble the plan.  
- `trace_rooms` depended on `wall_footprints`, which required `weld_endpoints` (dependent on `split_axes` from `extract_wall_axes`).  
- `build_floor_slabs` succeeded only after `room_boundaries` were confirmed.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested**: Alternative paths (e.g., skipping `split_intersections` or reordering `weld_endpoints`/`build_wall_footprints`) are not validated here.  
- **Ruled out**: No evidence supports bypassing `stitch_sheets` or `trace_rooms` for `floor_slabs`.  

**Limitations:**  
This trajectory does not confirm whether partial workflows (e.g., using pre-assembled `assembled_plan`) or alternative calibration steps (e.g., `calibrate_mosaic`) could achieve the same result.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: **Build Floor Slabs After Wall Openings Are Cut**

**Supported Rules & Observations**  
- **Required Dependency**: The trajectory shows that `walls_with_openings` (produced by `cut_openings`) was achieved but `floor_slabs` (produced by `build_floor_slabs`) was never generated. The failed `publish` suggests the deliverable `complete_model` requires both wall and floor components.  
- **Applicability**: Since `build_floor_slabs` is untested in this trajectory but `walls_with_openings` alone was insufficient for acceptance, the skill prioritizes completing the floor slabs after wall openings are cut.  
- **Unresolved Cases**: Alternative explanations (e.g., missing `metric_mosaic` calibration or `room_boundaries` validation) are not ruled out, but the evidence directly links the missing `floor_slabs` to the rejected submission.  

**Cited Trajectory**: R02  
**Key Observation**: `publish` failed despite `walls_with_openings` being present, indicating `floor_slabs` is a required but untested condition for `complete_model`.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rule:**  
To generate `door_positions` for a floor plan, the trajectory establishes that **`split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `resolve_door_positions`** is a viable sequence when starting from `wall_axes`, `assembled_plan`, and fragment calibrations (`east_metric`, `west_metric`). This sequence produces intermediate artifacts (`split_axes`, `wall_network`, `room_boundaries`) required for resolving door positions.

**Applicability:**  
This workflow applies when:  
- `wall_axes` and `assembled_plan` are available (as in starting_stock).  
- The goal is to deliver `door_positions` via `resolve_door_positions`.  
- No prior conflicts exist in the wall network (e.g., unsplit intersections or disconnected endpoints).  

**Unresolved Cases:**  
- **Untested:** Alternative paths (e.g., skipping `split_intersections` if `wall_axes` are already split) or reordering steps like `trace_rooms` before `weld_endpoints` are not ruled out by this evidence.  
- **Ruled Out:** Repeating operations (e.g., rerunning `split_intersections` after `weld_endpoints`) would void the candidate, as confirmed by the "single-use processing" rule.  

**Observations from Trajectory R03:**  
- `split_intersections` and `weld_endpoints` prepared the wall network for footprint generation.  
- `trace_rooms` depended on `wall_footprints` (built after `weld_endpoints`).  
- `resolve_door_positions` required `room_boundaries` (from `trace_rooms`) and likely aligned with `assembled_plan` calibrations.  

**Note:** A single trajectory cannot confirm universal dependencies. Alternative explanations (e.g., `split_intersections` being redundant if `wall_axes` are pre-split) remain plausible without further evidence.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Wall Model Construction Dependencies

**Supported Rule:**  
To deliver `walls_with_openings`, the required sequence is:  
1. **Extrude walls** from `wall_footprints` (via `extrude_walls`) to produce `wall_solids`.  
2. **Resolve door positions** (via `resolve_door_positions`) to produce `door_positions`.  
3. **Cut openings** in `wall_solids` using `door_positions` (via `cut_openings`) to yield `walls_with_openings`.  

**Applicability:**  
- Observed in trajectory **R04**: The submission failed because `walls_with_openings` was missing. The available inventory included `wall_footprints` (from starting_stock) and `door_positions` (produced in step 3), but `wall_solids` was never generated. This implies `extrude_walls` was unexecuted, blocking the downstream `cut_openings` step.  
- The `publish` action in step 4 was invalid because the required output `walls_with_openings` was not confirmed in the inventory.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Ruled out**: Reusing `wall_footprints` directly without extruding to `wall_solids` (as `cut_openings` explicitly requires `wall_solids`).  
- **Untested**: Whether alternative paths (e.g., modifying `wall_network` or `split_axes`) could indirectly generate `wall_solids`—but the toolset explicitly defines `extrude_walls` as the only producer of `wall_solids`.  

**Alternative Explanations Preserved:**  
- The failure in R04 could theoretically be resolved by adding `extrude_walls` before `cut_openings`, but this trajectory does not confirm whether other dependencies (e.g., `weld_endpoints` or `trace_rooms`) might also influence the validity of `wall_solids`.  

**Cited Evidence:**  
- Trajectory R04: Steps 1–4, observations of missing `wall_solids` and rejected `publish`.  
- Tool definitions: `extrude_walls` → `wall_solids`, `cut_openings` → `walls_with_openings`.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Model Assembly Workflow

**Supported Rules**  
1. **Calibration and Stitching Precedence**:  
   - Calibrate east/west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) before stitching (`stitch_sheets`) to assemble a unified plan.  
   - *Applicable*: Observed in trajectory R05 (steps 1–3).  

2. **Wall Network Preparation**:  
   - Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to form a `wall_network`.  
   - *Applicable*: Trajectory R05 (steps 4–6) successfully built `wall_network`.  

3. **Critical Path for `walls_with_openings`**:  
   - **Required**: `extrude_walls` (to generate `wall_solids`) → `resolve_door_positions` (to locate openings) → `cut_openings` (to produce `walls_with_openings`).  
   - *Evidence*: Trajectory R05 failed by attempting `trace_rooms` (step 7), which is unrelated to the deliverable. The correct path requires `extrude_walls` and `cut_openings`, not room tracing.  

**Untested Possibility**  
- Whether `trace_rooms` could succeed if `wall_network` were refined further (e.g., with additional geometry validation).  

**Evidence-Ruled-Out Cases**  
- `trace_rooms` is not required for `walls_with_openings`. The task success condition depends solely on `walls_with_openings`, which necessitates `extrude_walls` and `cut_openings`.  

**Alternative Explanations**  
- The failure in R05 may stem from missing `extrude_walls` (which requires `wall_network` as input) or incomplete door position data.  

**Trajectory Reference**  
- R05: Steps 1–6 established calibration, assembly, and wall network but failed at step 7 due to incorrect operation.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Wall Model Construction Workflow

**Supported Rules**  
1. **Required Sequence for Wall Openings**:  
   To deliver `walls_with_openings`, the trajectory confirms the necessity of:  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `resolve_door_positions` → `cut_openings`  
   These steps were executed in this order and earned cumulative rewards, confirming their interdependence.  

2. **Submission Dependency**:  
   `publish` is only valid when `walls_with_openings` is confirmed in `available_outputs`, as seen in step 8.  

3. **Starting Stock Utilization**:  
   Pre-existing `assembled_plan`, `wall_axes`, and metric sheets (`east_metric`, `west_metric`) were reused without reprocessing, aligning with the rule to avoid redundant operations.  

**Applicability**  
- This sequence applies to work orders requiring wall solids with openings, given the same starting_stock.  
- `split_intersections` and `weld_endpoints` are critical for preparing wall networks before extrusion.  

**Unresolved Cases**  
- **Untested Possibilities**: Alternative paths (e.g., reordering `trace_rooms` and `resolve_door_positions`) are not ruled out but untested here.  
- **Resource Constraints**: The trajectory used 7 calls and 7 work units; efficiency under different resource limits is unproven.  

**Cited Evidence**  
- Trajectory R06 (FP07) steps 1–8, with `process_score` progression confirming the sequence’s validity.  
- Final `publish` step (step 8) validated the delivery of `walls_with_openings`.  

**Note**: This skill is provisional; further testing is needed to confirm universal applicability.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Door Position Calibration Workflow

**Supported Rule:**  
To deliver door positions in model coordinates, the `resolve_door_positions` tool **must** be executed after `split_intersections` to generate the required `door_positions` output. This step is **required** for successful publication.

**Applicability:**  
- Observed in trajectory **R07**: The attempt to publish failed because `door_positions` was missing. The available inventory after `split_intersections` included `assembled_plan`, `split_axes`, and `wall_axes`, but **not** `door_positions`.  
- The `resolve_door_positions` tool (which produces `door_positions`) was **not executed** in this trajectory, confirming it as a missing dependency for publication.

**Unresolved Cases:**  
- The exact input requirements for `resolve_door_positions` are not explicitly stated in the tool description. It may depend on intermediate artifacts like `wall_network` or `wall_solids`, which were not confirmed in the inventory.  
- Alternative paths (e.g., using `wall_footprints` or `room_boundaries` as inputs) remain untested.

**Action Plan:**  
1. After `split_intersections`, execute `resolve_door_positions` to generate `door_positions`.  
2. Verify `door_positions` is in the inventory before calling `publish`.  

**Cited Evidence:**  
- Trajectory **R07** failed publication due to missing `door_positions` despite completing `split_intersections`.  
- The `resolve_door_positions` tool is the **only** producer of `door_positions` (per tool definitions).  

**Note:** A single failed attempt does not rule out other dependencies, but the evidence strongly supports `resolve_door_positions` as a required step.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Room Boundary Tracing for Floor Slab Production  
**Supported Rule**:  
To deliver floor slabs for enclosed rooms (`floor_slabs`), **room boundaries (`room_boundaries`)** must be explicitly traced using `trace_rooms` before invoking `build_floor_slabs`.  

**Applicability**:  
In trajectory **R08**, the attempt to submit `floor_slabs` failed because `room_boundaries` were never generated. The observed steps included `extract_wall_axes` and `stitch_sheets`, but no operation inferred room boundaries, which are prerequisites for slab generation.  

**Untested Possibility**:  
Alternative dependencies (e.g., deriving room boundaries from `wall_network` or `split_axes`) are not ruled out by this instance but remain unvalidated.  

**Evidence-Ruled-Out Case**:  
The direct submission of `floor_slabs` without prior room boundary tracing is invalid in this context, as confirmed by the rejected publication in step 4.  

**Unresolved Cases**:  
Whether `trace_rooms` can operate on `assembled_plan` (produced in step 2) or requires additional preprocessing remains untested.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Floor-Plan Model Completion (Instance FP07)

**Supported Rule:**  
To deliver a complete floor-plan model (`complete_model`), **`cut_openings`** must be executed after **`resolve_door_positions`** and **`extrude_walls`** to produce `walls_with_openings`. This is required for submission via `publish`.

**Applicability:**  
- Observed in trajectory **R09**: The `publish` attempt failed because `walls_with_openings` was missing from the inventory.  
- The trajectory included `resolve_door_positions` (producing `door_positions`) but **omitted** `extrude_walls` (required to generate `wall_solids` for `cut_openings`).  
- **`cut_openings`** was never executed, confirming it is a required dependency for the deliverable.

**Unresolved Cases:**  
- Whether **`extrude_walls`** is required before `cut_openings` (trajectory R09 did not test this, as `wall_solids` was not in starting_stock).  
- Whether `wall_network` (in starting_stock) could bypass `extrude_walls` to generate `walls_with_openings` directly (untested).

**Evidence Rules Out:**  
- Publishing without `walls_with_openings` (trajectory R09 explicitly failed due to missing artifact).  

**Alternative Explanations Preserved:**  
- The need for `extrude_walls` to generate `wall_solids` as input for `cut_openings` remains unconfirmed but logically implied by tool dependencies.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Wall Processing Sequence**:  
   - `extrude_walls` (to generate `wall_solids`) must precede `cut_openings` (to create `walls_with_openings`).  
   - Observed in trajectory R10: `extrude_walls` (step 1) → `cut_openings` (step 5).  

2. **Room and Floor Dependencies**:  
   - `trace_rooms` (to produce `room_boundaries`) and `build_floor_slabs` are required to define spatial structure before final publication.  
   - Trajectory R10 confirmed `trace_rooms` (step 2) and `build_floor_slabs` (step 3) as prerequisites for `publish`.  

3. **Door Positioning**:  
   - `resolve_door_positions` (to generate `door_positions`) must occur before `cut_openings` to align openings with model coordinates.  
   - Trajectory R10 executed `resolve_door_positions` (step 4) → `cut_openings` (step 5).  

**Applicability**  
- These rules apply when the deliverable requires `complete_model` (room floors + walls with openings).  
- Starting_stock must include `wall_footprints`, `split_axes`, and `assembled_plan` (as in R10) to bypass earlier calibration/stitching steps.  

**Unresolved Cases**  
- **Untested Alternatives**:  
  - Could `calibrate_east_sheet`/`calibrate_west_sheet` be skipped if `east_metric`/`west_metric` are already in starting_stock? (Not ruled out; R10 did not require them.)  
  - Could `weld_endpoints` or `extract_wall_axes` be substituted for `split_axes`? (Unconfirmed; R10 used `split_axes` directly.)  

- **Ruled Out**:  
  - Repeating operations (e.g., rerunning `extrude_walls`) voids the candidate. Trajectory R10 avoided this by using single-use processing.  

**Trajectory Evidence**  
- R10: Steps 1–6 confirmed the sequence: `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish`.  
- Final inventory included all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`).  

**Note**: This skill assumes starting_stock includes pre-calibrated metrics and assembled plans. Alternative workflows (e.g., manual calibration) remain untested.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Door Position Calibration Workflow

**Supported Rules:**
- **Calibration Prerequisites:** To generate `door_positions`, first calibrate both drawing fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitch them into an `assembled_plan`.
- **Axis Processing:** Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to form a coherent `wall_network` before resolving door positions.
- **Submission Timing:** Only attempt `resolve_door_positions` when all prior steps (calibration, stitching, axis processing) are confirmed in inventory.

**Applicability:**
- This workflow applies to tasks requiring door positions in model coordinates, assuming `source_sheets` and `west_metric` are initially available.
- Trajectory **R11** demonstrates that missing `wall_solids`/`walls_with_openings` (from `extrude_walls`/`cut_openings`) caused `resolve_door_positions` to fail, even with a `wall_network`.

**Unresolved Cases:**
- **Untested Dependency:** Whether `resolve_door_positions` requires `walls_with_openings` (via `extrude_walls` → `cut_openings`) or if `wall_network` alone suffices.
- **Alternative Paths:** Could `stitch_sheets` → `trace_rooms` → `build_wall_footprints` bypass axis processing? Not confirmed by this trajectory.

**Evidence:**
- Trajectory **R11** failed at step 6 because `resolve_door_positions` was called without `walls_with_openings` (evidenced by no `extrude_walls`/`cut_openings` in `available_outputs`).
- The process_score stagnated at 0.555 after step 5, indicating the system recognized the missing final dependency.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Door Position Workflow

**Supported Rule:**  
To deliver scheduled door positions in model coordinates, the following sequence is required:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to resolve wall crossings.  
3. **Weld endpoints** (`weld_endpoints`) to form a connected wall network.  
4. **Build wall footprints** (`build_wall_footprints`) to establish base geometry.  
5. **Trace rooms** (`trace_rooms`) to identify enclosed boundaries.  
6. **Resolve door positions** (`resolve_door_positions`) to locate openings.  

**Applicability:**  
This sequence was validated in trajectory **R12** (observed steps 1–6). Each step incrementally produced necessary intermediate outputs (e.g., `wall_network`, `room_boundaries`) required for the final `door_positions` output. The `publish` action succeeded only after all prerequisites were confirmed in inventory.

**Unresolved Cases:**  
- **Untested possibility:** Could `trace_rooms` be skipped if room boundaries are already implied by `wall_network`?  
- **Evidence rules out:** Reusing `assembled_plan` or `source_sheets` directly for door positioning (requires `wall_network` and `room_boundaries` as intermediates).  

**Alternative Explanations:**  
While this sequence succeeded, other paths (e.g., reordering `split_intersections` and `weld_endpoints`) may exist but were not tested here. A single trajectory cannot confirm universal dependencies.  

**Citations:**  
- Trajectory **R12** steps 1–7 (observed outputs: `wall_axes`, `split_axes`, `wall_network`, `room_boundaries`, `door_positions`).  
- Starting stock included `assembled_plan`, `east_metric`, `west_metric` (irrelevant to door positioning in this case).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Floor Slab Generation Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms (`floor_slabs`), the following sequence is required:  
1. **`weld_endpoints`** → creates `wall_network` from existing `wall_axes`/`split_axes`.  
2. **`build_wall_footprints`** → uses `wall_network` to generate `wall_footprints`.  
3. **`trace_rooms`** → identifies `room_boundaries` from `wall_footprints`.  
4. **`build_floor_slabs`** → produces `floor_slabs` using `room_boundaries`.  
5. **`publish`** → requires `floor_slabs` in confirmed inventory.  

**Applicability:**  
This applies when starting stock includes `assembled_plan`, `split_axes`, and `wall_axes` (as in trajectory R13). The workflow assumes prior calibration of fragments (`east_metric`, `west_metric`) and assembly (`assembled_plan`) are already complete.  

**Unresolved Cases:**  
- Untested: Whether `trace_rooms` depends on `wall_footprints` or if `wall_network` alone suffices.  
- Evidence Rules Out: Repeating prior steps (e.g., recalibrating fragments or re-splitting axes) is unnecessary and voids the candidate.  

**Observations from R13:**  
- `weld_endpoints` and `build_wall_footprints` were required to generate `room_boundaries` for `build_floor_slabs`.  
- Publication succeeded only after `floor_slabs` were confirmed.  

**Alternative Explanations Preserved:**  
- If `split_axes` or `wall_axes` were missing, `weld_endpoints` might fail.  
- Room tracing could theoretically bypass `wall_footprints` if `wall_network` contains sufficient topology.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Wall Opening Preparation Workflow

**Supported Rule:**  
When the target is to deliver `walls_with_openings` and `wall_solids` are already present in the inventory (as in this case), the required processing sequence is:  
1. **Resolve door positions** (`resolve_door_positions`) to locate openings in model coordinates.  
2. **Cut openings** (`cut_openings`) using the resolved positions to produce `walls_with_openings`.  

**Applicability:**  
- This sequence is valid if `wall_solids` are pre-existing (from starting_stock or prior processing).  
- `resolve_door_positions` may depend on room boundaries (via `trace_rooms`), but this dependency was not strictly enforced here (as `trace_rooms` was executed but not explicitly required for `resolve_door_positions`).  

**Unresolved Cases:**  
- **Untested possibility:** Could `resolve_door_positions` succeed without prior `trace_rooms`? (Not ruled out by this trajectory.)  
- **Evidence rules out:** No need to run `extrude_walls` if `wall_solids` are already present.  

**Observations from Trajectory R14:**  
- `trace_rooms` added `room_boundaries` but was not directly required for `cut_openings`.  
- `resolve_door_positions` and `cut_openings` were sufficient to generate the required `walls_with_openings`.  
- Submission via `publish` succeeded after all dependencies were met.  

**Alternative Explanations:**  
- `trace_rooms` might have been executed for unrelated contextual tasks (e.g., room analysis), not as a prerequisite for door positioning.  
- The presence of `wall_solids` in starting_stock eliminated the need for `extrude_walls`.  

This skill assumes `wall_solids` are available and focuses on the minimal steps to achieve `walls_with_openings`.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Floor Slab Construction Dependency

**Supported Rule**:  
To deliver room floor slabs (`floor_slabs`), the `build_floor_slabs` operation must be executed **after** wall solids (`wall_solids`) are generated via `extrude_walls`. This is inferred from the trajectory where `extrude_walls` succeeded (producing `wall_solids`) but `build_floor_slabs` was never called, leading to a rejected publication.

**Applicability**:  
- **Required**: `build_floor_slabs` is mandatory for the target `floor_slabs` output.  
- **Dependencies**: `extrude_walls` → `build_floor_slabs` (as `wall_solids` is a prerequisite for floor slab generation).  

**Observations from Trajectory R15**:  
- `extrude_walls` completed successfully (produced `wall_solids`), but `build_floor_slabs` was never invoked.  
- The final `publish` failed because `floor_slabs` were missing from the inventory.  

**Untested Possibility**:  
Whether `build_floor_slabs` requires additional prerequisites (e.g., `room_boundaries` from `trace_rooms`) is unresolved.  

**Evidence-Ruled-Out Cases**:  
- The failure to call `build_floor_slabs` directly caused the missing `floor_slabs` output.  
- Repeating prior steps (e.g., `extrude_walls`) would not generate `floor_slabs` without explicitly invoking `build_floor_slabs`.  

**Alternative Explanations**:  
- If `trace_rooms` (producing `room_boundaries`) were required for `build_floor_slabs`, their absence might also explain the failure. However, this is untested in the trajectory.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Floor-Plan Model Completion

**Supported Rules:**  
- **Trace Rooms First:** `trace_rooms` must be executed before `build_floor_slabs` to define room boundaries, as observed in trajectory R16 (step 1).  
- **Build Floor Slabs After Room Boundaries:** `build_floor_slabs` depends on `room_boundaries` (produced by `trace_rooms`) to generate slabs, confirmed in R16 (steps 1–2).  
- **Resolve Door Positions Before Cutting Openings:** `resolve_door_positions` (step 3) is required to locate openings before `cut_openings` (step 4) can modify wall solids.  
- **Publish When Required Outputs Are Complete:** Submission via `publish` succeeds only when `floor_slabs` and `walls_with_openings` are in the inventory (R16 step 5).  

**Applicability:**  
- This sequence applies to work orders targeting `complete_model` with room floors and walls with openings.  
- Assumes `wall_solids` (from starting_stock) are pre-generated, avoiding redundant `extrude_walls`.  

**Unresolved Cases:**  
- **Untested Alternatives:** Could `stitch_sheets` or `calibrate_mosaic` be required if `assembled_plan` were missing? Not ruled out here.  
- **Dependencies on Starting Stock:** If `wall_solids` were absent, `extrude_walls` would be mandatory (not tested in R16).  
- **Order Flexibility:** Could `resolve_door_positions` and `cut_openings` be reordered? Not confirmed; R16’s success depends on their current sequence.  

**Observations from R16:**  
- `trace_rooms`, `build_floor_slabs`, `resolve_door_positions`, and `cut_openings` were sufficient for acceptance.  
- Reuse of `wall_solids` from starting_stock avoided unnecessary processing.  

**Alternative Explanations Preserved:**  
- Other paths (e.g., recalibrating fragments via `calibrate_east_sheet`/`calibrate_west_sheet`) might be valid if `assembled_plan` were incomplete.  
- `split_intersections` or `weld_endpoints` might be required in cases with complex wall networks.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Wall Opening Workflow**

**Supported Rule**:  
To deliver `walls_with_openings`, the workflow requires:  
1. **Extrude walls** (`extrude_walls`) to generate `wall_solids`  
2. **Resolve door positions** (`resolve_door_positions`) to define `door_positions`  
3. **Cut openings** (`cut_openings`) using `wall_solids` and `door_positions` as inputs  

**Applicability**:  
- Observed in trajectory R17: Publication failed because `walls_with_openings` was not produced. The steps taken (`stitch_sheets`, `extract_wall_axes`) do not contribute to wall solids or openings.  
- Required operations (`extrude_walls`, `cut_openings`) were unexecuted, confirming their necessity.  

**Unresolved Cases**:  
- Whether `build_wall_footprints` is required prior to `extrude_walls` (not tested in this trajectory).  
- Whether `wall_axes` or `split_axes` are prerequisites for `extrude_walls` (alternative explanations exist).  

**Evidence**:  
- Trajectory R17 failed publication despite completing `stitch_sheets` and `extract_wall_axes`, proving these steps alone are insufficient.  
- The required output `walls_with_openings` depends on `cut_openings`, which was never invoked.  

**Action Guidance**:  
Prioritize `extrude_walls` → `resolve_door_positions` → `cut_openings` before publication. Reuse `assembled_plan` if available.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Floor Slab Delivery Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms, process wall axes through `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` to obtain `room_boundaries`, then use these boundaries with `build_floor_slabs`. Submission via `publish` requires `floor_slabs` in the confirmed inventory.

**Applicability:**  
Observed in trajectory **R18** where:  
- `split_intersections` (on `wall_axes`) → `split_axes`  
- `weld_endpoints` (on `split_axes`) → `wall_network`  
- `build_wall_footprints` (on `wall_network`) → `wall_footprints`  
- `trace_rooms` (on `wall_footprints`) → `room_boundaries`  
- `build_floor_slabs` (on `room_boundaries`) → `floor_slabs`  
- `publish` succeeded with `floor_slabs` in inventory.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `trace_rooms` use `wall_network` directly instead of `wall_footprints`?  
- **Evidence-Ruled Out:** No need to calibrate fragments (`calibrate_east_sheet`/`calibrate_west_sheet`) or stitch sheets (`stitch_sheets`) since `assembled_plan` was already in starting_stock.  

**Note:** This sequence is provisional; alternative paths (e.g., skipping `build_wall_footprints` if `wall_network` suffices for `trace_rooms`) remain untested.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Floor-Plan Assembly Workflow

**Established Rules from Observations (Trajectory R19):**  
1. **Calibration and Assembly Sequence**:  
   - Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching them (`stitch_sheets`) produces an `assembled_plan`, which is required before extracting wall axes (`extract_wall_axes`).  
   - Splitting intersections (`split_intersections`) and welding endpoints (`weld_endpoints`) generates a `wall_network`, which precedes constructing wall footprints (`build_wall_footprints`).  

2. **Publication Requirements**:  
   - The `publish` tool failed because the required `complete_model` output (rooms + walls with openings) was not confirmed. The inventory lacked `floor_slabs` and `walls_with_openings` at submission.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled Out**:  
  - Publishing without `floor_slabs` and `walls_with_openings` is invalid (observed in R19).  
  - Repeating completed operations (e.g., re-calibrating sheets) voids the candidate (per public instructions).  

- **Untested Possibilities**:  
  - Whether `extrude_walls` (to generate `wall_solids`) and `cut_openings` (requiring `door_positions` from `resolve_door_positions`) are mandatory for `walls_with_openings`.  
  - Alternative paths to `complete_model` (e.g., skipping `wall_network` if `wall_footprints` suffice).  

**Constraints and Alternatives**:  
- A single trajectory cannot confirm if `build_wall_footprints` alone satisfies wall requirements or if `extrude_walls` and `cut_openings` are also needed.  
- The `trace_rooms` tool (producing `room_boundaries`) and `build_floor_slabs` may be required for floors but were not executed in R19.  

**Applicability**:  
This skill applies to tasks requiring floor-wall assembly with openings. Future steps should verify if `walls_with_openings` depends on `resolve_door_positions` and `cut_openings`, and whether `floor_slabs` requires `trace_rooms`.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Door Position Workflow

**Supported Rules**  
In this instance, the required output `door_positions` was achieved by:  
1. **`weld_endpoints`** (to form a connected wall network)  
2. **`build_wall_footprints`** (to define wall base geometry)  
3. **`trace_rooms`** (to identify room boundaries)  
4. **`resolve_door_positions`** (to map openings to model coordinates)  

**Applicability**  
These steps were necessary to establish spatial relationships between walls, rooms, and openings. The `door_positions` output depends on prior wall and room structure processing.  

**Unresolved Cases**  
- Alternative sequences (e.g., reordering `trace_rooms` and `build_wall_footprints`) are untested.  
- The evidence does not rule out direct use of `split_axes` or `wall_axes` as inputs to `resolve_door_positions`.  

**Observations**  
- Trajectory **R20** confirmed that the sequence `weld_endpoints → build_wall_footprints → trace_rooms → resolve_door_positions` successfully generated `door_positions` (observation at step 4).  
- No conflicts or voided candidates occurred during this workflow.  

**Note**  
This rule applies to this specific instance. Other configurations may require different dependencies.
</trajectory_skill>