<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rule:**  
To generate `door_positions` for a floor plan, the sequence `extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions` is effective when starting from an `assembled_plan` (already in inventory). This workflow produces the required `door_positions` output, enabling submission via `publish`.

**Applicability:**  
- **Inputs:** Requires `assembled_plan` (preloaded) and sufficient work units (≥7 units in this case).  
- **Ordering:** The steps must process wall geometry into a network (`wall_network`) before resolving door positions.  
- **Inventory Check:** Intermediate outputs (`wall_axes`, `split_axes`, `wall_network`) must be confirmed before `resolve_door_positions`.

**Unresolved Cases:**  
- **Untested Possibilities:** Could `split_intersections` or `weld_endpoints` be skipped if the input `assembled_plan` already contains a resolved wall network?  
- **Evidence-Ruled-Out Cases:** The trajectory explicitly used `calibrate_mosaic` first, but this step does not directly contribute to `door_positions`. Its inclusion may be optional or context-dependent (e.g., for later tasks).  

**Observations:**  
- Trajectory **R01** successfully used the above sequence with `assembled_plan` and `source_sheets` in starting_stock.  
- No failure occurred during the workflow, but alternative paths (e.g., skipping `split_intersections`) remain untested.  

**Preserved Alternatives:**  
- `calibrate_mosaic` might be unnecessary for door-position tasks if `assembled_plan` is already metricized.  
- Reordering steps like `weld_endpoints` before `split_intersections` could be valid but was not tested here.  

This skill is provisional and context-bound to the `assembled_plan` starting state.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Room Floor Slab Fabrication Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms (target: `floor_slabs`), the following sequence is effective when starting with `assembled_plan` and `metric_mosaic` in inventory:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to resolve junctions.  
3. **Weld endpoints** (`weld_endpoints`) to form a connected wall network (`wall_network`).  
4. **Build wall footprints** (`build_wall_footprints`) to establish base geometry.  
5. **Trace rooms** (`trace_rooms`) to identify enclosed boundaries (`room_boundaries`).  
6. **Build floor slabs** (`build_floor_slabs`) using room boundaries as input.  
7. **Publish** once `floor_slabs` is confirmed in inventory.  

**Applicability:**  
This workflow applies when `assembled_plan` and `metric_mosaic` are pre-existing (as in starting_stock for FP06-R02). It assumes no prior wall network or room boundaries.  

**Unresolved Cases:**  
- Untested: Whether alternative sequences (e.g., `weld_endpoints` before `split_intersections`) could achieve the same result.  
- Evidence rules out: Directly building floor slabs without first tracing rooms (`trace_rooms` is required to generate `room_boundaries` as input).  

**Trajectory Evidence:**  
- FP06-R02 successfully completed all steps in this order, with `floor_slabs` confirmed at step 6.  
- No conflicts in inventory reuse (e.g., `assembled_plan` and `metric_mosaic` were unused in processing but available).  

**Alternative Explanations Preserved:**  
Other workflows might exist if starting_stock includes `wall_network` or `room_boundaries` directly. This rule is provisional and context-dependent on initial inventory.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: **Build Floor Slabs for Complete Model Delivery**

**Observations from Trajectory R03**  
- The `publish` action failed despite completing wall-related steps (`walls_with_openings`, `wall_solids`, etc.), indicating the deliverable `complete_model` requires **floor slabs** (produced by `build_floor_slabs`).  
- The `starting_stock` included `assembled_plan` and `metric_mosaic` but **not** `floor_slabs`, which were never generated in the trajectory.  
- The absence of `floor_slabs` in the final inventory (`available_outputs`) directly correlates with the `publication_rejected` outcome.  

**Supported Rule**  
To fulfill a `complete_model` deliverable requiring **both floors and walls with openings**, the `build_floor_slabs` operation **must be executed**. This step was omitted in R03, leading to task failure.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Ruled out**: Reusing `assembled_plan` or `metric_mosaic` as substitutes for `floor_slabs` (no evidence supports this).  
- **Untested**: Whether `floor_slabs` could be derived from `source_sheets` (not explicitly confirmed or denied by the trajectory).  

**Alternative Explanations**  
- The `assembled_plan` might implicitly include floor data, but the trajectory’s failure suggests explicit `floor_slabs` are required for publication.  
- The task might allow partial delivery (e.g., walls only), but the `target` explicitly demands **room floors and walls**.  

**Applicability**  
This rule applies to work orders where the deliverable explicitly requires `complete_model` and the starting inventory lacks `floor_slabs`. Trajectory R03 (ID: `FP06-R03`) confirms this dependency.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: **Extrude Walls Before Cutting Openings**

**Supported Rules:**
- To produce `walls_with_openings`, **`extrude_walls` must be executed first** to generate `wall_solids` from `wall_footprints` (starting_stock). This is required because `cut_openings` depends on `wall_solids` and `door_positions` (produced by `resolve_door_positions`).
- **`resolve_door_positions` is necessary** to locate openings in model coordinates before cutting them.

**Applicability:**
- Observed in trajectory **R04**: The attempt to publish failed because `walls_with_openings` was missing. The inventory included `wall_footprints` (starting_stock) but not `wall_solids`, indicating `extrude_walls` was not executed.
- The trajectory confirms that **`extrude_walls` is a prerequisite** for `cut_openings`.

**Unresolved Cases:**
- **Untested possibility**: Could `trace_rooms` or `build_floor_slabs` be deferred until after `cut_openings`? The evidence does not rule this out, but the required output (`walls_with_openings`) depends on wall geometry, which may require prior extrusion.
- **Alternative explanation**: If `wall_solids` were already present in starting_stock (e.g., via prior processing), `extrude_walls` might be skipped. However, the starting_stock explicitly lists `wall_footprints`, not `wall_solids`.

**Key Observations:**
- Trajectory **R04** failed to execute `extrude_walls`, leaving `wall_solids` unproduced. This blocked `cut_openings` and subsequent submission.
- The evidence **rules out** the possibility of cutting openings without first extruding walls.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Model Construction with Openings

**Supported Rule:**  
To deliver `walls_with_openings`, the following sequence is required:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to handle crossings.  
3. **Weld endpoints** (`weld_endpoints`) to form a connected wall network.  
4. **Build wall footprints** (`build_wall_footprints`) to create base geometry.  
5. **Extrude walls** (`extrude_walls`) to generate full-height solids.  
6. **Resolve door positions** (`resolve_door_positions`) to locate openings.  
7. **Cut openings** (`cut_openings`) to finalize the wall model.  

**Applicability:**  
- This sequence was confirmed in trajectory **R05** (observed steps 1–7).  
- Starting inventory included `assembled_plan`, `metric_mosaic`, and `source_sheets`, but only `assembled_plan` was indirectly relevant (as input to earlier unshown steps).  

**Unresolved Cases:**  
- **Untested possibilities:** Could `split_intersections` or `weld_endpoints` be skipped if wall axes are pre-aligned?  
- **Evidence rules out:** Reusing `wall_solids` from prior steps (e.g., skipping `extrude_walls`) fails, as `walls_with_openings` requires fresh extrusion after `resolve_door_positions`.  

**Alternative Explanations:**  
- The `metric_mosaic` and `source_sheets` in starting_stock were unused here, suggesting they may be optional for this deliverable.  
- Reordering steps like `build_wall_footprints` before `weld_endpoints` is untested but plausible if wall network topology is pre-defined.  

**Note:** This rule is provisional and based on a single trajectory. Always verify dependencies with `inspect` before assuming irreversibility.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Door Position Calibration Workflow

**Supported Rule:**  
To deliver door positions in model coordinates, the `resolve_door_positions` tool **must be executed after extrude_walls** to generate the required `door_positions` output. This is confirmed by trajectory **R06**, where the failed publication occurred because `door_positions` was never produced despite completing `extrude_walls` (which generates `wall_solids`). The `resolve_door_positions` tool was not called, leaving the required output missing.

**Applicability:**  
- **Inputs required:** `wall_solids` (produced by `extrude_walls`) and scheduled openings data (implied by the task context).  
- **Order dependency:** `resolve_door_positions` must follow `extrude_walls` but precede `publish`.  

**Unresolved Cases:**  
- The trajectory does not confirm whether `resolve_door_positions` depends on other intermediate outputs (e.g., `wall_network` or `room_boundaries`).  
- Alternative paths (e.g., using `wall_axes` or `split_axes` directly) are not tested and remain plausible but unverified.  

**Evidence:**  
- In **R06**, `extrude_walls` completed successfully, but `resolve_door_positions` was omitted, leading to the absence of `door_positions` when `publish` was called.  
- The `inspect` tool could clarify dependencies, but it was not used in this trajectory.  

**Actionable Insight:**  
Include `resolve_door_positions` immediately after `extrude_walls` to ensure `door_positions` is available for submission. Reordering steps like `cut_openings` or `build_wall_footprints` may not affect this critical path.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Build Floor Slabs After Wall Footprints for Room Floors**

**Observed Conditions (from R07):**  
- The trajectory successfully executed `split_intersections`, `weld_endpoints`, and `build_wall_footprints`, producing `wall_network` and `wall_footprints`.  
- The `publish` step failed because the required output `floor_slabs` was not in the confirmed inventory.  
- The starting stock included `assembled_plan`, `metric_mosaic`, and `wall_axes`, but these alone were insufficient for submission.  

**Supported Rule:**  
- To deliver room floors, **`build_floor_slabs` must be executed after `build_wall_footprints`** to generate the required `floor_slabs` artifact.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** The inventory state after `build_wall_footprints` (including `wall_footprints`, `wall_network`, and prior outputs) is insufficient for submission without `floor_slabs`.  
- **Untested:** Whether additional preprocessing (e.g., `trace_rooms` to define room boundaries) is required before `build_floor_slabs`—the trajectory did not test this.  

**Alternative Explanations Preserved:**  
- The failure might stem from missing room boundary data, but the trajectory does not confirm this.  
- The `floor_slabs` operation might depend on uncalibrated metrics (e.g., `east_metric`/`west_metric`), but these were not explicitly tested in this instance.  

**Applicability:**  
This rule applies to tasks requiring `floor_slabs` when `wall_footprints` are confirmed but `floor_slabs` are absent. Further testing is needed to validate dependencies like room boundary definition.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: **Deliver walls_with_openings via wall_solids and door_positions**

**Supported Rules**  
- To achieve `walls_with_openings`, **`cut_openings`** requires **`wall_solids`** (from `extrude_walls`) and **`door_positions`** (from `resolve_door_positions`).  
- The trajectory confirms that `trace_rooms` fails without prior `wall_network` (produced by `weld_endpoints`), but this does not directly contribute to `walls_with_openings`.  

**Applicability**  
- **Mandatory steps**:  
  1. `extrude_walls` (to generate `wall_solids`).  
  2. `resolve_door_positions` (to locate openings in model coordinates).  
  3. `cut_openings` (to finalize `walls_with_openings`).  
- **Optional but recommended**: `stitch_sheets` and `calibrate_mosaic` (for assembling and calibrating the plan).  

**Unresolved Cases**  
- Whether `trace_rooms` or `build_wall_footprints` are necessary for `extrude_walls` (not tested in this trajectory).  
- Whether `split_axes` or `wall_axes` are strictly required for `wall_network` (confirmed in the trajectory but not directly tied to `walls_with_openings`).  

**Evidence**  
- Trajectory **R08** failed at `trace_rooms` due to missing prerequisites for `walls_with_openings` (no `wall_solids` or `door_positions`).  
- The required output `walls_with_openings` is only producible via `cut_openings`, which depends on `wall_solids` and `door_positions`.  

**Untested Possibility**  
- Could `extrude_walls` be skipped if `wall_footprints` (from `build_wall_footprints`) suffice for `cut_openings`? (Not ruled out by this trajectory.)
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: **Generate Wall Solids and Cut Openings for Complete Model**

**Observations from Trajectory R09:**  
- The task failed at submission (`publication_rejected`) despite producing `floor_slabs` and intermediate wall-related outputs (`wall_network`, `wall_footprints`).  
- Key missing outputs for `complete_model` include `walls_with_openings`, which requires:  
  1. **`extrude_walls`** (to generate `wall_solids` from `wall_network`/`wall_footprints`).  
  2. **`cut_openings`** (to carve scheduled openings into `wall_solids`, producing `walls_with_openings`).  

**Supported Rules:**  
- **Necessity of `extrude_walls` and `cut_openings`:** The failure implies these steps are required to fulfill the `complete_model` target, as `walls_with_openings` was not in the final inventory.  
- **Order Dependency:** `extrude_walls` must precede `cut_openings` (as `cut_openings` requires `wall_solids` as input).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** Using `build_wall_footprints` alone (or `wall_network`) suffices for walls. The failed submission suggests this is insufficient without `walls_with_openings`.  
- **Untested:** Whether `extrude_walls` can be omitted if `wall_footprints` are modified directly (e.g., via alternative processing).  

**Alternative Explanations Preserved:**  
- The `publication_rejected` outcome might also stem from missing calibration steps (e.g., `calibrate_east_sheet`/`calibrate_west_sheet`), but these were in the starting_stock.  
- The `trace_rooms` output (`room_boundaries`) was present, but its role in the final model is unclear.  

**Applicability:**  
This skill applies to tasks requiring `walls_with_openings` in the deliverable. Future trajectories should prioritize `extrude_walls` → `cut_openings` after wall footprint/network generation.  

**Cited Trajectory:** R09 (failed submission due to missing `walls_with_openings`).
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Completion Sequence

**Supported Rule**:  
When the required output is `complete_model` (rooms with floors and walls including door openings), and the starting inventory includes `wall_solids` (from prior extrusion), the sequence **resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs → publish** is sufficient to complete the task. This leverages existing `wall_solids` and adds door openings, room boundaries, and floors.

**Applicability**:  
- **Observations**: In trajectory R10, `wall_solids` were already in starting_stock, so `extrude_walls` was unnecessary. The steps `resolve_door_positions` and `cut_openings` added door openings to walls, `trace_rooms` defined room boundaries, and `build_floor_slabs` completed the model. Submission succeeded with these steps.  
- **Confirmed Inventory**: All required artifacts (`walls_with_openings`, `room_boundaries`, `floor_slabs`) were present before `publish`.

**Unresolved Cases**:  
- **Untested Possibility**: Could `trace_rooms` be deferred until after `build_floor_slabs`? (Not tested here; this trajectory executed `trace_rooms` first.)  
- **Alternative Paths**: Other sequences (e.g., reordering `cut_openings` and `trace_rooms`) might also work, but this example does not confirm or rule them out.  

**Evidence Rules Out**:  
- Repeating `extrude_walls` (as `wall_solids` were already present in starting_stock).  
- Submitting before `build_floor_slabs` (as `floor_slabs` were explicitly required for `complete_model`).  

**Cited Trajectory**: R10 (success).
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Wall Model Construction with Openings

**Supported Rules**  
1. **Sequential Processing Dependency**:  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`  
   *Observations (R11):* These steps were executed in order, producing `walls_with_openings` (required output) and confirming that wall geometry and openings depend on prior axis-splitting, endpoint-welding, and footprint-extrusion.  

2. **Input Availability for Cut Openings**:  
   - `resolve_door_positions` must precede `cut_openings` to ensure door coordinates are resolved before modifying wall solids.  
   *Observations (R11):* `door_positions` was generated before `cut_openings`, enabling accurate openings in `wall_solids`.  

3. **Submission Triggers**:  
   - `publish` is valid only when `walls_with_openings` is confirmed in inventory.  
   *Observations (R11):* Submission succeeded after `walls_with_openings` was produced (step 6).  

**Applicability**  
- This sequence applies to tasks requiring wall solids with openings, given starting_stock includes `assembled_plan`, `wall_axes`, and `metric_mosaic`.  

**Unresolved Cases**  
- **Alternative Orders**: Could `trace_rooms` or `build_floor_slabs` be interleaved without conflict? (Not tested here.)  
- **Redundancy**: Are `split_intersections` and `weld_endpoints` strictly required, or could `wall_network` be derived differently? (Evidence rules out reusing `wall_axes` directly for extrusion.)  

**Cited Trajectory**  
- R11: Steps 1–7 confirm the workflow, with `walls_with_openings` as the terminal success condition.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Floor Slab Delivery Workflow  
**Instance ID:** FP06  
**Trajectory Evidence:** R12  

**Supported Rules:**  
- To deliver floor slabs for enclosed rooms, **weld_endpoints** (wall_network) and **build_wall_footprints** are required前置 steps to define structural boundaries.  
- **trace_rooms** must be executed after wall footprints to generate *room_boundaries*, which are necessary inputs for **build_floor_slabs**.  
- The presence of *assembled_plan* and *metric_mosaic* in starting_stock confirms calibration and stitching are already complete, bypassing fragment-specific calibration steps (e.g., calibrate_east_sheet, calibrate_west_sheet).  

**Applicability:**  
- This sequence applies when the starting inventory includes *assembled_plan*, *split_axes*, and *wall_axes* (as in R12).  
- **build_floor_slabs** is the final processing step before submission, requiring *room_boundaries* and *wall_footprints* in the inventory.  

**Unresolved Cases:**  
- **Untested Possibility:** Could *extrude_walls* or *cut_openings* be bypassed if door positions are not required? (No evidence in R12.)  
- **Ruled Out:** Calibration of individual fragments (east/west sheets) is unnecessary here, as *metric_mosaic* is already present.  

**Observation Citations:**  
- R12 steps 1–4 confirm the workflow: `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs`.  
- Submission via **publish** succeeded only after *floor_slabs* was in the inventory (step 4).  

**Note:** This rule is provisional and context-dependent; alternative paths may exist for variants of FP06.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Resolve Door Positions Before Publication

**Supported Rules:**  
- To deliver `door_positions`, the `resolve_door_positions` tool must be executed **after** generating `wall_solids` (via `extrude_walls`).  
- Publication (`publish`) requires all required outputs (`door_positions`) to be in the confirmed inventory.  

**Applicability:**  
- Observed in trajectory **R13**: After `extrude_walls` produced `wall_solids`, the team attempted `publish` but failed because `door_positions` were missing.  
- The `resolve_door_positions` tool (producing `door_positions`) was not executed in this trajectory, confirming it is a **required missing step** for task success.  

**Unresolved Cases:**  
- No evidence confirms whether `resolve_door_positions` depends on prior steps like `weld_endpoints` or `build_wall_footprints`.  
- Alternative explanations (e.g., `door_positions` derived from `split_axes` or `wall_axes`) are **untested** and cannot be ruled out yet.  

**Key Observations:**  
- Trajectory R13 failed because `door_positions` were never generated.  
- The evidence **rules out** direct publication without `door_positions`.  
- A single example (R13) cannot establish an "always" rule for tool ordering.  

**Actionable Insight:**  
Include `resolve_door_positions` immediately after `extrude_walls` to ensure `door_positions` are available for `publish`.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Floor-Plan Model Assembly Workflow

**Supported Rules:**  
- **Order of Operations:** To deliver a complete floor-plan model with rooms, walls, and door openings:  
  1. **Weld wall endpoints** (`weld_endpoints`) to form a connected wall network.  
  2. **Build wall footprints** (`build_wall_footprints`) and **extrude walls** (`extrude_walls`) to generate full-height wall solids.  
  3. **Resolve door positions** (`resolve_door_positions`) using wall solids, then **cut openings** (`cut_openings`) to finalize wall geometry.  
  4. **Trace room boundaries** (`trace_rooms`) to identify enclosed spaces, followed by **building floor slabs** (`build_floor_slabs`) using room boundaries.  
  5. **Publish** (`publish`) only when all required artifacts (`walls_with_openings`, `floor_slabs`, `room_boundaries`) are confirmed in inventory.  

**Applicability:**  
- This sequence was successful in **trajectory R14** (instance FP06), where starting_stock included `assembled_plan`, `split_axes`, and `wall_axes`. Reusing existing outputs (e.g., `assembled_plan`, `metric_mosaic`) and processing only missing steps (e.g., `weld_endpoints`, `build_wall_footprints`) minimized calls.  

**Unresolved Cases:**  
- **Alternative dependencies:** Could `trace_rooms` precede `cut_openings` if room boundaries are independent of door positions? Not tested here.  
- **Untested possibilities:** Could `stitch_sheets` or `calibrate_mosaic` be required if `assembled_plan` were missing? Evidence rules out this need in this instance but does not generalize.  

**Observations from R14:**  
- All steps completed without voiding the candidate. Submission succeeded after confirming `walls_with_openings`, `floor_slabs`, and `room_boundaries`.  
- Work units decreased predictably (12 → 5), and no redundant processing was attempted.  

**Limitations:**  
- A single trajectory cannot confirm universal rules (e.g., "always reorder `trace_rooms` before `cut_openings`"). Alternative workflows may exist depending on starting_stock and deliverable requirements.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: **Build Floor Slabs for Enclosed Rooms**

**Supported Rules:**  
- To deliver `floor_slabs`, the `build_floor_slabs` tool must be executed **after** `wall_solids` and `room_boundaries` are confirmed in the inventory.  
- The `publish` tool will reject submission if `floor_slabs` is missing, even if other artifacts like `walls_with_openings` or `metric_mosaic` are present.  

**Applicability:**  
- Observed in **trajectory R15**: The agent failed to call `build_floor_slabs` (which produces `floor_slabs`), leading to a rejected `publish` attempt despite completing `cut_openings` and other steps.  
- The starting inventory included `wall_network` and `assembled_plan`, but `room_boundaries` (required for `build_floor_slabs`) were not explicitly confirmed in the observations.  

**Unresolved Cases:**  
- **Untested possibility**: Could `build_floor_slabs` be triggered automatically if `room_boundaries` are inferred from `wall_network`?  
- **Evidence rules out**: No other tool in the inventory produces `floor_slabs`; `build_floor_slabs` is the only required operation for this deliverable.  

**Alternative Explanations:**  
- The agent may have assumed `room_boundaries` were already derived from `wall_network` (not explicitly stated in the starting_stock).  
- The failure to call `build_floor_slabs` may stem from a misinterpretation of dependencies (e.g., conflating `wall_network` with `room_boundaries`).  

**Cited Trajectory:** R15 (observed rejection of `publish` due to missing `floor_slabs`).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules:**  
1. **Extrude walls** (`extrude_walls`) to generate `wall_solids` before cutting openings. This step is required if `wall_solids` are not in the starting inventory.  
2. **Resolve door positions** (`resolve_door_positions`) must precede `cut_openings` to define opening locations in `wall_solids`, producing `walls_with_openings`.  
3. **Trace rooms** (`trace_rooms`) is necessary to derive `room_boundaries` before building `floor_slabs`.  
4. **Publish** only when `floor_slabs` and `walls_with_openings` are confirmed in inventory, along with all prerequisites (e.g., `wall_network`, `assembled_plan`).  

**Applicability:**  
- Trajectory **R16** demonstrates this sequence successfully.  
- Assumes `wall_footprints` and `wall_network` are preprocessed (as in starting_stock).  

**Unresolved Cases:**  
- **Untested:** Whether `calibrate_east_sheet`/`calibrate_west_sheet` could be required if `metric_mosaic` were missing.  
- **Evidence Rules Out:** No need to recalibrate `metric_mosaic` or stitch sheets (`stitch_sheets`) in this case, as `assembled_plan` and `metric_mosaic` were already present.  

**Alternative Explanations:**  
- Reordering `resolve_door_positions` and `extrude_walls` might be possible if `door_positions` are precomputed.  
- `split_intersections` (`split_axes`) was not executed here, but its omission does not invalidate the outcome.  

**Cited Trajectory:** R16 (successful outcome).
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Complete Model Assembly Requires Both Floor Slabs and Wall Openings**

**Observations from Trajectory R17:**  
- The `publish` action failed despite completing `walls_with_openings` (via `resolve_door_positions` → `cut_openings`).  
- The `starting_stock` and intermediate outputs included `assembled_plan`, `wall_network`, `wall_solids`, and `door_positions`, but **no `floor_slabs`** were produced or referenced.  
- The required output `complete_model` likely depends on both `floor_slabs` (unbuilt) and `walls_with_openings` (built).  

**Supported Rule:**  
To satisfy the target "Deliver the room floors and walls with all scheduled door openings," **both `floor_slabs` and `walls_with_openings` must be present in the inventory**. The trajectory confirms that `walls_with_openings` alone was insufficient, implying `floor_slabs` is a required component.  

**Untested Possibility:**  
- Whether `build_floor_slabs` could have been executed earlier (e.g., before `extrude_walls`) to complete the model.  

**Evidence-Ruled-Out Cases:**  
- The failure of `publish` rules out the possibility that `walls_with_openings` alone suffices for the deliverable.  
- The absence of `floor_slabs` in the inventory confirms it was never generated, though this may have been an oversight rather than a logical dependency.  

**Alternative Explanations:**  
- The `complete_model` requirement might also depend on unmentioned outputs (e.g., `room_boundaries` from `trace_rooms`). However, the trajectory does not test this.  

**Applicability:**  
This rule applies to tasks requiring a "complete_model" in this instance. Further testing is needed to confirm if `floor_slabs` is universally required or context-dependent.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Extrude Walls Then Cut Openings for Wall Model Delivery**

**Supported Rules:**  
- To deliver `walls_with_openings`, first generate `wall_solids` via `extrude_walls` (requires `wall_network` in inventory).  
- Subsequently, apply `cut_openings` to produce `walls_with_openings` (requires `door_positions` and `wall_solids`).  

**Applicability:**  
- Confirmed in trajectory **R18** where `extrude_walls` → `cut_openings` successfully achieved the target output.  
- Precondition: `wall_network` (from starting_stock) and `door_positions` (supplied) must be available.  

**Unresolved Cases:**  
- **Untested possibility:** Whether `resolve_door_positions` is required if `door_positions` are not in starting_stock.  
- **Evidence rules out:** The need for `split_intersections` or `weld_endpoints` in this instance, as `split_axes` and `wall_network` were already present.  

**Alternative Explanations:**  
- If `door_positions` are missing, `resolve_door_positions` might be required before `cut_openings`.  
- Other sequences (e.g., reordering `extrude_walls` and `build_wall_footprints`) are untested but not explicitly ruled out.  

**Cited Trajectory:** R18 (success via `extrude_walls` → `cut_openings`).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Floor Slab Construction Dependency

**Supported Rule:**  
To deliver room floor slabs (`floor_slabs`), the `build_floor_slabs` operation must be executed **after** room boundaries are identified via `trace_rooms`. This is evidenced by trajectory **R19**, where the required output `floor_slabs` was absent from `available_outputs` at the time of submission, despite `room_boundaries` being present. The failed publication (`publication_rejected`) confirms that `floor_slabs` is a mandatory prerequisite for the deliverable.

**Applicability:**  
This rule applies when the target is "Room floors" and the required output is `floor_slabs`. The `trace_rooms` step (producing `room_boundaries`) is a necessary but insufficient precursor; `build_floor_slabs` must explicitly generate the deliverable.

**Unresolved Cases:**  
- No evidence confirms whether `build_floor_slabs` depends on other artifacts (e.g., `wall_solids` or `walls_with_openings`).  
- Alternative explanations for the failure (e.g., missing calibration steps) are not ruled out but are unrelated to the direct dependency between `trace_rooms` and `build_floor_slabs`.  

**Cited Trajectory:**  
- **R19**: `trace_rooms` completed successfully, but `floor_slabs` was never produced, leading to a rejected submission.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rule**:  
To deliver a complete floor-plan model with rooms, walls, and scheduled door openings, **build wall footprints**, **extrude walls**, **cut openings**, **trace rooms**, and **build floor slabs** in sequence (or in any independent legal order), reusing pre-existing `assembled_plan`, `door_positions`, `wall_network`, and `split_axes` from starting_stock.  

**Applicability**:  
- Observed in trajectory **R20**, where these steps successfully generated `walls_with_openings` and `floor_slabs`, enabling submission via `publish`.  
- Pre-requisites like `wall_network` and `split_axes` were already present in starting_stock, avoiding redundant processing.  

**Unresolved Cases**:  
- **Untested**: Whether `trace_rooms` could be deferred until after `build_floor_slabs` (trajectory R20 executed them in sequence, but independence is not confirmed).  
- **Ruled Out**: Repeating completed operations (e.g., re-running `extrude_walls` after `cut_openings`) would void the candidate, as per feedback semantics.  

**Alternative Explanations**:  
- Other orderings of independent steps (e.g., `trace_rooms` before `cut_openings`) might work, but this instance does not test them.  
- The necessity of `trace_rooms` for room boundaries may depend on downstream deliverables not explicitly tested here.  

**Cited Evidence**:  
- Trajectory **R20** steps 1–5 (build_wall_footprints → extrude_walls → cut_openings → trace_rooms → build_floor_slabs) led to successful publication.  
- Starting_stock included `wall_network` and `split_axes`, which were reused without reprocessing.
</trajectory_skill>