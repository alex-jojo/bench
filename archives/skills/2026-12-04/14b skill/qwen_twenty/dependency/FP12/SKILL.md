<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rule:**  
To deliver scheduled door positions in model coordinates (`door_positions`), the assembled plan (`assembled_plan`) must first be calibrated (`calibrate_mosaic` → `metric_mosaic`), followed by wall axis extraction (`extract_wall_axes` → `wall_axes`), intersection splitting (`split_intersections` → `split_axes`), endpoint welding (`weld_endpoints` → `wall_network`), and room boundary tracing (`trace_rooms` → `room_boundaries`). Finally, `resolve_door_positions` produces the required output.  

**Applicability:**  
This sequence applies when the starting inventory includes `assembled_plan` and `source_sheets`, and the target is `door_positions`. The workflow assumes no prior calibration of individual fragments (`east_metric`/`west_metric`) or wall construction (`wall_solids`/`floor_slabs`), which were not required here.  

**Unresolved Cases:**  
- Untested: Could `calibrate_east_sheet` and `calibrate_west_sheet`替代 `calibrate_mosaic` if `source_sheets` were unregistered?  
- Evidence rules out: Wall extrusion (`extrude_walls`), cutting openings (`cut_openings`), or floor slab construction (`build_floor_slabs`) as unnecessary for this task.  

**Trajectory Evidence:**  
- **R01** confirms `calibrate_mosaic` → `resolve_door_positions` succeeds with `assembled_plan` in starting_stock.  
- Intermediate outputs (`wall_network`, `room_boundaries`) are prerequisites for `resolve_door_positions`.  

**Alternative Explanations:**  
Other paths (e.g., reordering `split_intersections` and `weld_endpoints`) might work if they preserve `wall_network` integrity, but this sequence is validated.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: **Cut Openings in Wall Solids After Door Position Resolution**

**Supported Rules:**  
- To produce `walls_with_openings`, the `cut_openings` tool must be executed **after** `extrude_walls` (to generate `wall_solids`) and `resolve_door_positions` (to generate `door_positions`).  
- The required deliverable `walls_with_openings` is only achievable via `cut_openings`, which was **not executed** in trajectory R02.  

**Applicability:**  
- Observed in R02: `wall_solids` and `door_positions` were available after steps 6 and 7, respectively. The missing action `cut_openings` would have combined these to produce `walls_with_openings`.  
- The failed publication at step 8 confirms that `walls_with_openings` was not in the inventory, ruling out completion without this step.  

**Unresolved Cases:**  
- No evidence rules out the possibility of alternative workflows (e.g., reordering steps or using intermediate outputs differently).  
- The `cut_openings` tool’s dependency on `door_positions` is confirmed, but its interaction with other outputs (e.g., `wall_network`) remains untested.  

**Cited Trajectory:**  
- R02: `cut_openings` was never called, leading to publication rejection despite all prior steps completing successfully.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Room Floor Slab Generation Workflow

**Supported Rules**  
- To deliver `floor_slabs` for enclosed rooms, process the sequence:  
  `extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs`  
  (Observations from **R03** confirm this chain produces `room_boundaries` required for `build_floor_slabs`).  

**Applicability**  
- When starting stock includes `assembled_plan` (as in **R03**), and the target is `floor_slabs`.  
- Requires `trace_rooms` to generate `room_boundaries` as an intermediate dependency.  

**Unresolved Cases**  
- **Untested possibility**: Could `trace_rooms` be bypassed if `room_boundaries` are already present in starting_stock?  
- **Evidence rules out**: Direct use of `assembled_plan` or `metric_mosaic` alone to generate `floor_slabs` (per **R03**'s successful dependency chain).  

**Alternative Explanations**  
- Other sequences (e.g., reordering `split_intersections` and `weld_endpoints`) might work if `wall_network` is precomputed, but **R03** validates this specific order.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Build Floor Slabs Before Final Publication

**Observations from Trajectory R04:**  
- The trajectory successfully completed wall footprints (`wall_footprints`), extruded walls (`wall_solids`), resolved door positions (`door_positions`), and cut openings (`walls_with_openings`).  
- However, **`floor_slabs`** were never generated, and the final `publish` step failed with a "publication_rejected" status.  
- The required deliverable (`complete_model`) explicitly includes **"room floors and walls with all scheduled door openings"**, implying `floor_slabs` are necessary for acceptance.  

**Supported Rule:**  
- **`build_floor_slabs` must be executed before `publish`** to ensure all required components (`floor_slabs` + `walls_with_openings`) are present in the inventory.  

**Unresolved Cases:**  
- The trajectory did not test whether `floor_slabs` alone would suffice for publication (e.g., if walls were already present in starting_stock).  
- Alternative explanations (e.g., missing calibration steps like `calibrate_east_sheet` or `calibrate_west_sheet`) are not ruled out but are **untested** in this instance.  

**Applicability:**  
- This rule applies when the target deliverable includes room floors and the inventory lacks `floor_slabs`.  
- Reuse of `assembled_plan` and `room_boundaries` from starting_stock is valid but does not substitute for explicitly building `floor_slabs`.  

**Cited Evidence:**  
- Trajectory R04: `publish` failed despite having `walls_with_openings` but no `floor_slabs` (observation after step 5).  
- Work order target explicitly requires "room floors" as part of the `complete_model`.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: **Cut Openings in Walls After Extrusion and Positioning**

**Supported Rules**  
- To deliver `walls_with_openings`, **extrude_walls** must first generate `wall_solids` (observed in R05, step 1).  
- **resolve_door_positions** is required to determine opening locations before **cut_openings** can execute (observed in R05, steps 2–3).  
- **cut_openings** directly produces the required `walls_with_openings` output (observed in R05, step 3).  

**Applicability**  
This sequence applies when the starting inventory includes `wall_footprints` or `wall_network` (as in R05) but lacks `wall_solids` or `door_positions`.  

**Unresolved Cases**  
- No evidence confirms whether **extrude_walls** is strictly necessary if `wall_solids` already exist in the starting stock.  
- Alternative paths (e.g., reusing `wall_footprints` without extrusion) are not tested here.  

**Trajectory Evidence**  
- R05: `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish` succeeded with no voided candidates.  

**Observations**  
- The evidence rules out skipping **resolve_door_positions** or **extrude_walls** in this context.  
- Untested possibilities include whether `wall_solids` could be derived from other operations (e.g., `build_wall_footprints`).
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Wall Model Assembly

**Supported Rules**  
- To deliver `walls_with_openings`, **`cut_openings`** requires both **`wall_solids`** and **`door_positions`** as prerequisites.  
- The trajectory confirms that **`stitch_sheets` → `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints`** produces a `wall_network`, but this alone is insufficient to proceed to `build_wall_footprints` (step 6 failed irreversibly).  

**Applicability**  
- The failure at `build_wall_footprints` (step 6) suggests that **`wall_network`** must be combined with **`room_boundaries`** (via `trace_rooms`) or **`metric_mosaic`** to define valid wall footprints.  
- **`extrude_walls`** (producing `wall_solids`) and **`resolve_door_positions`** (producing `door_positions`) remain untested but are necessary for `cut_openings`.  

**Unresolved Cases**  
- The trajectory does not test whether **`trace_rooms`** (to generate `room_boundaries`) or **`build_floor_slabs`** (to anchor wall footprints) are required before `build_wall_footprints`.  
- Evidence rules out proceeding directly from `wall_network` to `build_wall_footprints` without additional spatial constraints.  

**Cited Trajectory**  
- **R06**: Failed at step 6 (`build_wall_footprints`) with `candidate_void`, confirming that the sequence up to `wall_network` is incomplete for wall model delivery.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Resolve Door Positions for Model Coordinates

**Supported Rule:**  
To deliver scheduled door positions in model coordinates (`door_positions`), the `resolve_door_positions` tool **must be executed** after establishing wall network topology (`wall_network`) and room boundaries (`room_boundaries`). This step is required to map openings to model coordinates, as evidenced by the failure in trajectory **R07** when `publish` was attempted without `door_positions` in the inventory.

**Applicability:**  
- **Inputs Required:** `wall_network` (from `weld_endpoints`) and `room_boundaries` (from `trace_rooms`).  
- **Output Produced:** `door_positions` (required for submission).  
- **Order Dependency:** `resolve_door_positions` must follow `weld_endpoints` and `trace_rooms` but precede `publish`.

**Observations from R07:**  
- The trajectory correctly executed `split_intersections`, `weld_endpoints`, and `trace_rooms`, producing `wall_network` and `room_boundaries`.  
- However, `resolve_door_positions` was **not invoked**, leaving `door_positions` absent from `available_outputs`.  
- The `publish` attempt failed due to missing `door_positions`, confirming this step is **non-negotiable** for task success.

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** No alternative tool produces `door_positions` (e.g., `cut_openings` or `calibrate_mosaic` do not generate this output).  
- **Untested:** Whether `resolve_door_positions` requires additional inputs (e.g., `wall_solids` or `door_openings` data) beyond `wall_network` and `room_boundaries`—this remains unresolved in the provided evidence.

**Action Plan for Future Tasks:**  
Execute `resolve_door_positions` immediately after `weld_endpoints` and `trace_rooms` to ensure `door_positions` is in the inventory before calling `publish`. Reuse existing `wall_network` and `room_boundaries` outputs to avoid redundant processing.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Floor Slab Construction Workflow

**Supported Rule:**  
To deliver `floor_slabs` for enclosed rooms, execute `build_floor_slabs` **after** completing `trace_rooms` and `build_wall_footprints`. This ensures room boundaries and wall footprints are defined before generating slabs.

**Applicability:**  
- **Required Precedence:** `trace_rooms` (produces `room_boundaries`) and `build_wall_footprints` (produces `wall_footprints`) must be completed before `build_floor_slabs`.  
- **Inventory Check:** Confirm `room_boundaries` and `wall_footprints` are present in `available_outputs` before invoking `build_floor_slabs`.

**Observations from Trajectory R08:**  
- The failed submission occurred because `floor_slabs` were never generated.  
- `build_wall_footprints` was executed (producing `wall_footprints`), but `build_floor_slabs` was omitted.  
- `trace_rooms` successfully produced `room_boundaries`, which is a prerequisite for slab generation.

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** No need for `calibrate_east_sheet`/`calibrate_west_sheet` or `metric_mosaic` in this workflow (not in starting_stock or required for `floor_slabs`).  
- **Untested:** Whether `split_axes` or `wall_network` are required for `build_floor_slabs` (not explicitly confirmed here).  

**Alternative Explanations:**  
- The failure might also stem from missing dependencies in `starting_stock` (e.g., no `room_boundaries` initially), but `trace_rooms` was executed, resolving this.  

**Action Plan for Future Tasks:**  
1. Use `inspect` to verify `room_boundaries` and `wall_footprints` are present.  
2. Execute `build_floor_slabs` to generate the required output.  
3. Submit via `publish` only when `floor_slabs` is in `available_outputs`.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Completion Workflow

**Supported Rule:**  
To deliver a complete floor-plan model (`complete_model`), **build floor slabs** and **generate walls with openings** using the sequence:  
1. `extrude_walls` (to create `wall_solids`)  
2. `cut_openings` (using `door_positions` to produce `walls_with_openings`)  

**Applicability:**  
- Observed in trajectory **R09**: Floor slabs (`floor_slabs`) were built (step 5), and door positions (`door_positions`) were resolved (step 6). However, **`walls_with_openings` was missing**, leading to a rejected publication (step 7).  
- The required `complete_model` likely depends on both `floor_slabs` **and** `walls_with_openings`, which were not fully realized in this instance.  

**Unresolved Cases:**  
- **Untested possibility**: Could `walls_with_openings` be generated without explicitly calling `extrude_walls`? (Not ruled out by evidence.)  
- **Evidence rules out**: Submitting without `walls_with_openings` (as seen in R09’s failed publication).  

**Alternative Explanations:**  
- The `wall_network` (produced by `weld_endpoints`) might implicitly include wall geometry, but the trajectory shows this alone was insufficient.  
- The `metric_mosaic` and `assembled_plan` in starting_stock may not directly contribute to wall solids or openings.  

**Actionable Insight:**  
Always confirm `walls_with_openings` exists before submission. If absent, infer the need for `extrude_walls` → `cut_openings` sequence.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Model Assembly Sequence

**Supported Rule**:  
When starting from an `assembled_plan` with `split_axes` and `wall_axes`, the following sequence reliably produces a `complete_model`:  
1. **Weld endpoints** to form a connected `wall_network`.  
2. **Trace rooms** to define `room_boundaries`.  
3. **Build floor slabs** and **construct wall footprints**.  
4. **Extrude walls** to create `wall_solids`.  
5. **Resolve door positions** and **cut openings** in `wall_solids` to produce `walls_with_openings`.  
6. **Publish** when all artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are confirmed.  

**Applicability**:  
This sequence was validated in trajectory **R10** (instance FP12) with starting_stock including `assembled_plan`, `split_axes`, and `wall_axes`. The steps were executed in order, consuming 7 work units and 8 calls.  

**Unresolved Cases**:  
- No evidence rules out reordering steps like `trace_rooms` and `weld_endpoints`.  
- Alternative paths (e.g., calibrating fragments first) were not tested in this instance.  

**Observations**:  
- `weld_endpoints` and `trace_rooms` depend on `split_axes`/`wall_axes` being already processed.  
- `cut_openings` requires prior `resolve_door_positions` and `wall_solids`.  

**Caveat**:  
A single trajectory cannot confirm universal dependencies. Other instances may require calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) if `metric_mosaic` is missing.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Wall Opening Workflow

**Supported Rules**  
- To produce `walls_with_openings`, the sequence **`extrude_walls` → `resolve_door_positions` → `cut_openings`** is required.  
- `resolve_door_positions` depends on `wall_solids` (output of `extrude_walls`) to locate openings in model coordinates.  

**Applicability**  
- Observed in **R11**: Attempting `resolve_door_positions` without prior `extrude_walls` caused irreversible failure (candidate voided).  
- Confirmed inventory in R11 included `assembled_plan`, `metric_mosaic`, and `source_sheets`, but not `wall_solids` or `door_positions`.  

**Unresolved Cases**  
- No evidence confirms whether `resolve_door_positions` requires `wall_network` (from `weld_endpoints`) or if `wall_network` is sufficient for `extrude_walls`.  
- Alternative paths (e.g., reordering `split_intersections` or `weld_endpoints`) remain untested.  

**Citations**  
- Trajectory R11: `resolve_door_positions` failed at step 4 after `weld_endpoints` (step 3), indicating missing dependency on `wall_solids`.  
- Required outputs for `cut_openings` (step 5) are not present in the final inventory.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Room Boundaries First**: `trace_rooms` must precede wall and floor construction to define spatial boundaries. Observed in trajectory R12 (step 1), where room boundaries were generated before building floor slabs or walls.  
2. **Sequential Wall Processing**:  
   - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` is a valid sequence for creating walls with openings. Confirmed in R12 (steps 3–6), where wall footprints were built, extruded into solids, door positions resolved, and openings cut.  
3. **Publishing Condition**: Submission via `publish` requires `floor_slabs` and `walls_with_openings` in inventory. R12 succeeded (step 7) after these outputs were confirmed.  

**Applicability**  
- This sequence applies when starting stock includes `assembled_plan`, `wall_network`, and `split_axes` (as in R12).  
- Assumes no prior calibration of fragments (`stitch_sheets`, `calibrate_*`) is needed, as these were already in starting_stock.  

**Unresolved Cases**  
- **Alternative Paths**: Could `extrude_walls` be skipped if `wall_footprints` are sufficient? Untested; R12’s success does not rule this out.  
- **Calibration Dependency**: Starting_stock included `metric_mosaic`, but no calibration steps were reused. Unclear if calibration is optional here.  

**Trajectory Evidence**  
- R12 successfully used the above sequence with 6 calls (excluding inspection).  
- No irreversible failures observed; all operations completed without voiding the candidate.  

**Preserved Alternatives**  
- Reordering `resolve_door_positions` and `extrude_walls` might be possible if door data is precomputed.  
- `stitch_sheets` could be required if fragments are uncalibrated, but this case did not test it.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Wall Model Assembly Workflow

**Supported Rule**:  
To deliver `walls_with_openings`, the sequence **build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings** is required. This chain produces intermediate outputs (`wall_footprints`, `wall_solids`, `door_positions`) that enable the final cut operation. The trajectory confirms this sequence successfully generates the target output with no irreversible failures.

**Applicability**:  
- **Starting Stock**: Must include `wall_axes`, `wall_network`, and `assembled_plan` (as in R13).  
- **Dependencies**: `resolve_door_positions` requires prior wall geometry (`wall_solids` from `extrude_walls`).  
- **Submission**: Only valid after `walls_with_openings` is confirmed in `available_outputs`.

**Unresolved Cases**:  
- **Untested Possibilities**: Could `build_wall_footprints` be replaced by reusing `wall_network` from starting_stock? (Not ruled out; trajectory does not test this.)  
- **Evidence-Ruled Out**: Reusing `wall_footprints` from starting_stock is invalid (trajectory explicitly runs `build_wall_footprints` despite `wall_network` being present, implying distinct roles).  

**Trajectory Reference**:  
- **R13** confirms the sequence works with 4 processing calls and 8 work units.  
- Alternative paths (e.g., skipping `resolve_door_positions`) are untested and may fail due to missing door-position data for `cut_openings`.  

**Note**: This rule applies to this instance’s configuration. Other instances may require different workflows due to variant starting_stock or tool behaviors.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Door Position Calibration Workflow

**Supported Rules:**
- To deliver `door_positions`, the `resolve_door_positions` tool must be executed explicitly. This step was omitted in trajectory R14, leading to publication failure despite completing wall-related operations (`extrude_walls`, `build_wall_footprints`).
- The presence of `wall_solids` (produced by `extrude_walls`) is a prerequisite for `resolve_door_positions`, as door positions depend on finalized wall geometry.

**Applicability:**
- Required for tasks targeting `door_positions` (e.g., "Door-position table").
- Must follow wall solidification steps (`extrude_walls`) and precede publication.

**Unresolved Cases:**
- **Untested possibility:** Whether `resolve_door_positions` requires additional inputs beyond `wall_solids` (e.g., `room_boundaries` or `split_axes`).
- **Evidence rules out:** The assumption that wall footprints or axes alone (without `wall_solids`) suffice for door positioning.

**Observations from R14:**
- `resolve_door_positions` was never called, even though `wall_solids` existed in the inventory after step 5.
- Publication failed because `door_positions` were absent, confirming the tool's necessity.

**Alternative Explanations:**
- The agent might have conflated `wall_axes` or `split_axes` with `wall_solids` as sufficient for door positioning, but this is invalid per the tool's description.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Room Floor Slab Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms, **weld wall endpoints** to form a connected wall network (`wall_network`), then **trace rooms** to identify boundaries (`room_boundaries`), and finally **build floor slabs** using these boundaries. Submission is valid once `floor_slabs` is confirmed in inventory.

**Applicability:**  
This sequence is supported by trajectory **R15**, where `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish` succeeded with no voided candidates. The starting inventory included prerequisites like `wall_axes` and `assembled_plan`, which likely enabled these steps.

**Unresolved Cases:**  
- Untested: Could `trace_rooms` be bypassed if `room_boundaries` are already present in starting_stock?  
- Evidence rules out: Repeating `weld_endpoints` or `trace_rooms` after their outputs are confirmed would void the candidate (per processing single-use rules).  

**Alternative Explanations:**  
Other workflows (e.g., using `split_intersections` before `weld_endpoints`) might achieve the same result but were not tested here. This rule applies only to the observed conditions in **R15**.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Generate Floor Slabs After Wall Processing**

**Supported Rule**:  
To deliver `floor_slabs` for enclosed rooms, execute `build_floor_slabs` **after** completing wall-related processing steps (`extrude_walls`, `resolve_door_positions`, `cut_openings`).  

**Applicability**:  
- Observed in trajectory **R16**: The steps `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` were completed, but `build_floor_slabs` was never called. The inventory lacked `floor_slabs` when `publish` was attempted, causing rejection.  
- The `starting_stock` included `room_boundaries`, which is a prerequisite for `build_floor_slabs` (implied by the target "Deliver the floor slab for every enclosed room").  

**Unresolved Cases**:  
- **Untested possibility**: Could `build_floor_slabs` require additional inputs not present in `starting_stock` (e.g., explicit room geometry)?  
- **Evidence rules out**: No need to calibrate fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or stitch sheets (`stitch_sheets`) for this task, as `assembled_plan` was already in `starting_stock`.  

**Alternative Explanations**:  
- The failure might also stem from missing room boundary validation, but `room_boundaries` was explicitly listed in `starting_stock`, so this is unlikely.  

**Trajectory Reference**:  
- **R16**: Steps 1–4 completed wall processing but omitted `build_floor_slabs`, leading to missing `floor_slabs` at submission.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: `Cut Openings After Resolving Door Positions`

**Supported Rule**:  
To deliver a complete floor-plan model with scheduled door openings, **`cut_openings` must be executed after `resolve_door_positions`** to produce `walls_with_openings`, which is required for the `complete_model` deliverable.  

**Applicability**:  
- Observed in trajectory **R17**:  
  - `resolve_door_positions` (step 7) produced `door_positions`, but **`cut_openings` was not executed**, leaving `walls_with_openings` ungenerated.  
  - The final `publish` attempt failed, implying the deliverable required `walls_with_openings` (or its absence invalidated the model).  

**Untested Possibility vs. Evidence-Ruled-Out Cases**:  
- **Untested**: Whether `cut_openings` could be omitted if `door_positions` alone suffice for the deliverable (not confirmed here).  
- **Ruled Out**: Reusing `wall_solids` without `cut_openings` satisfies the requirement for door openings (evidence shows this fails).  

**Alternative Explanations**:  
- The failure might stem from missing `floor_slabs` or `room_boundaries`, but these were confirmed in the inventory before `publish`.  
- The `complete_model` might require additional untested steps (e.g., `build_wall_footprints` or `trace_rooms`), but these were completed in R17.  

**Actionable Insight**:  
In future tasks, ensure `cut_openings` follows `resolve_door_positions` to satisfy dependencies for door openings in the final model.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Wall Opening Preparation Workflow

**Supported Rule:**  
To deliver `walls_with_openings`, perform the sequence:  
1. `build_wall_footprints` (requires no input, produces `wall_footprints`)  
2. `extrude_walls` (requires `wall_footprints`, produces `wall_solids`)  
3. `resolve_door_positions` (requires `assembled_plan`/`split_axes`, produces `door_positions`)  
4. `cut_openings` (requires `wall_solids` and `door_positions`, produces `walls_with_openings`).  

**Applicability:**  
- Confirmed by trajectory **R18**, where this sequence succeeded with `walls_with_openings` as the target.  
- Starting stock included `wall_network` and `split_axes`, but `build_wall_footprints` was explicitly executed, indicating it is not redundant even with existing wall data.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `extrude_walls` could bypass `build_wall_footprints` if `wall_footprints` were already present (not tested here).  
- **Ruled Out:** No need for `stitch_sheets`, `calibrate_mosaic`, or `trace_rooms` in this specific workflow (not required for `walls_with_openings`).  

**Limitations:**  
- A single example cannot confirm this is the *only* valid sequence. Alternative paths (e.g., using `wall_network` directly) remain plausible but untested.  
- Dependencies on `assembled_plan`/`split_axes` for `resolve_door_positions` are assumed valid here but could require further validation.  

**Cited Evidence:**  
- Trajectory **R18** (success with the above steps).  
- Starting stock included `split_axes` and `assembled_plan`, which were prerequisites for `resolve_door_positions`.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Generate Wall Openings for Complete Model**

**Supported Rules:**  
- To deliver `complete_model` (room floors + walls with door openings), **`cut_openings`** must be executed **after** `extrude_walls` (to generate `wall_solids`) and `resolve_door_positions` (to obtain `door_positions`).  
- The sequence `extrude_walls → resolve_door_positions → cut_openings` is valid and sufficient when `floor_slabs` and `wall_network` are already in starting_stock.  

**Applicability:**  
- This rule applies when `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) are required inputs for `cut_openings`.  
- Confirmed by trajectory **R19**, where these steps succeeded with no voided candidates.  

**Unresolved Cases:**  
- Untested possibilities: Could `resolve_door_positions` be reordered with `split_intersections` or `weld_endpoints`?  
- Evidence rules out: Repeating `build_wall_footprints` or recalibrating sheets (e.g., `calibrate_east_sheet`) as they were already in starting_stock.  

**Alternative Explanations:**  
- Other sequences (e.g., `resolve_door_positions` before `extrude_walls`) might work if `door_positions` depend on pre-extruded walls, but this was not tested here.  

**Cited Trajectory:** R19 (success).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor-Plan Model Completion

**Supported Rules:**  
1. **Wall Footprint Construction → Wall Extrusion → Door Positioning → Opening Cut → Publication**  
   - *Observations (Trajectory R20):*  
     - `build_wall_footprints` was required to generate `wall_footprints` before `extrude_walls` could produce `wall_solids`.  
     - `resolve_door_positions` (producing `door_positions`) and `cut_openings` (producing `walls_with_openings`) were necessary to finalize wall geometry with scheduled openings.  
     - `publish` was executed only after `walls_with_openings` and `floor_slabs` (already in `starting_stock`) were confirmed.  

2. **Reuse of Pre-Existing Outputs**  
   - *Observations:*  
     - `floor_slabs` and `metric_mosaic` were in `starting_stock` and not rebuilt, avoiding redundant processing.  
     - `wall_network` and `split_axes` were present but not modified, indicating they were not required for the deliverable.  

**Unresolved Cases:**  
- **Alternative Sequences:** The evidence does not rule out reordering `resolve_door_positions` and `cut_openings` if `door_positions` were derived from earlier steps (e.g., `wall_axes`).  
- **Redundancy Checks:** It is untested whether `build_wall_footprints` is strictly necessary if `wall_network` could directly feed into `extrude_walls`.  

**Applicability:**  
- This rule applies to tasks requiring `complete_model` with `walls_with_openings` and `floor_slabs`, assuming `starting_stock` includes foundational outputs like `assembled_plan` and `wall_network`.  

**Cited Trajectory:**  
- R20: Steps 1–5 confirm the sequence `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.
</trajectory_skill>