<trajectory_skill id="R01">


### Provisional Skill: Floor Slab Delivery Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms (`floor_slabs`), the following sequence is required:  
1. **Calibrate missing fragments** (e.g., `calibrate_west_sheet` when `west_metric` is missing).  
2. **Stitch sheets** (`stitch_sheets`) to assemble a unified plan (`assembled_plan`).  
3. **Process wall geometry**:  
   - Extract wall axes (`extract_wall_axes`).  
   - Split intersections (`split_intersections`).  
   - Weld endpoints into a network (`weld_endpoints`).  
4. **Trace room boundaries** (`trace_rooms`) to define slab areas.  
5. **Build floor slabs** (`build_floor_slabs`) using room boundaries.  
6. **Publish** only when `floor_slabs` is confirmed in inventory.  

**Applicability (Trajectory R01):**  
- Observed dependencies: `trace_rooms` → `build_floor_slabs` (room boundaries are prerequisites for slab generation).  
- `stitch_sheets` was required to combine `east_metric` (from starting_stock) and `west_metric` (post-calibration).  

**Unresolved Cases:**  
- **Untested possibility:** Could `floor_slabs` be generated without `trace_rooms` if room boundaries are inferred from `wall_network` directly?  
- **Evidence rules out:** Reusing incomplete wall data (e.g., skipping `split_intersections` or `weld_endpoints`) as it would leave `wall_network` unformed, blocking `trace_rooms`.  

**Alternative Explanations Preserved:**  
- If `assembled_plan` were pre-supplied, `stitch_sheets` might be skipped.  
- `calibrate_east_sheet` was not needed here (as `east_metric` was in starting_stock), but its necessity depends on initial inventory.  

**Observations Cited:**  
- Trajectory R01 confirmed `trace_rooms` → `build_floor_slabs` as a valid chain.  
- `publish` succeeded only after `floor_slabs` was in inventory, per work order rules.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Floor Slab Dependency for Model Completion

**Established Conditions (Observations):**  
In trajectory **R02**, the submission of `complete_model` failed despite completing wall-related operations (`walls_with_openings` via `resolve_door_positions` → `cut_openings`). The inventory **lacked `floor_slabs`**, which were never generated. The starting_stock included `assembled_plan`, `split_axes`, and `wall_axes`, but no floor-related outputs. This suggests that **`build_floor_slabs`** may be a required precursor to `publish` for this deliverable.

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** The trajectory confirms that **`floor_slabs` are not automatically generated** from `assembled_plan` or other wall/room-derived outputs. The failure to submit implies that `floor_slabs` are **necessary** for `complete_model` in this instance.  
- **Untested:** Whether alternative workflows (e.g., using `calibrate_mosaic` on `assembled_plan` or reusing `room_boundaries`) could bypass the need for `floor_slabs` remains unproven. The evidence does not exclude such possibilities in other configurations.

**Applicability & Limitations:**  
This rule applies **specifically to this instance** where `floor_slabs` were missing. A single example cannot establish a universal dependency (e.g., `floor_slabs` might be optional in other scenarios). Future tasks should verify if `build_floor_slabs` is part of the required operations for `complete_model` or if the failure here stemmed from an incomplete understanding of the deliverable's requirements.  

**Cited Trajectory:** R02 (observed failure to publish without `floor_slabs`).
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Door Position Calibration Workflow  
**Applicable when**: The deliverable requires `door_positions` from a fragmented plan with pre-existing `west_metric` and `source_sheets`.  

**Observed dependencies**:  
1. **Calibrate east fragment** (`calibrate_east_sheet`) to produce `east_metric` (required for stitching).  
2. **Stitch fragments** (`stitch_sheets`) to create `assembled_plan` (combines `east_metric` and `west_metric`).  
3. **Extract wall axes** (`extract_wall_axes`) → **Split intersections** (`split_intersections`) → **Weld endpoints** (`weld_endpoints`) to form `wall_network`.  
4. **Trace rooms** (`trace_rooms`) to define `room_boundaries` (context for door placement).  
5. **Resolve door positions** (`resolve_door_positions`) to finalize `door_positions`.  

**Evidence rules out**:  
- Reusing `west_metric` alone without calibrating the east fragment (`calibrate_east_sheet`) is insufficient for `assembled_plan`.  
- Skipping `split_intersections` or `weld_endpoints` voids the wall network required for room tracing.  

**Untested possibilities**:  
- Alternative paths using pre-calibrated `metric_mosaic` (if `calibrate_mosaic` were available).  
- Direct use of `source_sheets` for door positioning (not validated here).  

**Trajectory ID**: R03  
**Key observation**: All steps from `calibrate_east_sheet` to `publish` were executed in sequence, confirming the necessity of intermediate geometric assembly (`assembled_plan`, `wall_network`) before resolving door positions.  

**Note**: This sequence assumes `west_metric` is already present in `starting_stock`. If both fragments require calibration, additional steps would be needed.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Wall Model Delivery (Instance FP11)

**Supported Rule:**  
To deliver `walls_with_openings`, the required sequence is:  
`resolve_door_positions` → `extrude_walls` (to generate `wall_solids`) → `cut_openings` (using `wall_solids` and `door_positions`).  

**Applicability from Observations (Trajectory R04):**  
- `resolve_door_positions` was completed successfully (step 5), producing `door_positions`.  
- `extrude_walls` and `cut_openings` were **not executed**, leaving `walls_with_openings` unproduced.  
- Attempting `publish` failed because `walls_with_openings` was missing from the inventory.  

**Unresolved Cases:**  
- The trajectory included an unnecessary `build_floor_slabs` step (step 4), which produced `floor_slabs` but did not contribute to the required deliverable. This suggests a potential misstep in prioritizing tasks.  
- The evidence **rules out** that `walls_with_openings` can be achieved without `extrude_walls` and `cut_openings`.  
- An **untested possibility** is that reordering steps to prioritize `extrude_walls` → `cut_openings` after `resolve_door_positions` would satisfy the deliverable.  

**Alternative Explanations Preserved:**  
- The failure to complete `extrude_walls` and `cut_openings` might stem from incorrect assumptions about dependencies (e.g., assuming `wall_axes` or `wall_network` directly enable `walls_with_openings`).  
- The `build_floor_slabs` step might have been included erroneously, as it does not align with the target deliverable.  

**Key Takeaway:**  
Publication requires explicit execution of `extrude_walls` and `cut_openings` after `resolve_door_positions`. Prioritizing irrelevant steps (e.g., `build_floor_slabs`) wastes resources and delays completion.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Model Construction with Openings

**Supported Rules**  
- **Required Sequence**: To deliver `walls_with_openings`, the following steps are confirmed necessary in this case:  
  1. `build_wall_footprints` (to establish foundational wall geometry).  
  2. `extrude_walls` (to generate full-height wall solids from footprints).  
  3. `resolve_door_positions` (to map openings to model coordinates).  
  4. `cut_openings` (to finalize wall solids with openings).  
  5. `publish` (when `walls_with_openings` is confirmed in inventory).  

**Applicability**  
- This sequence succeeded in **trajectory R05**, where `starting_stock` included `wall_network` and `split_axes` but not `walls_with_openings`. The steps filled gaps in the required output by leveraging intermediate outputs like `wall_solids` and `door_positions`.  

**Unresolved Cases**  
- **Untested Possibilities**:  
  - Could `resolve_door_positions` precede `extrude_walls` if door data is derived from `wall_axes` or `room_boundaries` (already in `starting_stock`)?  
  - Might `build_wall_footprints` be redundant if `wall_network` (in `starting_stock`) suffices for extrusion?  
- **Evidence-Ruled-Out Cases**:  
  - Repeating prior operations (e.g., re-running `extrude_walls`) is invalid and voids the candidate.  
  - Publishing before `walls_with_openings` is confirmed in inventory fails (as seen in other trajectories).  

**Alternative Explanations**  
- The dependency on `build_wall_footprints` may depend on whether `wall_network` in `starting_stock` is sufficient for extrusion. This trajectory assumes it is not, but this could vary by instance.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Resolve Door Positions After Wall Axes Extraction

**Supported Rule**:  
To deliver door positions in model coordinates (`door_positions`), the `resolve_door_positions` tool must be executed **after** extracting wall axes (`wall_axes`) or assembling the plan (`assembled_plan`). This step is required to generate the `door_positions` output, which is necessary for successful publication.

**Applicability**:  
- Observed in trajectory **R06**: The team extracted `wall_axes` (step 3) but skipped `resolve_door_positions`, leading to a failed publication attempt (step 4).  
- The `door_positions` output was never generated, confirming that `resolve_door_positions` is a missing dependency for the deliverable.  

**Untested Possibility**:  
- Could `resolve_door_positions` also depend on `assembled_plan` instead of `wall_axes`? The evidence does not rule this out, as `assembled_plan` was available but not tested as an input.  

**Alternative Explanations**:  
- The failure might have been due to incomplete calibration (e.g., missing `metric_mosaic` from `calibrate_mosaic`), but this is speculative. The trajectory confirms that `resolve_door_positions` was not executed, which directly blocks `door_positions`.  

**Actionable Insight**:  
Always execute `resolve_door_positions` after wall-axis extraction or plan assembly to satisfy the `door_positions` requirement before publishing.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Room Floor Slab Delivery Workflow

**Established Rules:**  
- To generate `floor_slabs`, **`room_boundaries`** must first be derived via **`trace_rooms`** (observed in trajectory R07: publication failed due to missing `floor_slabs`, which depends on unexecuted `trace_rooms`).  
- **`stitch_sheets`** and **`extract_wall_axes`** alone are insufficient for publication (trajectory R07: `publish` rejected after these steps).  

**Untested Possibilities:**  
- Whether **`build_wall_footprints`** or **`extrude_walls`** are required prerequisites for `trace_rooms` (not addressed in R07).  

**Evidence-Ruled-Out Cases:**  
- The assumption that **`assembled_plan`** + **`wall_axes`** alone suffice for `floor_slabs` (trajectory R07 explicitly failed publication without `room_boundaries`).  

**Alternative Explanations Preserved:**  
- The necessity of **`calibrate_mosaic`** (metric calibration of assembled plan) might still be untested, though not required in R07’s partial workflow.  

**Trajectory Reference:**  
- R07: `publish` failed at step 4 with available outputs `[assembled_plan, wall_axes]` but missing `room_boundaries` and `floor_slabs`.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Wall Model Assembly Workflow

**Supported Rules:**
- **Stitching and Calibration First:** Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching them (`stitch_sheets`) is required to produce an `assembled_plan` before wall-axis extraction.
- **Axis Processing Order:** Extract wall axes (`extract_wall_axes`) → split intersections (`split_intersections`) → weld endpoints (`weld_endpoints`) to form a `wall_network` (Trajectory R08, Steps 3–6).
- **Critical Dependency:** `walls_with_openings` (target output) requires **both** `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`). These must be completed **before** `cut_openings`.

**Applicability:**
- The trajectory confirms that `build_wall_footprints` (Step 7) failed because it was executed **before** `extrude_walls` and `resolve_door_positions`, which are prerequisites for `cut_openings`. The evidence rules out using `build_wall_footprints` as a direct precursor to `walls_with_openings`.

**Untested Possibility:**
- Alternative paths involving `extrude_walls` → `resolve_door_positions` → `cut_openings` (without `build_wall_footprints`) remain untested in this instance but are logically required to satisfy the target output.

**Unresolved Cases:**
- The role of `wall_footprints` in this workflow is ambiguous. While the trajectory voids the candidate when using it, its necessity or redundancy cannot be confirmed without further testing.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Assemble Complete Floor-Plan Model

**Supported Rules**  
1. **Required Output Components**:  
   - `floor_slabs` (via `build_floor_slabs`)  
   - `walls_with_openings` (requires `extrude_walls` → `wall_solids`, then `cut_openings`)  
   - `door_positions` (via `resolve_door_positions`)  

2. **Dependency Chain**:  
   - `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions`  
   - **Critical Missing Step**: `extrude_walls` → `cut_openings` (needed for `walls_with_openings`)  

3. **Publication Conditions**:  
   - All required outputs (`floor_slabs`, `walls_with_openings`, `door_positions`) must be confirmed in inventory.  
   - **Observation**: Trajectory **R09** failed at step 6 (`publish`) because `walls_with_openings` was not generated (no `extrude_walls` or `cut_openings` executed).  

**Applicability**  
- This rule applies to work orders requiring `complete_model` with room floors and walls with openings.  
- **Untested Possibility**: Could `wall_footprints` (not in starting_stock) bypass `extrude_walls`? Unlikely, as `extrude_walls` explicitly produces `wall_solids`, a prerequisite for `cut_openings`.  

**Unresolved Cases**  
- No evidence confirms whether `wall_footprints` or alternative workflows could substitute for `extrude_walls` → `cut_openings`.  
- The trajectory does not test if `publish` would succeed after completing the missing wall-processing steps.  

**Cited Evidence**  
- Trajectory **R09** (steps 1–6): `walls_with_openings` absent despite `floor_slabs` and `door_positions` present.  
- `process_score` stagnated at 0.555 after step 5, indicating incomplete fulfillment of deliverable requirements.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Model Assembly

**Established Rules from Observations (Trajectory R10):**  
1. **Wall Footprint Construction → Wall Extrusion → Door Positioning → Opening Cut → Submission**  
   - `build_wall_footprints` (step 1) generates `wall_footprints`, a prerequisite for `extrude_walls` (step 2) to produce `wall_solids`.  
   - `resolve_door_positions` (step 3) must precede `cut_openings` (step 4) to define openings in `wall_solids`, yielding `walls_with_openings`.  
   - Submission via `publish` (step 5) succeeds only when `floor_slabs` (from starting_stock) and `walls_with_openings` are confirmed in inventory.  

2. **Irrelevance of Calibration/Fragment Stitching**  
   - `calibrate_east_sheet`, `calibrate_west_sheet`, and `stitch_sheets` were in starting_stock, indicating these steps are **not required** for this task.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `trace_rooms` or `build_floor_slabs` (already in starting_stock) could be reordered or omitted. The trajectory assumes `floor_slabs` is pre-supplied, but its role in the final model is unverified.  
- **Ruled Out:** No need for `split_intersections` or `weld_endpoints` (both in starting_stock), as the wall network and axes were already processed.  

**Alternative Explanations Preserved:**  
- The success of this trajectory does not confirm that `build_wall_footprints` is the **only** valid first step; other operations (e.g., `extract_wall_axes`) might enable alternative paths.  
- The absence of `metric_mosaic` in starting_stock suggests `calibrate_mosaic` might be required for other tasks, but not this one.  

**Applicability:**  
This skill applies to tasks requiring wall-and-floor delivery with openings, given pre-assembled plans and calibrated fragments. Adjustments may be needed if starting_stock differs.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Floor Slab Workflow for Enclosed Rooms

**Established Rules from Observations (Trajectory R11):**
- **Required sequence**: `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish`.
- **Critical dependency**: `trace_rooms` (produces `room_boundaries`) is mandatory to identify room boundaries before `build_floor_slabs` can generate floor slabs.
- **Invalid step**: `resolve_door_positions` is unrelated to floor slab delivery and voids the candidate when executed prematurely (observed in step 5).

**Untested Possibilities vs. Ruled-Out Cases:**
- **Untested**: Whether `calibrate_mosaic` or `calibrate_east/west_sheet` are needed for floor slabs (not required here, as starting_stock already includes `east_metric` and `west_metric`).
- **Ruled Out**: `resolve_door_positions` is unnecessary for the floor slab deliverable (failed attempt in step 5 confirms this).

**Alternative Explanations Preserved:**
- The failure in step 5 might have been due to missing prerequisites for `resolve_door_positions` (e.g., `wall_solids` from `extrude_walls`), but this tool is irrelevant to the target deliverable (`floor_slabs`). Future tasks should prioritize `trace_rooms` over door-related operations when the goal is room floors.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Door Position Workflow

**Supported Rule:**  
When the target deliverable is *door_positions* and the starting inventory includes `assembled_plan`, `east_metric`, and `west_metric`, the required processing sequence is:  
1. `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `resolve_door_positions` → `publish`.  

**Applicability:**  
- This sequence was confirmed in trajectory **R12** (observed in steps 1–6).  
- The `assembled_plan` and metric data (`east_metric`, `west_metric`) were pre-existing, so wall-axis extraction and room boundary identification were prerequisites for resolving door positions.  
- `resolve_door_positions` depends on `wall_network` (from `weld_endpoints`) and `room_boundaries` (from `trace_rooms`), which were explicitly generated in the trajectory.  

**Unresolved Cases:**  
- No evidence rules out alternative paths (e.g., skipping `split_intersections` or reordering `trace_rooms`/`weld_endpoints`).  
- The necessity of `extract_wall_axes` and `split_intersections` is inferred from the dependency chain but not tested in isolation.  

**Observations from R12:**  
- All intermediate outputs (`wall_axes`, `split_axes`, `wall_network`, `room_boundaries`) were required to trigger `resolve_door_positions`.  
- Submission via `publish` was only valid after `door_positions` was confirmed in the inventory (step 5).  

**Alternative Explanations Preserved:**  
- The dependency graph might vary if `assembled_plan` or metric data were missing or incomplete.  
- Other tools (e.g., `build_wall_footprints`, `cut_openings`) were not tested in this context.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Room Floor Slab Generation Workflow

**Supported Rule**:  
To deliver floor slabs for enclosed rooms (`floor_slabs`), the sequence **`weld_endpoints → trace_rooms → build_floor_slabs`** is required when starting with `assembled_plan`, `split_axes`, and `wall_axes` (as in trajectory **R13**). This sequence produces `wall_network` (via `weld_endpoints`), identifies `room_boundaries` (via `trace_rooms`), and finally generates `floor_slabs`.

**Applicability**:  
- **Required Inputs**: `assembled_plan`, `split_axes`, `wall_axes` (from starting_stock).  
- **Critical Dependencies**:  
  - `weld_endpoints` must precede `trace_rooms` to form `wall_network` (needed for room boundary detection).  
  - `trace_rooms` must precede `build_floor_slabs` to provide `room_boundaries`.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `floor_slabs` be generated directly from `room_boundaries` without `weld_endpoints`? (Not ruled out by this trajectory.)  
- **Evidence-Ruled-Out**: Skipping `weld_endpoints` or `trace_rooms` would leave `room_boundaries` ungenerated, making `floor_slabs` impossible (as observed in R13’s successful path).  

**Alternative Explanations**:  
- If `wall_network` were pre-existing in starting_stock, `weld_endpoints` could be skipped.  
- Other tools (e.g., `build_wall_footprints`) might theoretically generate room boundaries, but this trajectory confirms the `weld_endpoints → trace_rooms` pathway.  

**Trajectory Reference**:  
- **R13** confirms the workflow succeeds with `process_score = 1.0` and `task_success = true`.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Room Boundaries First**: `trace_rooms` must precede `build_floor_slabs` (Observed in R14: `room_boundaries` was required to generate `floor_slabs`).  
2. **Wall Footprints → Solids**: `build_wall_footprints` → `extrude_walls` (Observed in R14: `wall_footprints` enabled `wall_solids` creation).  
3. **Door Positions Precede Cuts**: `resolve_door_positions` → `cut_openings` (Observed in R14: `door_positions` were required to cut openings into `wall_solids`).  
4. **Publish When Complete**: Submission (`publish`) is valid only when `floor_slabs` and `walls_with_openings` are confirmed (Observed in R14: Final `publish` succeeded after all required outputs were present).  

**Applicability**  
- Starting from `assembled_plan`, `trace_rooms` and `build_floor_slabs` are mandatory for floor delivery.  
- Wall assembly requires `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
- Independent steps (e.g., `inspect`, `stitch_sheets`) are unnecessary here, as `assembled_plan` was already in starting_stock.  

**Unresolved Cases**  
- **Untested Flexibility**: Could `extrude_walls` be deferred until after `cut_openings`? Evidence does not rule this out, but R14 followed the sequence above.  
- **Alternative Calibrations**: `calibrate_mosaic` was unused here, but its necessity depends on whether `metric_mosaic` is required for publication (not confirmed in this case).  

**Trajectory Evidence**  
- R14 confirmed the sequence: `trace_rooms` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
- No evidence supports skipping `trace_rooms` or `build_wall_footprints` for this deliverable.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Instance FP11

**Supported Rule**:  
To deliver the scheduled door positions (`door_positions`), the `resolve_door_positions` tool must be executed. This step is required to generate the target output, as no other tool in the inventory directly produces `door_positions`.

**Applicability**:  
- The trajectory shows that the publication failed because `door_positions` was not in the confirmed inventory.  
- The `resolve_door_positions` tool is the only method to generate this output, as confirmed by the tool definitions.  
- The steps taken (`split_intersections`, `weld_endpoints`, `trace_rooms`) do not produce `door_positions`, and their completion does not imply the required output is available.  

**Unresolved Cases**:  
- Whether `resolve_door_positions` requires prerequisites (e.g., `wall_solids` or `walls_with_openings`) not present in the starting_stock. These dependencies are untested in this trajectory.  
- Alternative paths to `door_positions` (e.g., via intermediate steps not attempted here) remain unexplored.  

**Observations from Trajectory R15**:  
- The `door_positions` output was missing when `publish` was called, leading to task failure.  
- The evidence rules out the possibility that `split_intersections`, `weld_endpoints`, or `trace_rooms` alone suffice for the deliverable.  
- A single example (this trajectory) cannot establish that `resolve_door_positions` is *always* required or that no other tools can produce `door_positions`.  

**Actionable Insight**:  
Future tasks should prioritize executing `resolve_door_positions` after verifying its prerequisites (e.g., `wall_solids`, `door_openings` data) to achieve the target output.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Wall Model Construction Workflow

**Supported Rule**:  
To deliver `walls_with_openings`, execute the sequence:  
`build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  

**Applicability**:  
- **Observations from R16**:  
  - Starting stock included `assembled_plan`, `wall_network`, and `split_axes`, but `wall_footprints` were missing.  
  - `build_wall_footprints` was required to generate `wall_footprints`, which enabled `extrude_walls` to produce `wall_solids`.  
  - `resolve_door_positions` depended on `wall_solids` (via `extrude_walls`) to locate openings, which fed into `cut_openings` for final output.  
  - Submission via `publish` succeeded only after `walls_with_openings` was confirmed in inventory.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: Whether alternative sequences (e.g., reordering `split_intersections` or `trace_rooms`) could reduce calls.  
- **Ruled Out**:  
  - Reusing `wall_footprints` from starting_stock (not present here).  
  - Skipping `resolve_door_positions` (required for `cut_openings` input).  
  - Publishing before `walls_with_openings` was confirmed (would void the candidate).  

**Reservations**:  
This rule applies to this instance’s specific starting_stock and dependencies. Other cases may require different steps (e.g., if `wall_footprints` were pre-supplied). Always verify `required_output` dependencies via `inspect` before proceeding.  

**Cited Trajectory**: R16 (task_success: true).
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Wall Model Assembly

**Supported Rules**  
1. **Required Processing Chain for `walls_with_openings`**  
   - *Observations from Trajectory R17*:  
     - `walls_with_openings` requires `wall_solids` (via `extrude_walls`) and `door_positions` (via `resolve_door_positions`) as inputs to `cut_openings`.  
     - The trajectory failed to execute `extrude_walls` or `resolve_door_positions`, leaving `walls_with_openings` unproduced.  
   - *Applicability*:  
     - `extrude_walls` must precede `cut_openings` to generate wall solids with openings.  
     - `resolve_door_positions` is required to map openings to model coordinates before cutting.  

2. **Redundant Steps in Trajectory R17**  
   - *Observations*:  
     - `build_floor_slabs` (step 7) was executed but does not contribute to `walls_with_openings`.  
     - `trace_rooms` and `stitch_sheets` were completed but are unrelated to the final deliverable.  
   - *Applicability*:  
     - Steps unrelated to the target output (`walls_with_openings`) should be omitted to minimize calls.  

**Unresolved Cases**  
- *Untested Possibility*: Could `extrude_walls` be skipped if `wall_solids` are already in `starting_stock`?  
  - *Evidence*: The `starting_stock` for R17 included only `east_metric` and `source_sheets`, not `wall_solids`.  
- *Ruled-Out Possibility*: Can `walls_with_openings` be produced without `cut_openings`?  
  - *Evidence*: The task failed when `publish` was called before `cut_openings` was executed.  

**Trajectory Citations**  
- R17: `process_score` stagnated at 0.545 after step 7, indicating incomplete processing for the target.  
- R17: `publish` was rejected due to missing `walls_with_openings` in `available_outputs`.  

**Alternative Explanations**  
- If `wall_solids` were pre-existing in `starting_stock`, `extrude_walls` could be skipped.  
- If `resolve_door_positions` were unnecessary (e.g., openings were pre-defined), `cut_openings` might proceed directly from `wall_solids`.  

**Actionable Insight**  
To achieve `walls_with_openings`, prioritize:  
1. `extrude_walls` → `resolve_door_positions` → `cut_openings`  
2. Avoid redundant steps like `build_floor_slabs` unless required by a different deliverable.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules & Applicability**  
1. **Floor Slab Construction**:  
   - *Observation*: `build_floor_slabs` succeeded when `room_boundaries` (from starting_stock) were available.  
   - *Dependency*: Requires `room_boundaries` to define spatial extents.  
   - *Applicability*: Valid for this case; untested if `room_boundaries` could be derived from other sources.  

2. **Wall Footprint to Solid Workflow**:  
   - *Observation*: `build_wall_footprints` → `extrude_walls` → `cut_openings` chain completed successfully.  
   - *Dependency*: `extrude_walls` requires `wall_footprints` (produced by `build_wall_footprints`).  
   - *Applicability*: Confirmed for this trajectory; alternative paths (e.g., using `wall_network` directly) remain untested.  

3. **Door Positioning & Opening Integration**:  
   - *Observation*: `resolve_door_positions` (requires `wall_solids`) → `cut_openings` (requires `door_positions`) was valid.  
   - *Dependency*: `cut_openings` depends on both `wall_solids` and `door_positions`.  
   - *Applicability*: Confirmed here; no evidence rules out reordering `resolve_door_positions` earlier if `wall_solids` were precomputed.  

4. **Publication Conditions**:  
   - *Observation*: `publish` succeeded only after `floor_slabs`, `walls_with_openings`, and all starting_stock artifacts were confirmed.  
   - *Dependency*: Final submission requires `complete_model` (implicit in `walls_with_openings` and `floor_slabs`).  
   - *Applicability*: Valid for this case; unresolved if partial outputs (e.g., `floor_slabs` alone) could suffice.  

**Untested Possibilities**  
- Whether `split_axes` or `trace_rooms` could replace `room_boundaries` for floor slab alignment.  
- If `calibrate_mosaic` (unused here) could substitute for `assembled_plan` in workflows requiring metric calibration.  

**Evidence-Ruled-Out Cases**  
- Repeating operations (e.g., `build_floor_slabs` again) would void the candidate, as confirmed by trajectory R18’s irreversible failure rules.  
- Submitting before `walls_with_openings` was completed (observed in step 5: submission at step 6 was valid only after all dependencies were met).  

**Trajectory Reference**  
- *ID*: R18  
- *Key Observations*: Steps 1–6 confirmed sequential dependencies; `process_score` incremented with each required operation.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
- **Wall Network Dependency**: To prepare for publication, the wall network (`wall_network`) must be generated via the sequence:  
  `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints`.  
  This chain was completed in trajectory **R19** (steps 2–5), producing `wall_network` as a prerequisite for room boundary tracing (`trace_rooms`).  

- **Publication Requirements**: The deliverable `complete_model` requires both **floor slabs** (`floor_slabs`) and **walls with openings** (`walls_with_openings`). In **R19**, the attempt to `publish` failed because `floor_slabs` and `walls_with_openings` were never generated (observed in step 7: `available_outputs` lacked these).  

**Applicability**  
- The wall-processing chain (steps 2–5) is valid for preparing room boundaries but **insufficient** for final publication.  
- **Untested Possibility**: `build_floor_slabs` and `cut_openings` (tools not used in R19) may be required to fulfill `complete_model`.  
- **Evidence-Ruled-Out Case**: The trajectory confirms that `publish` cannot succeed without `floor_slabs` and `walls_with_openings`, as these are explicitly required by the target deliverable.  

**Alternative Explanations**  
- If `floor_slabs` and `walls_with_openings` are derived from earlier steps (e.g., `room_boundaries`), this dependency is unproven. However, the tool definitions imply these outputs must be explicitly generated.  

**Cited Observations**  
- **R19.step7**: `available_outputs` did not include `floor_slabs` or `walls_with_openings` at submission.  
- **Tool Definitions**: `build_floor_slabs` and `cut_openings` are required to produce outputs explicitly named in the `required_output` (`complete_model`).  

This skill emphasizes the necessity of completing both wall-network and floor/door-processing chains for publication, while preserving uncertainty about indirect dependencies.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Room Floor Slab Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms, process wall axes by splitting intersections (`split_intersections`), weld endpoints to form a wall network (`weld_endpoints`), trace rooms to define boundaries (`trace_rooms`), then build floor slabs (`build_floor_slabs`). Submission (`publish`) is valid once `floor_slabs` is in the confirmed inventory.

**Applicability:**  
- **Required Dependencies:**  
  - `split_intersections` → `split_axes` (needed for `weld_endpoints`).  
  - `weld_endpoints` → `wall_network` (required for `trace_rooms`).  
  - `trace_rooms` → `room_boundaries` (essential for `build_floor_slabs`).  
- **Starting Stock:** Must include `wall_axes` (as in this case).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `trace_rooms` bypass `split_intersections`/`weld_endpoints` if `wall_axes` are already networked?  
- **Evidence-Ruled Out:** Reusing incomplete `wall_axes` (without `split_intersections`) or skipping `trace_rooms` would fail to generate `room_boundaries`, which are explicitly required for `build_floor_slabs` (observed in trajectory R20).  

**Trajectory Support:**  
- **R20** confirms the sequence `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish` succeeds.  
- **Alternative Explanations:** Not tested—e.g., whether `stitch_sheets` or `calibrate_mosaic` could indirectly influence this workflow.  

**Submission Condition:**  
Only valid when `floor_slabs` is confirmed, as per the work order's `required_output`.
</trajectory_skill>