<trajectory_skill id="R01">


### Provisional Skill: Door Position Workflow

**Supported Rule:**  
To deliver door positions in model coordinates (`door_positions`), the following sequence is required:  
1. **Calibrate the assembled plan** (`calibrate_mosaic`) to establish a metric reference.  
2. **Extract wall axes** (`extract_wall_axes`) and **split intersections** (`split_intersections`) to define structural geometry.  
3. **Weld endpoints** (`weld_endpoints`) to form a connected wall network (`wall_network`).  
4. **Build wall footprints** (`build_wall_footprints`) and **trace rooms** (`trace_rooms`) to define spatial boundaries.  
5. **Resolve door positions** (`resolve_door_positions`) using the calibrated plan and traced rooms.  

**Applicability:**  
This workflow was confirmed in trajectory **R01** (observed via `available_outputs` after each step). The final `publish` succeeded only after all dependencies (e.g., `room_boundaries`, `wall_network`) were in inventory.  

**Unresolved Cases:**  
- **Untested:** Could `calibrate_mosaic` be skipped if `assembled_plan` is already metric?  
- **Evidence Rules Out:** `door_positions` cannot be generated without prior `trace_rooms` and `wall_network` (observed in R01: `resolve_door_positions` failed in earlier steps without these).  

**Alternative Explanations:**  
Other paths may exist (e.g., reordering `split_intersections` and `weld_endpoints`), but this trajectory confirms the above as a valid sequence. Single-instance evidence does not confirm universality.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Floor Slab Generation from Assembled Plan

**Supported Rules**  
1. **Wall Network Dependency**: To generate `floor_slabs`, first derive `wall_network` via the sequence:  
   `extract_wall_axes` → `split_intersections` → `weld_endpoints` (Trajectory R02 Steps 1–3).  
2. **Room Boundaries Requirement**: `trace_rooms` must execute after `wall_network` to produce `room_boundaries`, which are required for `build_floor_slabs` (Step 5 → Step 6).  
3. **Publish Condition**: Submission via `publish` succeeds only when `floor_slabs` is in confirmed inventory (Step 7).  

**Applicability**  
This sequence applies to tasks requiring floor slabs from an assembled plan (`assembled_plan` in starting_stock). The trajectory confirms that `metric_mosaic` and `source_sheets` are non-essential for this path.  

**Unresolved Cases**  
- **Untested Alternatives**: Calibration of fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or mosaic calibration (`calibrate_mosaic`) were not required here but are not ruled out for other scenarios.  
- **Reordering Risk**: While steps 1–3 (axis processing) are ordered in this case, the rules do not confirm whether `split_intersections` could precede `weld_endpoints` in other contexts.  

**Observations**  
- Trajectory R02 confirms `floor_slabs` is achievable without recalibrating fragments (starting_stock already includes `metric_mosaic`).  
- Evidence rules out direct generation of `floor_slabs` without prior `room_boundaries` (Step 5 is mandatory).  

**Alternative Explanations**  
- If `assembled_plan` were missing, `stitch_sheets` might be required first.  
- `build_wall_footprints` (Step 4) may be optional if `wall_network` suffices for `trace_rooms`, but this trajectory includes it as a redundant step.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Floor-Plan Completion Workflow

**Established Rules from Observations (Trajectory R03):**  
- To deliver the `complete_model` (room floors + walls with door openings), **both `walls_with_openings` and `floor_slabs`** must be present in the confirmed inventory.  
- The trajectory successfully generated `walls_with_openings` via the sequence:  
  `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings`.  
- However, **`floor_slabs` were never produced** (not in starting_stock or generated via `build_floor_slabs`), leading to `publish` rejection despite meeting other criteria.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out**: The deliverable cannot be accepted without `floor_slabs` (evidenced by the failed `publish` in R03).  
- **Untested**: Whether `floor_slabs` could be derived from existing outputs (e.g., `room_boundaries` or `wall_network`) without explicit `build_floor_slabs` processing.  

**Alternative Explanations Preserved:**  
- The `starting_stock` might have implicitly included `floor_slabs` (though not listed explicitly).  
- The `publish` tool might require additional unmentioned artifacts beyond `walls_with_openings` and `floor_slabs`.  

**Applicability:**  
This skill applies to tasks requiring `complete_model` delivery. Prioritize generating both `walls_with_openings` and `floor_slabs` before submission. If `floor_slabs` are missing, invoke `build_floor_slabs` using available room boundary data (if applicable).
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Wall Opening Preparation Workflow

**Established Rules from Observations (Trajectory R04):**
- To produce `walls_with_openings`, **`cut_openings`** requires **`wall_solids`** (from **`extrude_walls`**) and **`door_positions`** (from **`resolve_door_positions`**).
- **`resolve_door_positions`** must be completed before **`cut_openings`** (observed in step 3, but **`extrude_walls`** was never executed).
- **`trace_rooms`** and **`build_floor_slabs`** are not strictly required for the target output `walls_with_openings` (they were executed but did not contribute to the final deliverable).

**Untested Possibilities:**
- Could **`extrude_walls`** be skipped if `wall_solids` already existed in `starting_stock`? (Not confirmed; `starting_stock` did not include `wall_solids`.)
- Might **`cut_openings`** succeed without **`resolve_door_positions`** if openings are predefined? (Ruled out by failure in step 4; `door_positions` was explicitly required.)

**Alternative Explanations Preserved:**
- The rejection of **`publish`** in step 4 might have been due to missing metadata or formatting, not just missing `walls_with_openings`. However, the trajectory explicitly states the target required `walls_with_openings`, which was unproduced.

**Actionable Dependency Chain:**
1. **`resolve_door_positions`** → provides `door_positions`.
2. **`extrude_walls`** → generates `wall_solids` (prerequisite for **`cut_openings`**).
3. **`cut_openings`** (with `wall_solids` and `door_positions`) → produces `walls_with_openings`.
4. **`publish`** → only valid when `walls_with_openings` is confirmed. 

**Critical Omission in R04:**  
The trajectory failed because **`extrude_walls`** was never executed, leaving `wall_solids` unproduced. This blocks **`cut_openings`**, making publication invalid.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Model Assembly with Openings

**Supported Rule**:  
To deliver `walls_with_openings`, execute the sequence:  
1. **`split_intersections`** (on `wall_axes`) → produces `split_axes`  
2. **`weld_endpoints`** (on `split_axes`) → produces `wall_network`  
3. **`build_wall_footprints`** (using `wall_network`) → produces `wall_footprints`  
4. **`extrude_walls`** (on `wall_footprints`) → produces `wall_solids`  
5. **`resolve_door_positions`** (to locate openings) → produces `door_positions`  
6. **`cut_openings`** (on `wall_solids` with `door_positions`) → produces `walls_with_openings`  
7. **`publish`** (when `walls_with_openings` is confirmed).  

**Applicability**:  
- Starting stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, and `wall_axes` (from trajectory R05).  
- `split_intersections` and `weld_endpoints` are required to generate `wall_network` for `extrude_walls`.  
- `resolve_door_positions` must precede `cut_openings` to define openings.  

**Unresolved Cases**:  
- **Untested**: Whether `trace_rooms` (which produced `room_boundaries` in R05) is optional or redundant here.  
- **Evidence Rules Out**:  
  - Reusing `wall_axes` directly without `split_intersections`/`weld_endpoints` fails (trajectory R05 voids candidate if skipped).  
  - `calibrate_east_sheet`/`calibrate_west_sheet` are unnecessary here (starting stock includes `metric_mosaic`).  

**Alternative Explanations**:  
- `build_floor_slabs` (producing `floor_slabs`) is unused in R05 but might be optional for this task.  
- `stitch_sheets` is not required since `assembled_plan` is already in starting stock.  

**Trajectory Reference**:  
- R05 successfully used the above sequence with 7 steps and 1 publication call.  
- Repeating or reordering steps (e.g., skipping `trace_rooms`) does not invalidate the rule but may add unnecessary calls.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Wall Model Assembly Workflow

**Supported Rules:**
- To deliver `walls_with_openings`, **extrude_walls** must generate `wall_solids`, and **cut_openings** must process scheduled openings. These operations depend on `door_positions` (from **resolve_door_positions**) and a valid wall network (from **weld_endpoints**).
- **Stitch_sheets** and **calibrate_mosaic** prepare the drawing but do not directly contribute to wall construction. **Trace_rooms** failed here, indicating invalid room boundaries or incomplete wall networks.

**Applicability:**
- The trajectory shows that `wall_network` (produced by **weld_endpoints**) was confirmed but not used for wall extrusion. The required `walls_with_openings` was never achieved, ruling out the current path.
- Untested possibility: If **extrude_walls** and **cut_openings** were executed after **weld_endpoints**, they might produce the required output. However, **resolve_door_positions** (needed for **cut_openings**) was never invoked.

**Unresolved Cases:**
- Whether `wall_network` alone suffices for **extrude_walls** (no evidence here).
- If **trace_rooms** failure was due to incomplete `wall_network` or unrelated issues (e.g., calibration errors).

**Cited Trajectory:** R06  
**Observations:**  
- `wall_network` confirmed after step 5 but unused.  
- **Trace_rooms** caused irreversible failure, invalidating the current workflow.  
- No `wall_solids` or `walls_with_openings` were ever produced.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Resolve Door Positions for Publication

**Supported Rule**:  
To deliver the scheduled door positions in model coordinates (`door_positions`), the `resolve_door_positions` tool **must be executed** before using the `publish` tool. This step is required because the target output (`door_positions`) is not present in the starting inventory and cannot be generated by any other tool.

**Applicability**:  
- Observed in trajectory **R07**: The agent attempted to publish without `door_positions`, leading to a rejected publication. The available outputs after step 4 included `wall_solids` but not `door_positions`.  
- The `resolve_door_positions` tool is the **only** method to generate `door_positions` (per tool definitions).  

**Unresolved Cases**:  
- No evidence confirms whether `resolve_door_positions` would succeed if executed.  
- Alternative dependencies (e.g., missing prerequisites for `resolve_door_positions`) are not tested in this trajectory.  

**Action Requirement**:  
Future tasks must include:  
1. Execute `resolve_door_positions` to generate `door_positions`.  
2. Confirm its availability in the inventory before calling `publish`.  

**Cited Evidence**:  
- Trajectory R07: `door_positions` was absent when `publish` was called, causing rejection.  
- Tool definitions: Only `resolve_door_positions` produces `door_positions`.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Floor Slab Delivery Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms (`floor_slabs`), the `build_floor_slabs` operation must be executed **after** `wall_footprints` and `wall_network` are confirmed in the inventory. This ensures structural boundaries are defined before slab generation.

**Applicability:**  
- **Observed Conditions (Trajectory R08):**  
  - `split_intersections` → `split_axes`  
  - `weld_endpoints` → `wall_network`  
  - `build_wall_footprints` → `wall_footprints`  
  - **Missing:** `build_floor_slabs` (required for `floor_slabs`)  
  - **Result:** `publish` failed due to incomplete inventory (no `floor_slabs`).  

- **Confirmed Dependency:**  
  `floor_slabs` depends on `wall_footprints` and `wall_network` being complete. The trajectory shows these prerequisites were met but `build_floor_slabs` was omitted, leading to publication rejection.

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:**  
  - No need for `extrude_walls` or `cut_openings` (not in `starting_stock` or required for `floor_slabs`).  
  - `metric_mosaic` and `assembled_plan` are irrelevant to floor slab generation in this task.  

- **Untested Alternatives:**  
  - Could `trace_rooms` or `room_boundaries` be prerequisites? (Not confirmed; trajectory did not test this path.)  
  - Might `calibrate_east_sheet`/`calibrate_west_sheet` affect slab alignment? (Unrelated to the observed failure.)  

**Actionable Insight:**  
Always execute `build_floor_slabs` **after** wall footprints and network are validated. Publication requires explicit confirmation of `floor_slabs` in the inventory.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Assembly Workflow

**Established Rules from Observations (Trajectory R09):**  
- **Required sequence for walls_with_openings**:  
  `extrude_walls` → `resolve_door_positions` → `cut_openings`  
  *(Evidence: Missing `wall_solids` in starting_stock; `cut_openings` depends on wall_solids, which requires `extrude_walls`)*  

- **Dependency for complete_model**:  
  `walls_with_openings` and `floor_slabs` are required for submission.  
  *(Evidence: Publish failed despite `floor_slabs` and `door_positions`; `walls_with_openings` was never generated)*  

**Untested Possibility**:  
- Could `stitch_sheets` or `calibrate_mosaic` indirectly contribute to wall_solids?  
  *(Unresolved: No evidence links these tools to wall_solids; their outputs (assembled_plan, metric_mosaic) are unrelated to structural geometry)*  

**Evidence-Ruled-Out Cases**:  
- **No**: `build_wall_footprints` alone suffices for walls_with_openings.  
  *(Ruled out: `cut_openings` requires `wall_solids`, which `build_wall_footprints` does not produce)*  
- **No**: `trace_rooms` or `split_intersections` affect wall_solids generation.  
  *(Ruled out: These tools operate on planar axes/room boundaries, not 3D wall geometry)*  

**Alternative Explanations Preserved**:  
- If `extrude_walls` were omitted due to insufficient `wall_axes` (but `wall_axes` was in starting_stock).  
- If `cut_openings` could use `wall_footprints` instead of `wall_solids` (but tool definitions explicitly require wall_solids).  

**Actionable Insight**:  
Always verify `wall_solids` existence before invoking `cut_openings`. If missing, prioritize `extrude_walls` after `weld_endpoints` and `build_wall_footprints`.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Completion Workflow

**Supported Rule:**  
To deliver the complete floor-plan model (`complete_model`), **build floor slabs** (`build_floor_slabs`) and **cut scheduled door openings** (`cut_openings`) are required. These steps depend on:  
- Pre-existing `wall_solids` (from starting_stock).  
- `door_positions` derived via `resolve_door_positions` (which requires `wall_solids` as input).  

**Applicability:**  
- Observed in trajectory **R10** (successful outcome):  
  - `build_floor_slabs` and `cut_openings` were executed, producing `floor_slabs` and `walls_with_openings`, which were present in the final inventory for `publish`.  
  - `resolve_door_positions` was used to locate openings before cutting.  

**Unresolved Cases:**  
- **Untested Possibility:** If `wall_solids` are missing from starting_stock, prior steps like `extrude_walls` (from `wall_network`) might be required.  
- **Evidence Rules Out:** No need for calibration (`calibrate_east_sheet`, `calibrate_west_sheet`) or stitching (`stitch_sheets`) in this instance, as `assembled_plan` and `metric_mosaic` were already in starting_stock.  

**Alternative Explanations:**  
- `trace_rooms` (executed in R10) may not be strictly necessary if `room_boundaries` are already in starting_stock. However, it was included in the successful path, suggesting it may be redundant here but not harmful.  

**Note:** A single trajectory cannot confirm universal dependencies (e.g., whether `trace_rooms` is always required).
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: **Resolve Door Positions After Wall Solids and Openings**

**Supported Rule**:  
The `resolve_door_positions` tool must be executed **after** wall solids are generated (`wall_solids`) and **after** openings are scheduled in the wall solids (`walls_with_openings`). This ensures the door positions are resolved in the correct model context.  

**Applicability**:  
- **Observed Success**: The trajectory shows that `resolve_door_positions` failed when called after `extrude_walls` (producing `wall_solids`) but **without** prior execution of `cut_openings` (which produces `walls_with_openings`).  
- **Confirmed Dependency**: `resolve_door_positions` likely depends on `walls_with_openings` (explicitly required by its purpose: "Locate each scheduled opening in model coordinates").  

**Unresolved Cases**:  
- **Untested Possibility**: Could `resolve_door_positions` succeed if `cut_openings` is executed **before** `extrude_walls`? The evidence does not confirm this.  
- **Alternative Explanation**: The failure might stem from missing data in `assembled_plan` or `metric_mosaic`, but these were present in the starting stock.  

**Evidence Rules Out**:  
- Directly calling `resolve_door_positions` without `walls_with_openings` (as in the trajectory) **permantly voids the candidate**.  

**Trajectory ID**: R11  
**Observation**: `resolve_door_positions` failed with `candidate_void` when called after `extrude_walls` but **before** `cut_openings`.  

**Actionable Insight**:  
To avoid voiding the candidate, ensure `cut_openings` (producing `walls_with_openings`) is completed **before** invoking `resolve_door_positions`.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Floor Slab Delivery Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms (`floor_slabs`), the following dependencies must be satisfied:  
1. **`trace_rooms`** requires **`wall_footprints`** and **`wall_network`** (produced by `weld_endpoints`).  
2. **`build_floor_slabs`** requires **`room_boundaries`** (from `trace_rooms`).  
3. **`publish`** requires **`floor_slabs`** in the confirmed inventory.  

**Applicability:**  
- Starting stock includes `assembled_plan`, `split_axes`, and `wall_axes`, but not `wall_footprints` or `wall_network`.  
- Trajectory R12 demonstrates the sequence:  
  `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs` → `publish` (accepted).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `extrude_walls` or `cut_openings` could be omitted if door positions are irrelevant to floor slabs.  
- **Ruled Out:** Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or the mosaic (`calibrate_mosaic`) are unnecessary for this task, as `metric_mosaic` is already in starting stock.  

**Residual Uncertainty:**  
A single trajectory cannot confirm if `weld_endpoints` is strictly required (e.g., could `wall_footprints` be derived from `wall_axes` directly?). Alternative paths involving `split_intersections` or `resolve_door_positions` remain unvalidated.  

**Cited Evidence:**  
- Trajectory R12 steps 1–5, observations confirming `floor_slabs` and `room_boundaries` as prerequisites for publication.  
- Starting stock excludes `wall_footprints` and `wall_network`, necessitating their explicit construction.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules:**  
1. **Wall Network Construction**  
   - *Required:* `weld_endpoints` (produces `wall_network`) must precede wall footprint operations.  
   - *Observation (R13):* `wall_network` was available before `build_wall_footprints` was executed.  

2. **Wall Solids Dependency Chain**  
   - *Sequence:* `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
   - *Observation (R13):* `wall_solids` (from `extrude_walls`) was required for `resolve_door_positions` and `cut_openings`.  

3. **Room Boundaries and Floor Slabs**  
   - *Order:* `trace_rooms` (produces `room_boundaries`) must occur before `build_floor_slabs`.  
   - *Observation (R13):* `room_boundaries` was available prior to `build_floor_slabs`.  

4. **Publication Requirements**  
   - *Final Check:* `publish` requires `floor_slabs` and `walls_with_openings` in confirmed inventory.  
   - *Observation (R13):* Both artifacts were present in `available_outputs` at submission.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `trace_rooms` could be deferred until after `build_floor_slabs` (alternative ordering).  
- **Ruled Out:** No need to recalibrate fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or stitch sheets (`stitch_sheets`) due to `assembled_plan` and `metric_mosaic` already being in `starting_stock`.  

**Unresolved Cases:**  
- No evidence confirms whether `split_intersections` or `extract_wall_axes` are optional when `split_axes` is already in `starting_stock`.  
- No data on whether `inspect` could validate intermediate steps to avoid redundant processing.  

**Cited Trajectory:** R13 (successful task completion).
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: **Resolve Door Positions Before Cutting Openings**

**Observations from Trajectory R14**  
- The required output `walls_with_openings` was achieved by executing `cut_openings` after generating `door_positions` via `resolve_door_positions`.  
- `resolve_door_positions` depended on prior processing (e.g., `trace_rooms` was run first, but its direct relevance to door positioning is unconfirmed).  
- Submission succeeded only after `walls_with_openings` was confirmed in the inventory.  

**Supported Rules**  
- To cut openings in walls (`cut_openings`), `door_positions` must be generated first. This is a **tested requirement** in this case.  
- `resolve_door_positions` is a **necessary precursor** to `cut_openings` for this deliverable.  

**Untested Possibilities**  
- Whether `trace_rooms` is strictly required for `resolve_door_positions` (it was executed here but not explicitly mandated by tool dependencies).  
- Alternative workflows that bypass `trace_rooms` if `door_positions` can be derived from other sources (e.g., `wall_network` or `assembled_plan`).  

**Evidence-Ruled-Out Cases**  
- Skipping `resolve_door_positions` and directly calling `cut_openings` would fail, as `door_positions` is not in the starting stock and is required for the operation.  

**Applicability**  
This rule applies to work orders targeting `walls_with_openings` where `door_positions` are not pre-existing. Reuse of `resolve_door_positions` is advised when wall openings depend on model-coordinate positioning.  

**Unresolved Cases**  
- Whether `trace_rooms` is redundant in scenarios where room boundaries are already inferred from `wall_network` or `assembled_plan`.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: **Build Floor Slabs After Room Boundaries**

**Observations from Trajectory R15**  
- The required output `floor_slabs` was never generated.  
- `trace_rooms` (step 2) produced `room_boundaries`, which likely defines room geometry needed for slab creation.  
- The `build_floor_slabs` tool (unexecuted) is the only operation producing `floor_slabs`.  
- Submission failed because `floor_slabs` was absent from `available_outputs`.  

**Supported Rule**  
To deliver `floor_slabs`, execute `build_floor_slabs` **after** obtaining `room_boundaries` via `trace_rooms`.  

**Untested Possibilities**  
- Could `wall_footprints` (in starting_stock) alone suffice for `build_floor_slabs`?  
- Might `split_axes` or `wall_network` also contribute to slab generation?  

**Evidence-Ruled-Out Cases**  
- `extrude_walls`, `cut_openings`, and `resolve_door_positions` do not produce `floor_slabs`.  
- `publish` failed due to missing `floor_slabs`, confirming it is a required deliverable.  

**Alternative Explanations**  
- If `build_floor_slabs` requires additional inputs (e.g., `wall_solids` or `metric_mosaic`), they were not validated here.  
- The task might require reordering steps (e.g., `build_floor_slabs` before `cut_openings`).  

**Applicability**  
This rule applies to work orders targeting `floor_slabs` when `room_boundaries` are available. Further testing is needed to confirm input dependencies.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Floor-Plan Completion Workflow

**Supported Rules:**  
1. **Extrude Walls First**: `extrude_walls` must precede `cut_openings` to generate `wall_solids` (required for door openings).  
2. **Room Boundaries Dependency**: `trace_rooms` is needed to define room boundaries before building floor slabs.  
3. **Door Positioning Sequence**: `resolve_door_positions` must occur before `cut_openings` to align openings with model coordinates.  
4. **Publication Readiness**: Submit only when `floor_slabs` and `walls_with_openings` are confirmed in inventory (observed in trajectory R16).  

**Applicability:**  
- This sequence succeeded in trajectory R16 with starting_stock including `wall_footprints` and `wall_network`.  
- Assumes `assembled_plan` and `metric_mosaic` are pre-calibrated (no need for `stitch_sheets` or fragment calibrations here).  

**Unresolved Cases:**  
- **Untested Possibility**: Could `split_intersections` or `weld_endpoints` be required if wall_network integrity is compromised? (Not ruled out by this evidence.)  
- **Alternative Paths**: Might `build_wall_footprints` precede `extrude_walls` in other cases? (Not required here, but not universally excluded.)  

**Observations from R16:**  
- `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish` completed the task with 6 calls.  
- Evidence rules out needing `calibrate_east_sheet`/`calibrate_west_sheet` here, as `metric_mosaic` was already present.  

**Note**: A single trajectory cannot confirm universal dependencies; this workflow is provisional for similar instances with pre-assembled plans.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Wall Model Delivery (Instance FP08)

**Supported Rule:**  
To deliver `walls_with_openings`, the sequence **`extrude_walls` → `resolve_door_positions` → `cut_openings`** is required. This is inferred from the trajectory where `extrude_walls` (step 5) produced `wall_solids`, but the final publication failed due to missing `door_positions` (needed for `cut_openings`). The trajectory explicitly omitted `resolve_door_positions`, which is a prerequisite for scheduling openings.

**Observations:**  
- The trajectory successfully completed `extrude_walls` (step 5), producing `wall_solids`.  
- However, `resolve_door_positions` (which generates `door_positions`) was never executed, leaving the input for `cut_openings` incomplete.  
- The failed `publish` (step 7) confirmed that `walls_with_openings` could not be submitted without completing the opening-cutting workflow.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Ruled out:** `extrude_walls` alone is insufficient for delivery (trajectory shows this step was completed but publication still failed).  
- **Untested:** Whether `door_positions` could be derived from `room_boundaries` (produced in step 6) or `assembled_plan` (starting_stock) without explicitly calling `resolve_door_positions`.  

**Alternative Explanations Preserved:**  
The dependency graph might require `trace_rooms` (step 6) to inform `resolve_door_positions`, but this was not validated in the trajectory. Future tasks should test if `resolve_door_positions` can bypass explicit room tracing or if `door_positions` are implicitly embedded in `assembled_plan`.  

**Cited Trajectory:** R17 (steps 1–7).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Floor-Plan Model Completion

**Supported Rules**  
- To deliver `complete_model` (room floors + walls with door openings), **`build_floor_slabs`** and **`cut_openings`** are required.  
- **`cut_openings`** depends on **`resolve_door_positions`** (door positions in model coordinates) and **`wall_solids`** (from `extrude_walls`).  
- **`build_floor_slabs`** requires **`room_boundaries`** (from `trace_rooms`), which was not executed in this trajectory.  

**Applicability**  
- Observed steps in **R18** included `extrude_walls` (producing `wall_solids`) but **not** `cut_openings` or `build_floor_slabs`.  
- The failed `publish` indicates the deliverable required **both** floor slabs and walls-with-openings, which were missing.  

**Unresolved Cases**  
- **Untested possibility**: Could `trace_rooms` (to get `room_boundaries`) have been skipped if `floor_slabs` was inferred from `assembled_plan`?  
- **Evidence rules out**: Reusing `metric_mosaic` or `assembled_plan` directly as floor slabs (no tool maps these to `floor_slabs`).  

**Alternative Explanations**  
- The trajectory might have assumed `room_boundaries` was precomputed, but the starting_stock only included `assembled_plan`, not `room_boundaries`.  
- `resolve_door_positions` was not executed, so `cut_openings` could not proceed even if `wall_solids` existed.  

**Trajectory Evidence**  
- **R18** failed at `publish` despite completing `extrude_walls` (producing `wall_solids`). Missing: `cut_openings` (needs `door_positions` and `wall_solids`) and `build_floor_slabs` (needs `room_boundaries`).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Wall Opening Preparation Workflow

**Observed Rule**:  
To deliver walls with scheduled openings cut (`walls_with_openings`), the sequence **extrude_walls → resolve_door_positions → cut_openings** is required. This chain produces the necessary intermediate outputs (`wall_solids`, `door_positions`) to finalize `walls_with_openings`.

**Applicability**:  
- **Dependencies**:  
  - `extrude_walls` must generate `wall_solids` from `wall_footprints` (present in starting_stock).  
  - `resolve_door_positions` maps openings to model coordinates, enabling `cut_openings` to apply them to `wall_solids`.  
  - `cut_openings` directly produces the required deliverable.  

- **Inventory Constraints**:  
  Submission (`publish`) is only valid after `walls_with_openings` is confirmed in available_outputs.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `resolve_door_positions` be deferred until after `cut_openings`? (Not ruled out by this trajectory.)  
- **Evidence-Ruled Out**: Reusing pre-existing `wall_solids` (not in starting_stock) or skipping `extrude_walls` would fail, as `wall_solids` is explicitly required for `cut_openings`.  

**Trajectory Support**:  
- **R19**: Steps 1–3 confirm the sequence `extrude_walls` → `resolve_door_positions` → `cut_openings` succeeds, with `process_score` incrementing to 1.0 upon publication.  

**Alternative Explanations**:  
Other workflows (e.g., using `wall_network` instead of `wall_solids`) are not tested here but remain plausible unless constrained by tool definitions.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor-Plan Model Completion

**Supported Rules**:  
- To deliver the `complete_model` (room floors and walls with door openings), **build_floor_slabs** and **cut_openings** are required.  
- **cut_openings** depends on **wall_solids** (from **extrude_walls**) and **door_positions** (from **resolve_door_positions**).  
- **resolve_door_positions** must precede **cut_openings** to ensure openings are mapped to wall solids.  
- **publish** is valid only when `floor_slabs` and `walls_with_openings` are confirmed in inventory.  

**Applicability**:  
- Observed in trajectory **R20** (success). Starting from `wall_footprints` and `split_axes`, the sequence **extrude_walls → resolve_door_positions → cut_openings → build_floor_slabs → publish** completed the deliverable.  
- **wall_network** and **room_boundaries** in starting_stock were unused here, suggesting they are not strictly required for this task.  

**Unresolved Cases**:  
- Untested: Could **build_floor_slabs** be deferred until after **cut_openings**? The evidence does not rule this out.  
- Untested: Could **stitch_sheets** or **calibrate_mosaic** contribute to the deliverable? Not required here, but not explicitly excluded.  

**Evidence**:  
- Trajectory **R20** confirmed that `walls_with_openings` (from **cut_openings**) and `floor_slabs` (from **build_floor_slabs**) were sufficient for publication.  
- Repeating **extrude_walls** or **resolve_door_positions** would void the candidate, per rules.  

**Alternative Explanations**:  
- A single trajectory cannot confirm that other paths (e.g., using **weld_endpoints** first) are invalid.
</trajectory_skill>