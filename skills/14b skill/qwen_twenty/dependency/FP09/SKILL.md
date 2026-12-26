<trajectory_skill id="R01">


### Provisional Skill: Door Position Calibration Workflow

**Supported Rule:**  
To deliver door positions in model coordinates (`door_positions`), the following sequence is required:  
1. **Calibrate west fragment** (`calibrate_west_sheet`) to produce `west_metric`.  
2. **Stitch fragments** (`stitch_sheets`) using `east_metric` (already in starting_stock) and `west_metric` to create `assembled_plan`.  
3. **Extract wall axes** (`extract_wall_axes`) from the plan.  
4. **Split axes at intersections** (`split_intersections`).  
5. **Weld endpoints** (`weld_endpoints`) to form a connected `wall_network`.  
6. **Resolve door positions** (`resolve_door_positions`) to generate the target output.  
7. **Publish** once `door_positions` is confirmed in inventory.  

**Applicability:**  
This workflow was validated in trajectory **R01** (instance `FP09`), where all steps succeeded and publication was accepted. The sequence aligns with dependencies: `assembled_plan` (from stitching) is needed for axis extraction, and `wall_network` (from welding) is required for resolving door positions.  

**Unresolved Cases:**  
- **Untested possibility:** Could `calibrate_east_sheet` be skipped if `east_metric` is already present in starting_stock? (Not tested here, as `east_metric` was preloaded.)  
- **Evidence rules out:** Steps like `build_wall_footprints` or `extrude_walls` are unnecessary for this task, as they produce outputs unrelated to door positioning.  

**Alternative Explanations:**  
While this trajectory confirms the sequence, other orders (e.g., reordering `split_intersections` and `weld_endpoints`) might work if dependencies are met. However, this case establishes a confirmed path for door-position calibration.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Floor Slab Construction Workflow

**Supported Rules**  
- **Calibration Dependency**: To produce `assembled_plan`, both `east_metric` (via `calibrate_east_sheet`) and `west_metric` (from starting_stock) are required.  
- **Axis Processing Chain**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` is a confirmed sequence to generate `room_boundaries`, a prerequisite for `build_floor_slabs`.  
- **Publication Requirement**: `publish` is valid only when `floor_slabs` is in the inventory, confirmed by the final step in trajectory R02.

**Applicability**  
This sequence applies to work orders requiring `floor_slabs` from enclosed rooms, given starting_stock includes `west_metric` and source_sheets. The steps assume no prior calibration of `metric_mosaic` or door positioning (`door_positions`), which were not required here.

**Unresolved Cases**  
- **Alternative Paths**: Untested whether `trace_rooms` could bypass `weld_endpoints` if `wall_network` is inferred directly from `split_axes`.  
- **Redundancy**: Evidence does not rule out skipping `split_intersections` if `wall_axes` are already non-intersecting.  

**Citations**  
- Trajectory R02 confirms the workflow from `calibrate_east_sheet` to `publish`.  
- Observations show `room_boundaries` are necessary for `build_floor_slabs` (step 6 → 7).  

**Note**  
This skill is provisional; a single trajectory does not establish universal dependencies.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Build Floor Slabs After Room Boundaries Are Traced

**Supported Rule**:  
If room boundaries are identified (`room_boundaries`), then `build_floor_slabs` must be executed to generate floor slabs before final publication. This step is required to fulfill the deliverable "room floors and walls with all scheduled door openings."

**Applicability**:  
Observed in trajectory **R03**, where `trace_rooms` (step 2) produced `room_boundaries`, but `build_floor_slabs` was never executed. The publication attempt failed, indicating that `floor_slabs` (or equivalent) were missing from the inventory. The required output `complete_model` likely depends on both `floor_slabs` and `walls_with_openings`.

**Unresolved Cases**:  
- Whether `floor_slabs` is strictly required for `complete_model` (alternative: `room_boundaries` might suffice for floor inference).  
- Whether `build_floor_slabs` depends on other untested prerequisites (e.g., `wall_footprints` or `room_boundaries` alone).

**Evidence**:  
- Trajectory **R03** confirms that `trace_rooms` → `room_boundaries` (step 2) precedes wall construction but does not trigger floor slab generation.  
- Publication failed despite `walls_with_openings` being present (step 5), implying `floor_slabs` were missing.  

**Untested Possibility**:  
- `build_floor_slabs` might be optional if `room_boundaries` implicitly define floor geometry. However, this is not confirmed by the evidence.  

**Action Plan**:  
After `trace_rooms` (step 2), execute `build_floor_slabs` to ensure `floor_slabs` are in the inventory before calling `publish`.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Wall Opening Preparation Workflow

**Established Rules:**
- To achieve `walls_with_openings`, the sequence `extrude_walls → cut_openings` is required. This is inferred from the failed publication attempt in trajectory **R04**, where `walls_with_openings` was missing despite completing `build_wall_footprints` (which produces `wall_footprints`, not `wall_solids`).  
- `build_wall_footprints` alone is insufficient for the target output. The inventory after Step 3 included `wall_footprints` but not `wall_solids`, which are prerequisites for `cut_openings`.

**Untested Possibility:**  
Whether `resolve_door_positions` is redundant when `door_positions` is already in `starting_stock` (as in R04). The trajectory does not confirm if this step is optional or required when positions are pre-provided.

**Evidence-Ruled-Out Cases:**  
- Reusing `wall_footprints` (from `build_wall_footprints`) as a substitute for `wall_solids` in `cut_openings` is invalid. The failed publication in R04 confirms this dependency.  
- Publishing before completing `cut_openings` is invalid, as demonstrated by the rejected submission in Step 4.

**Alternative Explanations Preserved:**  
- The necessity of `extrude_walls` could be bypassed if `wall_solids` were already in `starting_stock`, but this is untested in the provided trajectory.  
- The role of `split_axes` or `weld_endpoints` in enabling `cut_openings` remains unverified.  

**Trajectory Reference:**  
- R04: Failed publication due to missing `walls_with_openings` after incomplete processing of wall solids.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Model Construction with Openings

**Supported Rule:**  
To deliver `walls_with_openings`, the sequence **build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings** is required. This chain ensures wall geometry is defined, openings are positioned, and then cut into the solids. The `publish` step succeeds only when all dependencies (`walls_with_openings`, `door_positions`, etc.) are confirmed in inventory.

**Applicability:**  
- **Observed Conditions (Trajectory R05):** Starting stock included `assembled_plan`, `wall_network`, and `split_axes`, but `walls_with_openings` was missing. The steps above filled this gap.  
- **Confirmed Dependency Chain:** `build_wall_footprints` (creates base geometry) → `extrude_walls` (forms 3D solids) → `resolve_door_positions` (maps openings to model coordinates) → `cut_openings` (applies cuts to solids).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `resolve_door_positions` be deferred until after `cut_openings`? The evidence does not rule this out, but the trajectory’s success depends on resolving positions before cutting.  
- **Alternative Paths:** If `wall_solids` were pre-existing in starting_stock, `extrude_walls` might be skipped. However, this case assumes `wall_solids` were not available initially.  

**Caveats:**  
- A single trajectory cannot confirm universal rules (e.g., "always" require `resolve_door_positions`).  
- Inventory state (e.g., pre-existing `wall_solids`) could alter the required steps.  

**Trajectory Evidence:**  
- R05 successfully used the chain to achieve `walls_with_openings` and publication.  
- Intermediate outputs like `wall_footprints` and `door_positions` were critical for subsequent steps.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Room Floor Slab Delivery Workflow

**Established Rules:**
- To deliver `floor_slabs`, **room_boundaries** must be inferred via `trace_rooms` before invoking `build_floor_slabs`.
- The trajectory shows that attempting `publish` without `floor_slabs` (due to unexecuted `trace_rooms` → `room_boundaries` → `build_floor_slabs`) results in **publication rejection** (observed in step 4 of R06).

**Untested Possibility:**
- Whether `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` could generate alternative room boundary data to bypass `trace_rooms`. (Not ruled out by evidence.)

**Evidence-Ruled-Out Cases:**
- Direct publication without `floor_slabs` is invalid (step 4 outcome).
- Reusing incomplete `assembled_plan` (from `stitch_sheets`) without room boundary data cannot satisfy deliverable requirements.

**Alternative Explanations Preserved:**
- If `trace_rooms` depends on uncalibrated sheets or missing `wall_network`, but this is not confirmed here. The current failure likely stems from skipping `trace_rooms` entirely.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Door Position Calibration Workflow

**Established Rule:**  
To deliver *door_positions* (target of work order `floor-plan-FP09-training-R07`), the `resolve_door_positions` tool **must** be executed after wall axes are processed. This is inferred from the failed attempt to publish without `door_positions` in the inventory, despite completing `split_axes` (step 4).

**Observations from Trajectory R07:**  
- `calibrate_east_sheet` (step 1) and `stitch_sheets` (step 2) prepared the drawing fragments.  
- `extract_wall_axes` (step 3) and `split_intersections` (step 4) processed wall geometry but did **not** trigger `resolve_door_positions`.  
- The inventory at step 5 lacked `door_positions`, causing `publish` to reject the deliverable.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Whether `resolve_door_positions` could have been triggered earlier (e.g., after `wall_network` or `wall_solids`).  
- **Ruled Out:** The assumption that `split_axes` or `assembled_plan` directly produce `door_positions` (no tool in the context links these outputs to the target).  

**Alternative Explanations Preserved:**  
- The agent may have misinterpreted dependencies between `split_axes` and `resolve_door_positions`.  
- Resource constraints (e.g., work units) might have prevented executing `resolve_door_positions` if it required additional inputs.  

**Applicability:**  
This rule applies to tasks requiring `door_positions` when wall geometry is processed via `split_axes`. Future workflows must explicitly invoke `resolve_door_positions` after wall-axis processing to satisfy publication requirements.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Assemble Floor-Plan Model with Door Openings

**Supported Rules:**
- **Stitching fragments** (`stitch_sheets`) is required to assemble the base plan from `east_metric` and `west_metric` fragments.
- **Extracting and splitting wall axes** (`extract_wall_axes`, `split_intersections`) and **welding endpoints** (`weld_endpoints`) are necessary to form a coherent wall network (`wall_network`).
- **Resolving door positions** (`resolve_door_positions`) must precede wall extrusion to align openings with the model.
- **Tracing rooms** (`trace_rooms`) and **building floor slabs** (`build_floor_slabs`) are required for the structural components of the deliverable.

**Applicability:**
- The trajectory establishes that `assembled_plan`, `wall_network`, `door_positions`, and `floor_slabs` are intermediate steps toward the `complete_model`. However, **publication failed** because `walls_with_openings` (produced by `cut_openings`) and `wall_footprints` (produced by `build_wall_footprints`) were never generated. These are likely required for the `complete_model` deliverable.

**Unresolved Cases:**
- **Untested possibility:** The trajectory does not confirm whether `extrude_walls` (to create `wall_solids`) and `cut_openings` (to produce `walls_with_openings`) are required. The failure to publish may stem from missing these steps.
- **Evidence rules out:** The current inventory after step 7 lacks `walls_with_openings` and `wall_footprints`, which are likely prerequisites for publication. Reusing `door_positions` alone (from step 5) is insufficient without corresponding wall geometry.

**Trajectory Context:**
- **ID:** R08 (task_success: false)
- **Observations:** `floor_slabs` and `door_positions` were produced, but `walls_with_openings` and `wall_footprints` were absent. The submission tool (`publish`) was invoked prematurely. 

**Alternative Explanations:**
- The `complete_model` might require `wall_footprints` (not `walls_with_openings`) if openings are inferred from `room_boundaries` rather than explicit cutting. However, this contradicts the tool `cut_openings`'s purpose.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Floor-Plan Model Completion

**Supported Rule:**  
To deliver a complete floor-plan model with rooms and door openings, **trace_rooms** must first define room boundaries, followed by **build_floor_slabs**, **build_wall_footprints**, **extrude_walls**, and **cut_openings** to generate all required components. Final publication succeeds only when all artifacts (`floor_slabs`, `walls_with_openings`, and existing starting_stock items) are confirmed.

**Applicability:**  
- Observed in trajectory **R09**, where sequential execution of these steps (with no repeated or missing inputs) achieved `task_success`.  
- Starting_stock included `assembled_plan`, `door_positions`, and calibration metrics, but required outputs like `floor_slabs` and `walls_with_openings` were explicitly built in order.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `extrude_walls` or `cut_openings` be reordered with other steps (e.g., after `stitch_sheets`)? The evidence does not rule this out.  
- **Ruled Out:** Repeating completed operations (e.g., re-running `build_floor_slabs`) permanently voids the candidate, as per the rules.  

**Alternative Explanations:**  
The trajectory assumes `trace_rooms` is prerequisites for floor slabs, but dependencies between `wall_network`/`wall_axes` and `extrude_walls` remain unverified. Other sequences might work if starting_stock differs.  

Cite: Trajectory **R09** confirms this workflow, but single-example limitations prevent generalizing to all cases.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Wall Model Construction Workflow

**Supported Rules:**
- **Calibration and Assembly:** Calibrating east/west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching them (`stitch_sheets`) are required to produce an `assembled_plan`, which is foundational for wall-axis extraction.
- **Axis Processing:** Extracting wall axes (`extract_wall_axes`) and splitting intersections (`split_intersections`) must precede endpoint welding (`weld_endpoints`) to form a coherent `wall_network`.
- **Critical Dependency:** The failure at `build_wall_footprints` (step 7) suggests this operation **cannot** be executed directly after `wall_network`. Instead, **extruding walls** (`extrude_walls`) to generate `wall_solids` is likely a prerequisite for cutting openings.

**Observations:**
- The trajectory successfully completed calibration, assembly, axis extraction, and network formation (steps 1–6). These steps are confirmed as necessary for the task.
- The attempt to build wall footprints failed, indicating that `build_wall_footprints` is either **not required** or **must follow additional steps** (e.g., `extrude_walls`, `resolve_door_positions`) to produce valid `walls_with_openings`.

**Untested Possibility vs. Ruled-Out Actions:**
- **Untested:** Whether `extrude_walls` → `resolve_door_positions` → `cut_openings` is the correct sequence to achieve `walls_with_openings` (no evidence confirms or denies this in the trajectory).
- **Ruled Out:** Directly using `wall_network` (from step 6) as input for `build_wall_footprints` (step 7) is invalid, as it voided the candidate and ended the order.

**Unresolved Cases:**
- The exact dependency chain between `wall_network` and `walls_with_openings` remains unclear. Alternative paths (e.g., skipping `build_wall_footprints` entirely) are not tested here.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Room Floor Slab Fabrication Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms, the following sequence is required:  
1. **Stitch drawing fragments** (`stitch_sheets`) to assemble a unified plan.  
2. **Extract wall axes** (`extract_wall_axes`) and **split intersections** (`split_intersections`) to define structural geometry.  
3. **Weld endpoints** (`weld_endpoints`) to form a connected wall network.  
4. **Trace room boundaries** (`trace_rooms`) using the wall network.  
5. **Build floor slabs** (`build_floor_slabs`) based on identified room boundaries.  
6. **Publish** once `floor_slabs` is confirmed in inventory.  

**Applicability:**  
This workflow is valid for work orders targeting `floor_slabs` when starting with fragmented inputs (`east_metric`, `west_metric`, `source_sheets`). The trajectory **R11** confirms this sequence succeeds with 7 steps and 1 publication call.  

**Unresolved Cases:**  
- **Untested possibilities:** Alternative paths (e.g., calibrating fragments first via `calibrate_east_sheet`/`calibrate_west_sheet`) are not ruled out but untested in this case.  
- **Evidence rules out:** Directly building slabs without tracing rooms (`trace_rooms`) is invalid, as `room_boundaries` is a required input for `build_floor_slabs` (per trajectory R11's step 6).  

**Alternative Explanations:**  
Other workflows might exist if additional calibration steps (`calibrate_mosaic`) or wall footprint construction (`build_wall_footprints`) are required, but these are not confirmed here.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rule:**  
When the target is to deliver *door_positions* and the inventory includes `assembled_plan` (from stitched fragments), the required workflow is:  
1. **Extract wall axes** (`extract_wall_axes`) to define initial wall lines.  
2. **Split intersections** (`split_intersections`) to handle crossings/junctions.  
3. **Weld endpoints** (`weld_endpoints`) to form a connected wall network.  
4. **Resolve door positions** (`resolve_door_positions`) using the finalized wall network.  

**Applicability:**  
This sequence succeeded in trajectory **R12** with starting_stock containing `assembled_plan`, `east_metric`, `west_metric`, and `source_sheets`. The pre-existing assembled plan eliminated the need for `stitch_sheets`, and the focus on door positions avoided steps like `build_wall_footprints` or `calibrate_mosaic`.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:**  
  - No need to calibrate individual fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) since `east_metric` and `west_metric` were already present.  
  - No need to build physical walls (`extrude_walls`, `cut_openings`) as the task focused on coordinate resolution, not geometry creation.  

- **Untested possibilities:**  
  - Whether `split_intersections` could be skipped if walls had no crossings (not applicable here).  
  - Whether `trace_rooms` or `build_floor_slabs` might indirectly aid door positioning in other configurations.  

**Limitations:**  
This single example does not confirm that the workflow is universally required for *door_positions*. Alternative paths (e.g., using `calibrate_mosaic` first) remain plausible in cases where fragment alignment is unverified.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Floor Slab Construction Dependency

**Supported Rule:**  
To deliver `floor_slabs`, the `build_floor_slabs` operation must be executed **after** obtaining `room_boundaries` via `trace_rooms`. This ensures the floor slabs are generated for enclosed rooms as required.

**Applicability:**  
- Observed in trajectory **R13**: The failed publication attempt (step 4) occurred because `floor_slabs` were not in the confirmed inventory. The available outputs at submission included `assembled_plan`, `door_positions`, and metrics but **not** `floor_slabs`.  
- The `build_floor_slabs` tool was never invoked, indicating it is a missing required operation for the deliverable.

**Unresolved Cases:**  
- **Untested Possibility**: Whether `trace_rooms` (which produces `room_boundaries`) was implicitly completed via `starting_stock` or if it must be explicitly executed. The initial `starting_stock` listed `assembled_plan` and `wall_axes` but not `room_boundaries`.  
- **Evidence-Ruled-Out Case**: The assumption that `floor_slabs` could be generated without explicitly calling `build_floor_slabs` is invalid, as the publication failed despite prior steps (e.g., `weld_endpoints`, `resolve_door_positions`).  

**Alternative Explanations:**  
- If `room_boundaries` were already present in `starting_stock` (not explicitly stated), `build_floor_slabs` might still have been skipped erroneously. However, the trajectory’s failure confirms that `floor_slabs` are not auto-generated.  

**Actionable Insight:**  
For future tasks, prioritize `trace_rooms` → `build_floor_slabs` to satisfy the deliverable’s prerequisites before submission.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Wall Model Delivery (Trajectory R14)

**Supported Rules & Dependencies**  
1. **Preprocessing for Wall Network**:  
   - `split_intersections` (producing `split_axes`) must precede `weld_endpoints` (producing `wall_network`).  
   - Observed in steps 1→2, enabling wall endpoint joining.  

2. **Door Positioning Dependency**:  
   - `resolve_door_positions` (producing `door_positions`) is required before `cut_openings`.  
   - Confirmed in steps 3→7, as door coordinates are needed to cut openings in wall solids.  

3. **Room Boundaries for Footprints**:  
   - `trace_rooms` (producing `room_boundaries`) enables `build_wall_footprints`.  
   - Observed in steps 4→5, ensuring footprints align with enclosed spaces.  

4. **Extrusion Before Cutting**:  
   - `extrude_walls` (producing `wall_solids`) must occur before `cut_openings`.  
   - Steps 6→7 confirm this sequence for structural integrity.  

**Applicability**  
- **Required for `walls_with_openings`**: The chain `split_intersections → weld_endpoints → resolve_door_positions → trace_rooms → build_wall_footprints → extrude_walls → cut_openings` is necessary.  
- **Submission Condition**: `publish` is valid only when `walls_with_openings` is in inventory (step 8).  

**Unresolved Cases**  
- **Alternative Paths**: No evidence rules out reordering `stitch_sheets` or `calibrate_mosaic` (not used here).  
- **Resource Constraints**: Unclear if `work_units` depletion (from 12→5) affects generalizability.  

**Evidence-Based Exclusions**  
- **Irrelevant Steps**: `build_floor_slabs` and `calibrate_east/west_sheet` were unused, as the target was wall model delivery, not floor or calibration.  

**Trajectory Citations**  
- Observed in R14: All steps 1–8 succeeded, with `process_score` incrementing to 1.0 upon valid `publish`.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Resolve Door Positions After Wall Network Construction

**Supported Rule**:  
To deliver the scheduled door positions in model coordinates (`door_positions`), the `resolve_door_positions` tool must be executed **after** the `wall_network` is confirmed in the inventory. This step depends on prior completion of `split_intersections` and `weld_endpoints` to ensure wall connectivity.

**Applicability**:  
- **Required Dependency**: `wall_network` (produced by `weld_endpoints`) is a prerequisite for `resolve_door_positions`.  
- **Observations from R15**:  
  - The trajectory failed because `door_positions` was never generated.  
  - `resolve_door_positions` was not called, even though `wall_network` was available after step 2.  
  - The submission attempt in step 6 failed due to missing `door_positions`.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `resolve_door_positions` be bypassed if door positions are implicitly derived from `assembled_plan` or `source_sheets`?  
- **Evidence-Ruled-Out Possibility**: The trajectory confirms that `resolve_door_positions` is necessary to generate `door_positions`; no alternative path to this output is observed.  

**Action Plan**:  
1. Execute `split_intersections` → `weld_endpoints` to build `wall_network`.  
2. Call `resolve_door_positions` immediately after `wall_network` is confirmed.  
3. Submit via `publish` once `door_positions` is in inventory.  

**Caveat**: A single trajectory cannot confirm universal dependencies. Alternative workflows (e.g., using `cut_openings` or `extrude_walls` first) remain untested.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules (Confirmed by Trajectory R16):**  
- **`weld_endpoints` → `wall_network`** must precede wall-related operations (e.g., `build_wall_footprints`, `extrude_walls`) to establish connected wall structures.  
- **`resolve_door_positions` → `door_positions`** is required before `cut_openings` to ensure openings align with model coordinates.  
- **`trace_rooms` → `room_boundaries`** is necessary for defining spatial enclosures before building floors (`build_floor_slabs`).  
- **`build_floor_slabs` and `cut_openings`** are final steps for deliverables, requiring prior completion of wall solids (`wall_solids`).  
- **Publication** requires all artifacts: `floor_slabs`, `walls_with_openings`, and `room_boundaries` (implied by trajectory steps).  

**Applicability:**  
This sequence applies when starting with `assembled_plan`, `split_axes`, and `wall_axes` (as in R16's starting_stock). The order ensures dependencies (e.g., wall network before extrusion) are met.  

**Unresolved Cases:**  
- Untested: Whether `calibrate_mosaic` or `calibrate_east/west_sheet` could be omitted if `assembled_plan` is already metric-aligned.  
- Evidence rules out: Reusing `wall_axes` directly for `extrude_walls` without `weld_endpoints` (trajectory R16 voided no steps, implying dependency on `wall_network`).  

**Alternative Explanations:**  
Other trajectories might reorder `trace_rooms` and `resolve_door_positions` if door data is precomputed. However, R16 confirms the above workflow as valid.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Wall Model Assembly Workflow

**Supported Rules:**
1. **Calibration and Stitching Precedence**  
   - Calibrating fragments (`calibrate_west_sheet`, `calibrate_east_sheet`) and stitching them (`stitch_sheets`) is required before extracting wall axes (`extract_wall_axes`).  
   - *Observation R17*: Steps 1–3 confirm this sequence produced `assembled_plan` and `wall_axes` without failure.

2. **Publication Dependency on Full Wall Processing**  
   - Publishing (`publish`) requires `walls_with_openings`, which depends on:  
     - `wall_solids` (from `extrude_walls`),  
     - `door_positions` (from `resolve_door_positions`),  
     - and `cut_openings` applied to `wall_solids`.  
   - *Observation R17*: The failed `publish` attempt (Step 4) occurred without these artifacts in the inventory, confirming their necessity.

**Untested Possibility:**  
- The trajectory did not test whether `extrude_walls` → `resolve_door_positions` → `cut_openings` could generate `walls_with_openings` from the existing `wall_axes` and `assembled_plan`. This remains a viable path for future tasks.

**Unruled-Out Cases:**  
- Alternative sequences (e.g., reordering `extract_wall_axes` and `stitch_sheets`) are not invalidated by this trajectory.  
- The role of `trace_rooms` or `build_wall_footprints` in wall generation is untested here.  

**Critical Missing Link:**  
The failure in R17 highlights that `publish` cannot be used until `walls_with_openings` is explicitly produced via the full wall-processing pipeline.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Sequential Processing**:  
   - *build_floor_slabs* must precede *extrude_walls* (observed in R18: floor slabs created before wall solids).  
   - *resolve_door_positions* must precede *cut_openings* (door positions resolved before openings were cut in R18).  

2. **Inventory Dependencies**:  
   - *build_wall_footprints* is required to generate *wall_solids* (R18 used wall_footprints → extrude_walls → walls_with_openings).  
   - *assembled_plan* and *wall_network* (from starting_stock) bypass the need for *stitch_sheets* or *weld_endpoints*.  

3. **Publication Requirements**:  
   - *walls_with_openings* and *floor_slabs* are mandatory for *publish* (R18 submitted after both were confirmed).  

**Applicability**  
- This sequence applies when starting_stock includes *assembled_plan*, *wall_network*, and *room_boundaries* (as in R18).  
- *calibrate_east_sheet*/*calibrate_west_sheet* are unnecessary if *east_metric*/*west_metric* are already present.  

**Unresolved Cases**  
- **Untested Possibility**: Could *trace_rooms* or *split_intersections* be skipped if *room_boundaries* and *split_axes* are already in starting_stock?  
- **Evidence-Ruled Out**: *stitch_sheets* is redundant if *assembled_plan* is preloaded (as in R18).  

**Cited Trajectory**  
- R18: Confirmed steps [build_floor_slabs → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → publish] with task_success = true.  

**Alternative Explanations Preserved**  
- Other paths (e.g., using *split_intersections* instead of preloaded *split_axes*) are not invalidated by this trajectory.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Assemble Plan and Process Axes for Model Preparation  
**Supported Rule**: Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching them (`stitch_sheets`) produces an `assembled_plan`. Extracting and splitting wall axes (`extract_wall_axes`, `split_intersections`) is a prerequisite for structural modeling but does not suffice for publication.  

**Applicability**:  
- Observations (Trajectory R19):  
  - `assembled_plan`, `split_axes`, and `wall_axes` were confirmed in inventory after steps 2–4.  
  - Publication failed (`task_success: false`) despite these outputs, indicating missing dependencies for `complete_model`.  

**Untested Possibility**:  
- Building floor slabs (`build_floor_slabs`) and extruding walls (`extrude_walls`) with openings (`cut_openings`) may be required to fulfill the `complete_model` target.  

**Evidence-Ruled-Out Cases**:  
- The `assembled_plan` and `split_axes` alone (confirmed in R19) are insufficient for publication.  
- Reordering operations like `stitch_sheets` before axis extraction does not bypass the need for structural components.  

**Unresolved Cases**:  
- Whether `trace_rooms` or `weld_endpoints` are required for wall/floor integration remains untested.  
- The exact publication criteria for `complete_model` (e.g., dependencies on `floor_slabs` vs. `walls_with_openings`) are not fully specified.  

**Cited Trajectory**: R19 (failed publication after axis processing).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor Slab Delivery Workflow

**Supported Rules**  
1. **Required Sequence for Floor Slabs**:  
   - To deliver floor slabs for enclosed rooms, first execute `weld_endpoints` to form a connected wall network (`wall_network`).  
   - Use `trace_rooms` to identify room boundaries (`room_boundaries`) based on the assembled plan.  
   - Apply `build_floor_slabs` to generate the required output (`floor_slabs`).  
   - Confirm all required artifacts (`floor_slabs`, `room_boundaries`, `assembled_plan`) are present before calling `publish`.  

2. **Starting Stock Context**:  
   - Pre-existing outputs (`assembled_plan`, `split_axes`, `wall_axes`, `east_metric`, `west_metric`) were already available, bypassing earlier calibration/stitching steps.  

**Applicability**  
- This workflow applies when the starting stock includes a registered plan (`assembled_plan`) and wall axes data, with the goal of generating room-specific floor slabs.  

**Unresolved Cases**  
- **Untested Possibilities**:  
  - Could `trace_rooms` be deferred until after `build_floor_slabs`? (Not ruled out; this instance’s success does not confirm ordering constraints.)  
  - Might `weld_endpoints` be redundant if `wall_network` already exists in starting_stock? (Unconfirmed; this instance’s starting_stock did not include `wall_network`.)  

**Evidence from Trajectory R20**  
- Observations confirm that `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish` completed the task successfully.  
- The process_score progression (0.25 → 0.5 → 0.75 → 1.0) aligns with completing required operations in sequence.  

**Alternative Explanations**  
- Other sequences (e.g., `split_intersections` → `weld_endpoints`) might achieve the same result but were not tested here.  
- The absence of `calibrate_mosaic` or `stitch_sheets` in the workflow suggests the starting_stock already provided a calibrated, assembled plan.
</trajectory_skill>