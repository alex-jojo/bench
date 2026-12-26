<trajectory_skill id="R01">


### Provisional Skill: Resolve Door Positions via Wall Network Processing

**Supported Rule**:  
To deliver door positions in model coordinates (`door_positions`), the following sequence is required:  
1. **Calibrate the assembled plan** (`calibrate_mosaic`) to produce `metric_mosaic`.  
2. **Extract wall axes** (`extract_wall_axes`) → **Split intersections** (`split_intersections`) → **Weld endpoints** (`weld_endpoints`) to generate a `wall_network`.  
3. Use `resolve_door_positions` to derive `door_positions` from the `wall_network`.  
4. Submit via `publish` once `door_positions` is confirmed in inventory.  

**Applicability**:  
- Observed in trajectory **R01** (success).  
- `door_positions` depends on `wall_network`, which requires `split_axes` and `wall_axes` as intermediate steps.  
- `calibrate_mosaic` (not `calibrate_east_sheet`/`calibrate_west_sheet`) was sufficient for metric alignment in this case.  

**Unresolved Cases**:  
- Untested: Whether `calibrate_east_sheet`/`calibrate_west_sheet` could substitute for `calibrate_mosaic` if source sheets were unaligned.  
- Evidence rules out: Need for `build_wall_footprints`, `extrude_walls`, or `cut_openings` (not required for `door_positions`).  

**Alternative Explanations**:  
- The `assembled_plan` in starting_stock may have already implied calibrated metrics, but `calibrate_mosaic` was explicitly used here.  
- Reordering `split_intersections` and `weld_endpoints` might fail due to dependency on `split_axes` preceding `wall_network`.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Floor Slab Generation Dependency

**Established Rule**:  
To deliver room floor slabs (`floor_slabs`), the `build_floor_slabs` tool **must be executed** after room boundaries are identified via `trace_rooms`. The trajectory shows that `trace_rooms` (step 7) successfully generated `room_boundaries`, but the required `floor_slabs` were never produced, leading to publication rejection. This confirms that `build_floor_slabs` is a missing dependency in the workflow.

**Observations**:  
- `trace_rooms` (step 7) was completed, producing `room_boundaries`, but no subsequent call to `build_floor_slabs` was made.  
- The final inventory lacked `floor_slabs`, which is explicitly required for the deliverable.  
- The failed `publish` attempt (step 8) indicates the system correctly rejected submission without the target output.  

**Untested Possibility vs. Evidence-Ruled-Out Cases**:  
- **Untested**: Could `floor_slabs` be derived from `wall_footprints` or `wall_solids`? No evidence supports this; the tools explicitly name outputs, and `build_floor_slabs` is the only producer of `floor_slabs`.  
- **Ruled Out**: The assumption that `trace_rooms` alone suffices for floor slab delivery is invalid. The trajectory confirms that `build_floor_slabs` is a required, unexecuted step.  

**Alternative Explanations Preserved**:  
- The agent may have misjudged dependencies (e.g., conflating room boundaries with floor slab generation).  
- Resource constraints (e.g., work units) might have prevented `build_floor_slabs` from being called, but this is not indicated in the trajectory.  

**Applicability**:  
This rule applies to tasks requiring `floor_slabs` when `room_boundaries` are present but `floor_slabs` are absent. Trajectory `R02` (steps 1–8) directly supports this.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Wall Model Construction

**Supported Rule**:  
To deliver `walls_with_openings`, the required sequence is:  
1. `extract_wall_axes` → `split_intersections` → `weld_endpoints` (to produce `wall_network`).  
2. **`extrude_walls`** (to generate `wall_solids`) → **`resolve_door_positions`** (to produce `door_positions`) → **`cut_openings`** (to produce `walls_with_openings`).  

**Applicability**:  
- Observed in trajectory **R03**: Steps up to `weld_endpoints` (step 3) were valid, but `extrude_walls` was skipped. Instead, `build_floor_slabs` (unrelated to `walls_with_openings`) was performed, and `publish` failed due to missing `walls_with_openings`.  
- Evidence confirms **`extrude_walls` is required** before `cut_openings` to generate the target output.  

**Unresolved Cases**:  
- The necessity of `trace_rooms` or `build_floor_slabs` for this task is untested (steps 5–6 in R03 had no reward).  
- Alternative paths (e.g., reordering `resolve_door_positions` before `extrude_walls`) are not ruled out by this single example.  

**Key Observation**:  
Trajectory R03 failed because `cut_openings` was never executed, despite `resolve_door_positions` being completed. This establishes that **`extrude_walls` is a prerequisite for `cut_openings`**, but does not confirm whether `resolve_door_positions` must precede or follow `extrude_walls`.  

**Cited Trajectory**: R03 (process_score 0.5 at publication attempt).
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Floor Plan Completion Workflow

**Supported Rule:**  
To deliver a complete floor-plan model with rooms and door openings, **build_floor_slabs** must be executed after establishing room boundaries via **trace_rooms**, and **walls_with_openings** must be generated through **extrude_walls** → **resolve_door_positions** → **cut_openings**.  

**Applicability:**  
- Observed in trajectory R04:  
  - `trace_rooms` (step 3) produced `room_boundaries`, followed by `build_floor_slabs` (step 4) to create `floor_slabs`.  
  - `resolve_door_positions` (step 2) was executed but **without prior `extrude_walls`**, leaving `wall_solids` unproduced, making `cut_openings` infeasible.  
  - Submission failed because `walls_with_openings` (required for `complete_model`) was never generated.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Whether `extrude_walls` could have been executed earlier (e.g., before `trace_rooms`) to enable `cut_openings`.  
- **Ruled Out:** The assumption that `floor_slabs` alone suffices for `complete_model` (submission failed despite `floor_slabs` being present).  

**Alternative Explanations:**  
- Missing `extrude_walls` might stem from misinterpreting dependencies (e.g., assuming `wall_axes`/`wall_network` directly enable wall generation).  
- `resolve_door_positions` alone does not produce `walls_with_openings` without `cut_openings` acting on `wall_solids`.  

**Trajectory Evidence:**  
- R04 steps 1–4 confirm `wall_network` and `door_positions` are insufficient for publication.  
- The failed `publish` (step 5) validates that `walls_with_openings` is a required artifact not achieved in this instance.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for FP02 Room Floors (Trajectory R05)

**Supported Rule:**  
When the target is *"Deliver the floor slab for every enclosed room"* and the required output is `floor_slabs`, the sequence **weld_endpoints → trace_rooms → build_floor_slabs → publish** is valid. This sequence leverages pre-existing `assembled_plan`, `split_axes`, and `wall_axes` in starting_stock to generate `wall_network`, `room_boundaries`, and finally `floor_slabs` for publication.

**Observations:**  
- `weld_endpoints` (producing `wall_network`) was required to establish wall connectivity before tracing rooms.  
- `trace_rooms` (producing `room_boundaries`) depended on the completed `wall_network`.  
- `build_floor_slabs` succeeded only after `room_boundaries` were available.  
- Publication was valid once `floor_slabs` were in the inventory.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Alternative sequences (e.g., reordering `trace_rooms` and `weld_endpoints`) or using different tools (e.g., `build_wall_footprints` instead of `weld_endpoints`) are not ruled out by this trajectory.  
- **Ruled Out:** No evidence supports skipping `weld_endpoints` or `trace_rooms` in this specific workflow.  

**Limitations:**  
This rule applies only to this instance’s starting_stock and target. A single example cannot confirm universal dependencies (e.g., whether `split_axes` is strictly required for `trace_rooms`). Alternative explanations (e.g., `split_axes` derived from another tool) remain plausible.  

**Cited Trajectory:** R05 (task_success: true).
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Wall Model Construction with Openings

**Observed Dependencies (from trajectory R06):**  
1. **`split_intersections`** (on `wall_axes`) must precede **`weld_endpoints`** to form a connected wall network.  
2. **`build_wall_footprints`** requires `wall_network` (from `weld_endpoints`) to generate wall base geometry.  
3. **`extrude_walls`** depends on `wall_footprints` to create full-height wall solids.  
4. **`resolve_door_positions`** must occur before **`cut_openings`** to define openings in model coordinates.  
5. **`cut_openings`** on `wall_solids` (post-extrusion) produces the final `walls_with_openings` required for delivery.  

**Applicability:**  
- Starting inventory included `assembled_plan`, `wall_axes`, and `metric_mosaic`, bypassing calibration/sheet-stitching steps.  
- Submission via **`publish`** is valid only when `walls_with_openings` is confirmed in inventory.  

**Unresolved Cases:**  
- Untested possibilities: Could `trace_rooms` or `build_floor_slabs` be omitted? (Not ruled out by this trajectory.)  
- Alternative orders: Could `resolve_door_positions` precede `extrude_walls`? (Not validated here; depends on input availability.)  

**Note:** This trajectory does not confirm universal rules (e.g., "always require `split_intersections` first"), only the sequence that succeeded in this case.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Door Position Calibration Dependency

**Supported Rule:**  
To deliver door positions in model coordinates (`door_positions`), the `resolve_door_positions` tool must be executed after establishing a `wall_network`. This is inferred from the failure of the final `publish` step, which lacked the required `door_positions` output. The trajectory shows that `split_intersections` → `weld_endpoints` → `wall_network` was completed, but `resolve_door_positions` (the only producer of `door_positions`) was never invoked.

**Applicability:**  
- **Required for publication:** The `door_positions` output is explicitly required for the target "Door-position table."  
- **Precondition:** `resolve_door_positions` depends on `wall_network` (produced by `weld_endpoints`) and likely `assembled_plan` (present in starting_stock).  

**Unresolved Cases:**  
- The trajectory does not confirm whether `resolve_door_positions` would succeed if called, as the order was voided by the failed `publish`.  
- Alternative paths (e.g., using `metric_mosaic` or `source_sheets` directly) are not tested here.  

**Evidence:**  
- Trajectory R07: `wall_network` was confirmed (step 2), but `door_positions` was absent when `publish` was called (step 4).  
- The `resolve_door_positions` tool is the only producer of `door_positions` (per tool definitions).  

**Actionable Insight:**  
Future tasks requiring `door_positions` must include `resolve_door_positions` after `wall_network` is confirmed. Reordering steps to prioritize this dependency may improve success rates.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Floor Slab Dependency for Model Completion

**Observations from Trajectory R08:**
- The work order required a `complete_model` with room floors and walls including door openings.
- Steps successfully completed: wall axes extraction, splitting intersections, welding endpoints, wall footprint construction, wall extrusion, door positioning, and cutting openings (`walls_with_openings` produced).
- **Publication failed** despite these steps, indicating missing deliverable components.

**Established Requirements:**
- The `complete_model` necessitates **both** `walls_with_openings` (achieved) **and** `floor_slabs` (not produced in this trajectory).
- The `build_floor_slabs` tool was never invoked, and its output (`floor_slabs`) is absent from the final inventory.

**Untested Possibility vs. Ruled-Out Cases:**
- **Ruled out:** The deliverable cannot be completed without `floor_slabs` (evidenced by the failed publication).
- **Untested:** Whether alternative workflows (e.g., deriving floors from `assembled_plan` without explicit `build_floor_slabs`) could satisfy the requirement.

**Actionable Rule:**
- To fulfill a `complete_model` deliverable, **`build_floor_slabs` must be executed** after wall operations, as it is not implicitly generated from existing outputs like `assembled_plan` or `metric_mosaic`.

**Unresolved Case:**
- Whether `floor_slabs` could be inferred from other outputs (e.g., `room_boundaries`) remains untested in this instance.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Model Assembly Workflow

**Established Rules:**
- **Extrude walls** (`extrude_walls`) must precede **cutting openings** (`cut_openings`) to generate `wall_solids` as a prerequisite for `walls_with_openings`.
- **Resolve door positions** (`resolve_door_positions`) is required before `cut_openings` to define opening locations in model coordinates.
- **Trace rooms** (`trace_rooms`) must occur before **building floor slabs** (`build_floor_slabs`) to establish `room_boundaries` as input for floor slab generation.
- **Publication** (`publish`) is valid only when `floor_slabs` and `walls_with_openings` are confirmed in inventory, alongside pre-existing `assembled_plan` and `metric_mosaic`.

**Observations from Trajectory R09:**
- The successful delivery of `complete_model` relied on the sequence:  
  `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish`.
- Pre-existing inventory (`assembled_plan`, `wall_network`, etc.) eliminated the need for calibration or stitching steps.

**Untested Possibilities:**
- Could `trace_rooms` be deferred until after `build_floor_slabs`? (Not ruled out, but trajectory R09 used the observed order.)
- Is `wall_network` a redundant input if `wall_solids` are already present? (Unconfirmed; trajectory R09 reused it but did not test its necessity.)

**Alternative Explanations:**
- The success might depend on `metric_mosaic` being pre-calibrated, but this was not explicitly tested in this trajectory.
- Reordering `resolve_door_positions` and `cut_openings` (if `door_positions` could be derived post-`walls_with_openings`) remains unvalidated. 

**Caveat:**  
A single trajectory cannot confirm universal dependencies. For example, `split_axes` and `wall_axes` were unused here but might be required in other cases. Always verify inventory completeness before submission.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Wall Model Preparation Workflow

**Supported Rule:**  
To deliver `walls_with_openings`, the required sequence is:  
`build_wall_footprints` → `weld_endpoints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  

**Applicability:**  
- The trajectory (R10) failed to publish because `walls_with_openings` was never generated.  
- Observations confirm that no wall-related outputs (`wall_solids`, `door_positions`, etc.) were produced.  
- The steps taken (e.g., `stitch_sheets`, `calibrate_mosaic`, `split_intersections`) pertain to plan calibration and analysis, not wall generation.  

**Unresolved Cases:**  
- **Untested Possibility:** The correct wall workflow might require prior calibration of fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) before `stitch_sheets`.  
- **Evidence-Ruled-Out Possibility:** The current path (axes extraction, plan stitching) alone cannot fulfill the deliverable.  

**Alternative Explanations:**  
- The `metric_mosaic` and `split_axes` outputs might be prerequisites for wall footprint generation, but this dependency is untested.  
- The failure to call `inspect` after intermediate steps may have obscured missing prerequisites.  

**Trajectory Evidence:**  
- R10’s final `publish` attempt failed due to missing `walls_with_openings`.  
- Available outputs after step 5 included `split_axes` and `wall_axes`, but not wall solids or openings.  

**Conclusion:**  
A successful deliverable requires explicitly generating wall solids and cutting openings, which were omitted in this trajectory.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Floor Slab Generation Workflow

**Supported Rules:**  
- To generate `floor_slabs` for enclosed rooms, the following sequence is required:  
  1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
  2. **Split intersections** (`split_intersections`) to resolve axis crossings.  
  3. **Weld endpoints** (`weld_endpoints`) to form continuous wall networks.  
  4. **Trace rooms** (`trace_rooms`) to identify room boundaries from the wall network.  
  5. **Build floor slabs** (`build_floor_slabs`) using the traced room boundaries.  

**Applicability:**  
- This workflow applies when the starting inventory includes `assembled_plan` and `metric_mosaic` (as in trajectory R11).  
- The required output `floor_slabs` depends on `room_boundaries`, which is derived from processing wall axes and networks.  

**Observations from R11:**  
- All steps (extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs) were necessary and sufficient to produce `floor_slabs`.  
- Publication (`publish`) succeeded only after `floor_slabs` was confirmed in the inventory.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `calibrate_east_sheet`/`calibrate_west_sheet` or `extrude_walls` are redundant here (not required for floor slabs).  
- **Ruled Out:** Steps like `cut_openings` or `resolve_door_positions` are unnecessary for this task, as the deliverable does not require wall openings or door placements.  

**Alternative Explanations:**  
- The starting_stock’s `assembled_plan` and `metric_mosaic` may already encode room boundaries, but trajectory R11 confirms that explicit `trace_rooms` processing is still required to derive `room_boundaries`.  
- A single example (R11) does not confirm that this sequence is universally required; other tasks might bypass steps if starting_stock includes precomputed `room_boundaries`.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: **Construct Complete Floor-Plan Model**

**Supported Rules:**  
- To deliver `complete_model` (room floors + walls with door openings), **build_floor_slabs** and **cut_openings** are required.  
- **extrude_walls** must precede **cut_openings** to generate wall solids for openings.  
- **resolve_door_positions** is necessary to locate openings in model coordinates before cutting.  
- **trace_rooms** and **build_wall_footprints** are needed to define room boundaries and wall footprints.  

**Applicability:**  
- Starting from `assembled_plan`, `wall_network`, and `split_axes` (already in `starting_stock`), the trajectory confirms that **build_wall_footprints** → **extrude_walls** → **resolve_door_positions** → **cut_openings** → **trace_rooms** → **build_floor_slabs** → **publish** is a valid sequence.  
- **calibrate_east_sheet**, **calibrate_west_sheet**, and **stitch_sheets** were not required, as `assembled_plan` and `metric_mosaic` were already present.  

**Unresolved Cases:**  
- No evidence rules out alternative sequences (e.g., reordering **trace_rooms** or **build_floor_slabs**).  
- Unclear if **weld_endpoints** or **split_intersections** could be omitted if `wall_network` and `split_axes` are already provided.  

**Observations from Trajectory R12:**  
- All required outputs (`walls_with_openings`, `floor_slabs`, `room_boundaries`) were confirmed in `available_outputs` before **publish**.  
- **process_score** incremented with each critical step, confirming their necessity for `complete_model`.  

**Note:** This skill applies only to instances where `assembled_plan`, `wall_network`, and `split_axes` are pre-existing. Repeating steps or recalibrating sheets would void the candidate.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Door Position Delivery Requires Resolve Door Positions

**Observations Establish:**  
In trajectory R13, the work order failed publication because `door_positions` (the required output) was never generated. The steps executed (`weld_endpoints`, `build_wall_footprints`, `extrude_walls`) produced `wall_network`, `wall_footprints`, and `wall_solids`, but none of these outputs satisfy the target requirement for `door_positions`. This establishes that **`resolve_door_positions` must be executed** to fulfill the deliverable, as it is the only tool producing `door_positions`.

**Untested Possibility vs. Ruled-Out Cases:**  
- **Ruled Out:** The trajectory confirms that **extruding walls alone** (via `extrude_walls`) or building wall footprints does not generate `door_positions`. These steps are insufficient for the target.  
- **Untested:** Whether alternative workflows (e.g., using `split_intersections` or `trace_rooms` prior to `resolve_door_positions`) could improve accuracy or efficiency remains untested in this case.  

**Applicability & Limitations:**  
This rule applies to work orders requiring `door_positions` when `resolve_door_positions` is available. However, a single trajectory cannot confirm *always* requires this step (e.g., if `door_positions` were precomputed in starting_stock). Future tasks should verify if `resolve_door_positions` is mandatory or if other dependencies could substitute it.  

**Cited Evidence:**  
- Trajectory R13: `publish` failed due to missing `door_positions` despite completing wall-related steps.  
- No tool in the trajectory produced `door_positions` except `resolve_door_positions`, which was never invoked.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Wall Model Construction with Openings

**Supported Rules**  
- **Required Sequence**:  
  1. `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`  
  2. **Prerequisites**:  
     - `build_wall_footprints` requires no prior outputs (starting_stock includes `wall_network`, which may enable wall footprint derivation).  
     - `extrude_walls` depends on `wall_footprints` (produced in step 1).  
     - `resolve_door_positions` requires `wall_solids` (produced in step 2).  
     - `cut_openings` depends on `wall_solids` (step 2) and `door_positions` (step 3).  

**Applicability**  
- This sequence is valid when:  
  - Starting_stock lacks `wall_footprints`, `door_positions`, and `walls_with_openings`.  
  - The deliverable explicitly requires `walls_with_openings`.  
- **Confirmed Inventory**: After step 4, `walls_with_openings` is available, enabling `publish`.  

**Unresolved Cases**  
- **Untested Possibilities**:  
  - Could `resolve_door_positions` be executed before `extrude_walls`? (Not tested; `resolve_door_positions` requires `wall_solids` per tool description.)  
  - Is `wall_network` in starting_stock sufficient to infer `wall_footprints` without `build_wall_footprints`? (Unproven; trajectory assumes `build_wall_footprints` is needed.)  
- **Evidence-Ruled-Out**:  
  - No need for `stitch_sheets` or `calibrate_*` tools (as `assembled_plan` and `metric_mosaic` are already in starting_stock).  
  - No dependency on `trace_rooms` or `split_intersections` (room_boundaries and split_axes are already present).  

**Trajectory Evidence**  
- **R14**: Steps 1–5 confirm the sequence completes the task successfully.  
- **Observations**: `walls_with_openings` is the only missing required output in starting_stock, and its creation via `cut_openings` enables publication.  

**Alternative Explanations**  
- If `wall_footprints` could be derived from `wall_network` (starting_stock), `build_wall_footprints` might be redundant. However, this is untested and contradicted by the trajectory’s explicit use of the tool.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Floor Slab Dependency

**Observations from Trajectory R15:**  
- The `publish` action failed because `floor_slabs` (required output) was never generated.  
- The `build_floor_slabs` tool was not executed, despite `wall_solids` and `walls_with_openings` being present.  
- Starting inventory included `wall_network`, `wall_footprints`, and `split_axes`, but no floor-related outputs.  

**Established Rule:**  
To deliver `floor_slabs`, the `build_floor_slabs` tool must be executed **after** wall-related operations (`extrude_walls`, `cut_openings`) but **before** submission.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Could `floor_slabs` be derived from `wall_footprints` or `room_boundaries` without explicit processing? (Not confirmed; `build_floor_slabs` is the only tool producing it.)  
- **Ruled Out:** The failure of `publish` confirms that `floor_slabs` is strictly required for acceptance, and its absence invalidates submission.  

**Alternative Explanations Preserved:**  
- The trajectory did not attempt `trace_rooms` or `build_wall_footprints`, which might indirectly influence room boundaries. However, the direct dependency on `build_floor_slabs` remains unambiguous.  

**Actionable Insight:**  
Always invoke `build_floor_slabs` when `floor_slabs` is the target, ensuring it follows wall-solid generation and precedes submission.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Build Floor Slabs for Complete Model Delivery**

**Observations Established**  
- The trajectory R16 attempted to publish a deliverable after completing wall-related operations (e.g., `walls_with_openings`, `room_boundaries`) but failed.  
- The `starting_stock` included `assembled_plan`, `metric_mosaic`, and `wall_axes`, but **`floor_slabs`** were never produced or referenced in available outputs.  
- The required output `complete_model` (room floors + walls with openings) was not achieved, suggesting **floor_slabs** are a missing dependency for publication.  

**Untested Possibility**  
- The failure to publish might be resolved by executing `build_floor_slabs` (not tested in this trajectory).  

**Evidence Rules Out**  
- The current sequence of operations (without `floor_slabs`) is insufficient for publication.  

**Alternative Explanations**  
- Other untested dependencies (e.g., `build_wall_footprints` or `calibrate_mosaic`) could also contribute, but the absence of `floor_slabs` directly conflicts with the "room floors" requirement.  

**Applicability**  
- This rule applies to tasks requiring `complete_model` when `floor_slabs` are not in the inventory.  

**Unresolved Cases**  
- Whether `floor_slabs` are strictly required or if alternative outputs (e.g., `room_boundaries`) could substitute remains untested.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rule**:  
To deliver a complete floor-plan model with rooms and walls including door openings, **build wall footprints** → **extrude walls** → **cut openings** → **trace rooms** → **build floor slabs** is a valid sequence when starting with `assembled_plan`, `door_positions`, and `wall_network` in the inventory. This sequence ensures all required artifacts (`walls_with_openings`, `room_boundaries`, `floor_slabs`) are produced before submission.

**Applicability**:  
- **Observations**: Trajectory R17 confirmed that these steps completed the deliverable with `publish` acceptance. The starting stock included `assembled_plan`, `door_positions`, and `wall_network`, which are prerequisites for `extrude_walls` and `cut_openings`.  
- **Dependencies**: `extrude_walls` requires `wall_network`; `cut_openings` requires `wall_solids` (produced by `extrude_walls`). `trace_rooms` depends on `wall_axes` (already in starting stock).  

**Unresolved Cases**:  
- **Untested Possibilities**: Alternative sequences (e.g., `stitch_sheets` → `calibrate_mosaic` first) might also work if starting stock differs.  
- **Evidence-Ruled-Out Cases**: Repeating operations (e.g., re-running `build_wall_footprints`) would void the candidate, as confirmed by the "single-use" rule in the context.  

**Caveats**:  
This rule applies only to instances where `assembled_plan`, `door_positions`, and `wall_network` are pre-existing. Other starting stocks may require `stitch_sheets` or `calibrate_east/west_sheet` first.  

**Trajectory Reference**:  
- R17: Steps 1–6 confirmed the sequence, with `process_score` reaching 1.0 upon successful `publish`.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Wall Opening Fabrication Sequence  
**Applicable Rule:** To deliver *walls_with_openings*, execute:  
1. **`build_wall_footprints`** (requires no inputs, produces wall_footprints).  
2. **`extrude_walls`** (requires wall_footprints, produces wall_solids).  
3. **`resolve_door_positions`** (requires wall_solids, produces door_positions).  
4. **`cut_openings`** (requires wall_solids + door_positions, produces walls_with_openings).  
5. **`publish`** (requires walls_with_openings in inventory).  

**Observations from R18:**  
- Starting_stock included wall_network and wall_axes, but they were unused.  
- `resolve_door_positions` depended on prior wall_solids (from extrude_walls).  
- `cut_openings` required door_positions (generated in step 3) and wall_solids (from step 2).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Could `stitch_sheets` or `calibrate_mosaic` be bypassed? (Not relevant here; starting_stock already included assembled_plan.)  
- **Ruled Out:** No need for `trace_rooms` or `build_floor_slabs` (already in starting_stock).  

**Limitations:**  
- This sequence assumes wall_footprints are valid; no validation step was performed.  
- Alternative paths (e.g., using wall_network instead of wall_footprints) remain untested.  

**Cited Evidence:** Trajectory R18 (steps 1–5).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Cut Openings in Walls

**Supported Rule:**  
To deliver `walls_with_openings`, the `cut_openings` tool must be executed **after** `extrude_walls` (to generate `wall_solids`) and `resolve_door_positions` (to obtain `door_positions`). This sequence ensures the wall solids are ready and openings are located before cutting.

**Applicability:**  
Observed in trajectory **R19**:  
- `extrude_walls` (step 1) produced `wall_solids`.  
- `resolve_door_positions` (step 2) produced `door_positions`.  
- However, `cut_openings` was never executed, leaving `walls_with_openings` unproduced.  
- The failed `publish` (step 4) confirmed the required output was missing.  

**Untested Possibility:**  
Whether `trace_rooms` (step 3) or other steps like `build_floor_slabs` are strictly necessary for `cut_openings` remains untested in this case.  

**Evidence Rules Out:**  
- Omitting `cut_openings` entirely (as in R19) definitively prevents fulfillment of the work order.  
- Reordering `cut_openings` before `extrude_walls` would fail due to missing `wall_solids`.  

**Alternative Explanations Preserved:**  
- Could `resolve_door_positions` be deferred until after `cut_openings`? Unlikely, as door positions are required to define where openings are cut.  
- Might `trace_rooms` or `build_wall_footprints` influence `cut_openings`? Not confirmed here; their role in this specific workflow is unresolved.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor-Plan Model Assembly Workflow

**Established Rules from Observations (Trajectory R20):**
1. **Floor and Wall Construction Sequence**  
   - `build_floor_slabs` (requires no inputs) must precede `extrude_walls` (requires `wall_footprints`).  
   - `build_wall_footprints` (requires no inputs) is prerequisite for `extrude_walls` (produces `wall_solids`).  
   - `extrude_walls` (produces `wall_solids`) is required before `resolve_door_positions` (requires `wall_solids` implicitly).  

2. **Door Integration Dependency**  
   - `resolve_door_positions` (produces `door_positions`) must occur before `cut_openings` (requires `door_positions` and `wall_solids`).  
   - `cut_openings` (produces `walls_with_openings`) is necessary for final deliverable completeness.  

3. **Publication Triggers**  
   - `publish` succeeds only when `floor_slabs`, `walls_with_openings`, and all `starting_stock` artifacts (e.g., `assembled_plan`, `room_boundaries`) are confirmed in inventory.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `trace_rooms` or `split_intersections` could be omitted if `room_boundaries` and `split_axes` are already in `starting_stock`.  
- **Ruled Out:** Repeating operations (e.g., re-running `build_floor_slabs`) voids the candidate, as observed in the irreversible failure condition.  

**Alternative Explanations Preserved:**  
- The order of `extrude_walls` and `resolve_door_positions` might be reordered if `door_positions` could be resolved before wall extrusion (not tested here).  
- `calibrate_*` tools (e.g., `calibrate_east_sheet`) were unused in this trajectory, so their necessity for deliverables remains unproven.  

**Applicability:**  
This workflow applies to tasks requiring floor/wall construction with scheduled openings, given `starting_stock` includes `assembled_plan`, `wall_network`, and `room_boundaries`.
</trajectory_skill>