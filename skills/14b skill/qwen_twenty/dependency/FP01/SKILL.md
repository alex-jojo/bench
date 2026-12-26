<trajectory_skill id="R01">


### Provisional Skill: Door Position Calibration Workflow

**Supported Rules & Applicability**  
- **Required Sequence**: To deliver `door_positions`, calibrate all missing drawing fragments (e.g., `calibrate_west_sheet` in this case), stitch sheets into an `assembled_plan`, extract and split wall axes, weld endpoints into a `wall_network`, then resolve door positions via `resolve_door_positions`.  
- **Dependency Chain**:  
  `door_positions` → `wall_network` (via `weld_endpoints`) → `split_axes` (via `split_intersections`) → `wall_axes` (via `extract_wall_axes`) → `assembled_plan` (via `stitch_sheets`) → `west_metric`/`east_metric` (via calibration).  
- **Starting Stock**: If `east_metric` is already present (as in this case), only calibrate missing fragments (e.g., `west_metric`).  

**Observations from Trajectory R01**  
- Successfully produced `door_positions` by calibrating `west_sheet`, stitching sheets, processing axes, and resolving door positions.  
- Confirmed that `resolve_door_positions` depends on a complete `wall_network`, which requires `split_axes` and `wall_axes`.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**: Whether `calibrate_east_sheet` is required if `east_metric` is not in starting stock (assumed here to be pre-provided).  
- **Ruled Out**: Irrelevance of `build_floor_slabs` or `extrude_walls` for this deliverable; no evidence of dependency on `room_boundaries` or `floor_slabs`.  

**Alternative Explanations**  
- If `east_metric` were missing, `calibrate_east_sheet` would also be required.  
- The order of `split_intersections` and `weld_endpoints` could theoretically be reordered, but the trajectory confirms the tested sequence as valid.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: **Room Floor Slab Workflow**

**Supported Rules**  
- **To deliver floor slabs for enclosed rooms**, the following sequence is required:  
  1. Calibrate the east fragment (`calibrate_east_sheet`) to complete metric data.  
  2. Stitch fragments into an assembled plan (`stitch_sheets`) using existing `west_metric` from starting stock.  
  3. Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to form a coherent wall network.  
  4. Trace enclosed rooms (`trace_rooms`) to define boundaries.  
  5. Use room boundaries to build floor slabs (`build_floor_slabs`).  
  6. Submit via `publish` once `floor_slabs` is confirmed in inventory.  

**Applicability**  
- This workflow applies when the target is **room floor slabs** and the starting stock includes `west_metric` but lacks `east_metric`.  
- The sequence assumes **no prior wall solids or openings** are required (e.g., `cut_openings` or `extrude_walls` are not used here).  

**Unresolved Cases**  
- **Untested possibilities**:  
  - Could `calibrate_west_sheet` have been omitted if `west_metric` was already sufficient?  
  - Could `split_intersections` and `weld_endpoints` be reordered?  
- **Ruled out by evidence**:  
  - Steps involving `door_positions`, `walls_with_openings`, or `metric_mosaic` are unnecessary for this task.  
  - Reusing `wall_footprints` or `room_boundaries` from prior processing is not required here.  

**Trajectory Evidence**  
- **R02** confirms that `floor_slabs` depends on `room_boundaries`, which requires a complete wall network (`wall_network`).  
- `stitch_sheets` and `calibrate_east_sheet` are mandatory to assemble the plan before tracing rooms.  

**Alternative Explanations**  
- If `assembled_plan` were pre-supplied, `calibrate_east_sheet` and `stitch_sheets` might be skipped.  
- A different starting stock (e.g., missing `west_metric`) would require recalibrating both fragments.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Floor Slab Dependency for Model Completion

**Supported Rule:**  
To deliver the `complete_model` (room floors and walls with door openings), **`build_floor_slabs`** must be executed after `walls_with_openings` are prepared. This is inferred from the trajectory where publication failed despite completing `cut_openings` (producing `walls_with_openings`), but `floor_slabs` were never generated.

**Applicability:**  
- **Required Outputs:** The target explicitly demands "room floors and walls with all scheduled door openings." The trajectory's `starting_stock` included `assembled_plan`, `split_axes`, and `wall_axes`, but `floor_slabs` were absent in all observations.  
- **Critical Missing Step:** The trajectory omitted `build_floor_slabs`, which produces `floor_slabs` (a direct prerequisite for the deliverable). The failed `publish` action confirms that `floor_slabs` were not in the inventory when submission was attempted.

**Unresolved Cases:**  
- **Untested Possibility:** Could `floor_slabs` have been derived from `assembled_plan` or `room_boundaries` (not explicitly produced in the trajectory)?  
- **Evidence-Ruled-Out Possibility:** The trajectory confirms that `build_floor_slabs` was never called, and its absence directly correlates with the rejected publication. Repeating the failed steps without adding `floor_slabs` would likely reproduce the failure.

**Trajectory Evidence:**  
- **ID R03:** Steps 1–5 completed `wall_network`, `wall_solids`, `door_positions`, and `walls_with_openings`, but `floor_slabs` were never in `available_outputs`. The final `publish` attempt failed, indicating incomplete deliverables.  
- **Observation:** `process_score` reached 0.625 before submission, but the missing `floor_slabs` blocked acceptance.  

**Alternative Explanations Preserved:**  
- The system might require `trace_rooms` to generate `room_boundaries` as an intermediate step for `build_floor_slabs`, but this was not tested in the trajectory.  
- `floor_slabs` might depend on `metric_mosaic` (from `calibrate_mosaic`), but this tool was unused in the trajectory.  

**Actionable Insight:**  
Future tasks must include `build_floor_slabs` after `walls_with_openings` to satisfy the deliverable.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: **Cut Openings in Wall Solids to Achieve Deliverable**

**Supported Rules:**
- To deliver `walls_with_openings`, the **cut_openings** tool must be executed after resolving door positions (`resolve_door_positions`) and generating wall solids (`extrude_walls`). 
- The trajectory shows that `resolve_door_positions` (step 1) was necessary but insufficient for publication, as `walls_with_openings` was missing. 
- The failure to submit (step 4) confirms that `cut_openings` was never invoked, which is required to produce the target output.

**Applicability:**
- This rule applies when the deliverable explicitly requires `walls_with_openings` and the inventory includes `door_positions` and `wall_solids` (or their prerequisites). 
- Trajectory **R04** demonstrates that skipping `cut_openings` results in rejected publication, even if other steps like `trace_rooms` or `build_floor_slabs` are completed.

**Unresolved Cases:**
- Whether `extrude_walls` (to generate `wall_solids`) was omitted due to starting_stock assumptions (e.g., `wall_footprints` might imply `wall_solids` already exist). 
- Alternative paths (e.g., reusing `wall_network` instead of `extrude_walls`) remain untested but are not ruled out by the evidence.

**Observations from R04:**
- `resolve_door_positions` (step 1) earned a reward, indicating it is a required operation for the task. 
- `publish` (step 4) failed because `walls_with_openings` was not in the inventory, confirming the necessity of `cut_openings`. 
- The process score of 0.25 after step 1 suggests only one of four required operations was completed, likely `resolve_door_positions`.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Opening Fabrication Sequence

**Supported Rule**:  
To deliver `walls_with_openings`, the required sequence is:  
1. **Build wall footprints** (`build_wall_footprints`)  
2. **Extrude walls** (`extrude_walls`) to create `wall_solids`  
3. **Resolve door positions** (`resolve_door_positions`)  
4. **Cut openings** (`cut_openings`)  

**Applicability**:  
- Confirmed by trajectory **R05**, where these steps succeeded with no voided candidates.  
- Starting stock included `wall_network` and `split_axes`, but `wall_solids` and `door_positions` were explicitly required for `cut_openings`.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled out**: Calibration of fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or stitching sheets (`stitch_sheets`) were unnecessary here, as `assembled_plan` was already in starting_stock.  
- **Untested**: Whether `trace_rooms` or `build_floor_slabs` could be omitted in other cases (not required for `walls_with_openings`).  

**Alternative Explanations**:  
- If `wall_solids` were missing, `extrude_walls` would be mandatory. If `door_positions` were absent, `resolve_door_positions` would be required. This trajectory does not confirm dependencies beyond the observed path.  

**Observations**:  
- Trajectory **R05** validates the sequence but does not establish it as universally required (e.g., `build_wall_footprints` might be redundant if `wall_network` sufficed).  
- Submission via `publish` was valid only after `walls_with_openings` was confirmed in available_outputs.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Floor Slab Delivery Workflow

**Supported Rules**  
1. **Calibration & Assembly**: To prepare for floor slab generation, both `calibrate_west_sheet` and `calibrate_east_sheet` must be completed to produce `west_metric` and `east_metric`, which are prerequisites for `stitch_sheets` (producing `assembled_plan`).  
2. **Wall Axis Extraction**: `extract_wall_axes` is required to generate `wall_axes` from the `assembled_plan`, enabling subsequent wall network operations.  
3. **Room Boundary Identification**: `trace_rooms` must be executed to derive `room_boundaries` from the wall axes, which is a direct prerequisite for `build_floor_slabs`.  
4. **Publishing Dependency**: The `publish` tool can only succeed when `floor_slabs` is confirmed in the inventory, which depends on completing `trace_rooms` and `build_floor_slabs`.  

**Applicability**  
- The trajectory **R06** demonstrates that publishing failed because `floor_slabs` was not generated (observed in step 4: `available_outputs` lacked `floor_slabs`).  
- The evidence rules out publishing before `build_floor_slabs` is executed.  

**Untested Possibilities**  
- Alternative sequences (e.g., reordering `extract_wall_axes` and `stitch_sheets`) might be valid but were not tested in this trajectory.  
- The role of `wall_network` or `weld_endpoints` in influencing `trace_rooms` remains unexplored.  

**Unresolved Cases**  
- Whether `calibrate_mosaic` or `metric_mosaic` are indirectly required for floor slab accuracy (not tested here).  
- If `door_positions` or `walls_with_openings` affect room boundary detection (no evidence in this case).  

**Action Plan for Future Tasks**  
1. Complete calibration of both drawing fragments (`calibrate_west_sheet`, `calibrate_east_sheet`).  
2. Stitch fragments into an `assembled_plan`.  
3. Extract `wall_axes` and trace rooms to obtain `room_boundaries`.  
4. Build `floor_slabs` using room boundaries.  
5. Submit via `publish` only when `floor_slabs` is confirmed.  

**Trajectory Evidence**  
- **R06**: Failed publication due to missing `floor_slabs`; confirmed dependency on `trace_rooms` and `build_floor_slabs`.  
- **Observation**: `publish` rejected in step 4 despite `assembled_plan` and `wall_axes` being present, establishing that `floor_slabs` is a mandatory pre-condition.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Door-Position Table (Instance FP01-R07)

**Supported Rules**  
- **Required Dependency Chain**:  
  `calibrate_east_sheet` → `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `resolve_door_positions` → `publish`  
  *(Observed in trajectory R07: Steps 1–4 completed successfully, but `resolve_door_positions` was omitted, leading to failed publication.)*  

- **Publication Prerequisite**:  
  `door_positions` must be in the inventory to use `publish` (evidenced by rejection at step 5).  

**Applicability**  
- Starting stock included `west_metric` and `source_sheets`, requiring calibration of the east fragment (`calibrate_east_sheet`) to enable `stitch_sheets`.  
- `split_intersections` (step 4) produces `split_axes`, which is a prerequisite for resolving door positions (`resolve_door_positions`).  

**Unresolved Cases**  
- **Untested Possibility**: Whether `resolve_door_positions` requires `wall_solids` or `room_boundaries` as inputs (not confirmed in this trajectory).  
- **Evidence-Ruled-Out**: Publishing without `door_positions` in inventory is invalid (trajectory R07’s failed submission confirms this).  

**Alternative Explanations**  
- If `resolve_door_positions` had been executed after step 4, the inventory would have included `door_positions`, enabling successful publication.  
- The task failure does not invalidate earlier steps (e.g., `calibrate_east_sheet`, `stitch_sheets`) but highlights a missing dependency in the workflow.  

**Cited Observations**  
- Trajectory R07: `available_outputs` after step 4 lacked `door_positions`, confirming the missing link.  
- `process_score` stagnated at 0.571 after step 4, indicating incomplete progress toward the deliverable.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Assemble Complete Floor-Plan Model

**Supported Rules**  
1. **Required Output Dependency**: The `complete_model` deliverable requires both `floor_slabs` (built via `build_floor_slabs`) and `walls_with_openings` (derived from `extrude_walls` → `wall_solids` → `cut_openings`).  
   - *Observation*: Trajectory R08 failed submission despite `floor_slabs` being present, indicating `walls_with_openings` were missing.  
   - *Applicability*: Confirmed by the rejection of `publish` when `walls_with_openings` were not in the inventory.  

2. **Processing Order Constraint**: `resolve_door_positions` (producing `door_positions`) must precede `cut_openings` to align openings with wall solids.  
   - *Observation*: `door_positions` were generated (step 5), but `cut_openings` was never executed.  
   - *Applicability*: `cut_openings` depends on `door_positions` and `wall_solids`, both of which were unproduced in R08.  

**Unresolved Cases**  
- **Alternative Paths**: Could `walls_with_openings` be derived without `extrude_walls`? Untested; the trajectory does not explore this.  
- **Resource Limits**: Whether `work_units` or `remaining_calls` could block `extrude_walls`/`cut_openings` is unconfirmed here.  

**Evidence-Ruled-Out Possibilities**  
- **Omission of Wall Processing**: The trajectory establishes that omitting `extrude_walls` and `cut_openings` definitively prevents `walls_with_openings`, which is critical for `complete_model`.  

**Cited Trajectory**  
- R08: Submission failed due to missing `walls_with_openings`, despite completing `floor_slabs` and `door_positions`.  

**Actionable Insight**  
To achieve `complete_model`, prioritize:  
1. `extrude_walls` (to generate `wall_solids`).  
2. `cut_openings` (using `door_positions` to produce `walls_with_openings`).  
3. Final `publish` only when both `floor_slabs` and `walls_with_openings` are confirmed.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Wall and Floor Construction Sequence**:  
   - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish`  
   *Observations (R09):* All required outputs (`walls_with_openings`, `room_boundaries`, `floor_slabs`) were generated in this order, enabling final publication.  

2. **Dependency on Pre-Existing Inventory**:  
   - Starting stock included `assembled_plan`, `split_axes`, `wall_network`, and metrics (`east_metric`, `west_metric`). No calibration or stitching steps were needed.  
   *Observations (R09):* Tools like `stitch_sheets` or `calibrate_mosaic` were unused, as their outputs were already present.  

3. **Publication Triggers**:  
   - `publish` succeeds only when `walls_with_openings`, `room_boundaries`, and `floor_slabs` are confirmed.  
   *Observations (R09):* Final inventory included all required artifacts before submission.  

**Unresolved Cases**  
- **Alternative Paths**: Could `weld_endpoints` or `split_intersections` replace `trace_rooms`? Untested; evidence does not rule this out.  
- **Reordering**: Could `build_floor_slabs` precede `cut_openings`? Unconfirmed; R09’s success depends on the observed sequence.  

**Evidence**  
- Trajectory R09: All steps earned reward=1, with process_score=1.0 at publication.  
- Invalid actions (e.g., repeating `extrude_walls`) would void the candidate, as seen in other episodes.  

**Applicability**  
- This skill applies to tasks requiring `complete_model` with doors and rooms. Adjustments may be needed if starting_stock lacks `wall_network` or `split_axes`.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Model Completion

**Supported Rule**:  
To deliver a complete floor-plan model with rooms and door openings, **extrude walls** → **resolve door positions** → **cut openings** → **trace rooms** → **build floor slabs** → **publish** is a valid sequence. This ensures wall solids are prepared before modifying them (cutting openings), rooms are defined before flooring, and all required artifacts (`walls_with_openings`, `floor_slabs`, `room_boundaries`) are present for publication.

**Observations from Trajectory R10**:  
- `extrude_walls` (producing `wall_solids`) was required before `cut_openings` (which needs wall solids as input).  
- `resolve_door_positions` (producing `door_positions`) was necessary to locate openings before cutting them.  
- `trace_rooms` (producing `room_boundaries`) preceded `build_floor_slabs`, aligning with the logical dependency of defining room geometry before creating slabs.  
- Publication succeeded only after all required outputs (`walls_with_openings`, `floor_slabs`, etc.) were confirmed in the inventory.

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: Alternative sequences (e.g., reordering `trace_rooms` and `build_floor_slabs`) or substituting tools (e.g., using `weld_endpoints` for wall network adjustments) were not explored in this trajectory.  
- **Ruled Out**: Repeating prior operations (e.g., rerunning `extrude_walls`) would void the candidate, as confirmed by the irreversible failure condition in the rules.  

**Limitations**:  
This rule applies to this instance’s specific deliverable (`complete_model`) and starting stock. Other configurations (e.g., missing `assembled_plan` or `split_axes`) may require different dependencies.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Wall Opening Workflow Dependency

**Observed Rule:**  
To deliver `walls_with_openings`, the following sequence must be completed:  
1. `build_wall_footprints` → `wall_footprints`  
2. `extrude_walls` → `wall_solids`  
3. `resolve_door_positions` → `door_positions`  
4. `cut_openings` → `walls_with_openings`  

**Applicability:**  
- The trajectory **R11** failed publication because `walls_with_openings` was never produced. The attempted `publish` action used only `assembled_plan`, which is unrelated to wall geometry.  
- The evidence rules out that `stitch_sheets` or calibration steps alone suffice for the target output.  

**Untested Possibility:**  
Whether `wall_footprints` can be derived from `assembled_plan` without explicit `build_wall_footprints` processing (e.g., via `trace_rooms` or `extract_wall_axes`).  

**Alternative Explanations Preserved:**  
- The `assembled_plan` might require additional processing (e.g., `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `wall_network`) to generate `wall_footprints` implicitly.  
- The `cut_openings` tool might accept `wall_network` as input instead of `wall_solids` (though this contradicts the tool's documented requirements).  

**Trajectory Evidence:**  
- R11's `publish` failed because `walls_with_openings` was missing despite completing `stitch_sheets`.  
- No steps in R11 produced `wall_solids`, `door_positions`, or `walls_with_openings`.  

**Conclusion:**  
Publication requires explicit completion of the wall-opening workflow. Reordering or substituting steps (e.g., skipping `build_wall_footprints`) is untested and risks failure.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Room Floor Slab Generation Workflow

**Supported Rules & Applicability:**
- **Stitch Sheets First:** Assemble fragmented plans (`stitch_sheets`) before extracting geometric data. Observed in R12: Starting with `source_sheets` + `east_metric`/`west_metric` required `assembled_plan` for downstream operations.
- **Axis Processing Pipeline:**  
  `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms`  
  *R12 confirmed this sequence produced `room_boundaries`, a prerequisite for `build_floor_slabs`.*
- **Publish When Inventory Complete:** Submission (`publish`) succeeds only when `floor_slabs` and all required dependencies (e.g., `room_boundaries`, `wall_network`) are in `available_outputs`. R12 achieved this at step 6.

**Untested Possibilities vs. Ruled-Out Cases:**
- **Untested:** Could `resolve_door_positions` or `cut_openings` be deferred until after `floor_slabs`? Not confirmed here (no evidence of conflict).
- **Ruled Out:** No need for `calibrate_mosaic` or `build_wall_footprints` in this task. R12’s target (`floor_slabs`) did not require full wall modeling or mosaic calibration.

**Alternative Explanations:**  
The order of `split_intersections` and `weld_endpoints` might be reversed if junctions were already resolved in `source_sheets`, but R12’s success depended on the observed sequence. Reordering independent steps (e.g., `inspect` during processing) remains unvalidated.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Door Position Calibration Workflow

**Supported Rule:**  
To deliver door positions in model coordinates (`door_positions`), the `resolve_door_positions` tool must be executed **after** constructing wall footprints (`wall_footprints`). This is inferred from the trajectory where `build_wall_footprints` was completed (step 4), but `resolve_door_positions` was never invoked, leaving `door_positions` ungenerated. The failed publication (step 5) confirms that `door_positions` is a required artifact for acceptance.

**Applicability:**  
- **Required Dependency:** `resolve_door_positions` depends on `wall_footprints` (produced by `build_wall_footprints`).  
- **Ordering:** `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `resolve_door_positions` → `publish`.  

**Unresolved Cases:**  
- The trajectory does not test whether `resolve_door_positions` requires additional prerequisites (e.g., `wall_network` or `split_axes`).  
- It is unclear if `cut_openings` (which produces `walls_with_openings`) is necessary for door positioning, as this was not attempted.  

**Evidence:**  
- Trajectory **R13** shows `build_wall_footprints` succeeded (step 4) but `resolve_door_positions` was omitted, leading to a rejected publication.  
- `door_positions` was never added to `available_outputs`, confirming it is not generated without explicit calibration.  

**Alternative Explanations:**  
- If `resolve_door_positions` had been executed after step 4, it might have produced `door_positions` and enabled successful publication.  
- Other tools (e.g., `cut_openings`) may also contribute to door positioning but were not tested here.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Wall Model Construction Workflow

**Supported Rules**  
In the trajectory `R14`, successful delivery of `walls_with_openings` required completing these operations in sequence:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to resolve crossings in the plan.  
3. **Weld endpoints** (`weld_endpoints`) to form a connected wall network.  
4. **Build wall footprints** (`build_wall_footprints`) to establish base geometry.  
5. **Extrude walls** (`extrude_walls`) to create full-height solids.  
6. **Resolve door positions** (`resolve_door_positions`) to map openings.  
7. **Cut openings** (`cut_openings`) to finalize wall geometry.  

**Applicability**  
This sequence was effective when starting with `assembled_plan`, `east_metric`, and `west_metric` (as in `R14`). The `publish` tool could only be used after confirming `walls_with_openings` in the inventory.  

**Unresolved Cases**  
- **Untested possibilities**: Alternative orders (e.g., `stitch_sheets` before `extract_wall_axes`) or parallel processing of calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`) are not ruled out.  
- **Evidence rules out**: Repeating operations (e.g., re-running `extrude_walls`) would void the candidate, as confirmed by the irreversible failure condition in the tool specs.  

**Observations**  
- Trajectory `R14` achieved `task_success` by strictly following the above workflow.  
- The `process_score` increased incrementally with each required operation, confirming their necessity for publication.  

**Alternative Explanations**  
Other paths might exist if intermediate outputs like `room_boundaries` or `floor_slabs` were required, but these were not needed for the `walls_with_openings` target in this case.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Floor Slab Construction Dependency

**Supported Rule:**  
To deliver `floor_slabs` for enclosed rooms, the `build_floor_slabs` tool must be executed **after** obtaining `room_boundaries` via `trace_rooms`. This ensures room boundaries are defined before slab generation.

**Applicability from Observations (Trajectory R15):**  
- The required output `floor_slabs` was never produced, as `build_floor_slabs` was not executed.  
- `room_boundaries` (a prerequisite for `build_floor_slabs`) was absent in `available_outputs` at all steps, indicating `trace_rooms` was never run.  
- The submission failed because `floor_slabs` were missing, confirming the deliverable depends on this unexecuted step.  

**Untested Possibility vs. Evidence-Ruled-Out Cases:**  
- **Untested:** Could `room_boundaries` be derived from `assembled_plan` or `wall_network` without `trace_rooms`? (No evidence confirms or denies this.)  
- **Ruled Out:** `trace_rooms` was not executed, and no alternative tool produces `room_boundaries`. The starting_stock lacked this output, making it impossible to bypass `trace_rooms`.  

**Alternative Explanations Preserved:**  
- The trajectory may have assumed `room_boundaries` were already in `starting_stock`, but this is not supported by the provided context.  
- Reordering steps like `trace_rooms` before `build_wall_footprints` might resolve the dependency, but this was not tested.  

**Key Takeaway:**  
`build_floor_slabs` requires `room_boundaries` (from `trace_rooms`). Without explicitly running `trace_rooms`, the deliverable cannot be completed.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rule:**  
To deliver door positions in model coordinates (`door_positions`), the following sequence is required:  
1. **Split wall axes at intersections** (`split_intersections`) to resolve crossing lines.  
2. **Weld coincident endpoints** (`weld_endpoints`) to form a connected wall network.  
3. **Resolve door positions** (`resolve_door_positions`) using the structured wall network.  

**Applicability:**  
This workflow was confirmed in trajectory **R16**. Observations show that `split_intersections` and `weld_endpoints` were prerequisites for `resolve_door_positions`, which succeeded only after these steps. The starting inventory included `wall_axes`, but splitting and welding were necessary to prepare the input for door positioning.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `resolve_door_positions` operate directly on `wall_axes` without splitting/welding? The evidence does not rule this out.  
- **Ruled Out:** No alternative paths were observed in this instance. Reusing `wall_axes` directly (without `split_intersections`/`weld_endpoints`) was not attempted here.  

**Inventory Constraints:**  
Submission (`publish`) requires `door_positions` and all dependencies (e.g., `assembled_plan`, `east_metric`, `west_metric`). Intermediate outputs like `split_axes` and `wall_network` are transient but critical for processing.  

**Note:** This rule applies to this instance but does not preclude other valid workflows in different contexts.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Wall Model Construction with Openings

**Supported Rule**:  
To deliver `walls_with_openings`, the workflow must include:  
1. **Build wall footprints** (`build_wall_footprints` → `wall_footprints`)  
2. **Extrude walls** (`extrude_walls` → `wall_solids`)  
3. **Resolve door positions** (`resolve_door_positions` → `door_positions`)  
4. **Cut openings** (`cut_openings` → `walls_with_openings`)  

**Applicability**:  
- The trajectory (R17) failed publication because `walls_with_openings` was never produced.  
- Observed steps (`calibrate_west_sheet`, `stitch_sheets`, `extract_wall_axes`, `split_intersections`) generated `assembled_plan` and `split_axes` but did not address wall construction or openings.  
- Starting stock included `east_metric` and `source_sheets`, but `wall_footprints` (required for extrusion) was missing.  

**Untested Possibility**:  
- If `build_wall_footprints` had been executed first, followed by `extrude_walls` and `resolve_door_positions`, `cut_openings` might have succeeded.  

**Evidence-Ruled-Out Cases**:  
- Calibration steps (`calibrate_west_sheet`, `stitch_sheets`) alone cannot fulfill the deliverable.  
- Axis extraction (`extract_wall_axes`, `split_intersections`) does not contribute to `walls_with_openings`.  

**Alternative Explanations**:  
- The trajectory may have conflated plan calibration with wall modeling, but the required outputs for publication depend on wall solids and openings, not plan geometry.  

**Trajectory ID**: R17  
**Observation**: Publication failed due to missing `walls_with_openings` in inventory.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Wall Model Construction Workflow

**Supported Rules**  
1. **Sequential Processing for Wall Network**:  
   - *split_intersections* → *weld_endpoints* → *build_wall_footprints* → *extrude_walls*  
   - These steps establish wall geometry and structure, confirmed by the trajectory's successful execution (steps 1–4).  

2. **Opening Integration**:  
   - *resolve_door_positions* (requires *wall_solids*) → *cut_openings* (produces *walls_with_openings*)  
   - Observed in steps 5–6, this sequence ensures openings are accurately placed and cut.  

3. **Submission Dependency**:  
   - *publish* is valid only when *walls_with_openings* is in inventory (step 7).  

**Applicability**  
- This workflow applies to work orders requiring "walls with scheduled openings" when starting_stock includes *assembled_plan*, *wall_axes*, and fragment calibrations (*east_metric*, *west_metric*).  

**Unresolved Cases**  
- **Alternative Sequences**: Could *build_wall_footprints* precede *split_intersections* if wall footprints are already defined? Unconfirmed—this trajectory assumes *split_intersections* first.  
- **Redundancy Checks**: No evidence rules out reusing *wall_network* from prior steps, but starting_stock did not include it here.  

**Observations**  
- Trajectory **R18** validates the sequence: splitting axes → welding endpoints → extruding walls → resolving door positions → cutting openings → publishing.  
- *process_score* progression (0.14 → 1.0) confirms all required operations were completed with no voided candidates.  

**Untested Possibility**  
- Whether *calibrate_mosaic* (producing *metric_mosaic*) is optional if *assembled_plan* is already provided. The evidence does not address this.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Floor and Wall Construction Dependency

**Supported Rule**:  
To deliver a complete floor-plan model with rooms and door openings, **floor slabs must be built** (`build_floor_slabs`) and **walls with openings must be processed** (`cut_openings` after `extrude_walls`). These operations are required for the `complete_model` deliverable.

**Applicability**:  
- Observed in trajectory **R19**: The attempt to `publish` failed because the required outputs (`floor_slabs`, `walls_with_openings`) were never generated. The steps executed (e.g., `stitch_sheets`, `weld_endpoints`) prepared the plan but did not address floor or wall construction.  
- The `starting_stock` included `west_metric` but not `floor_slabs` or `walls_with_openings`, confirming these were missing.

**Unresolved Cases**:  
- **Untested possibility**: Could `extrude_walls` → `cut_openings` be sufficient for walls_with_openings without `build_floor_slabs`?  
- **Evidence rules out**: The failure to `publish` confirms that neither `floor_slabs` nor `walls_with_openings` were present in the inventory at submission.  

**Alternative Explanations**:  
- The `trace_rooms` tool might indirectly contribute to room boundaries, but it does not produce floor slabs.  
- `resolve_door_positions` (producing `door_positions`) was not used in R19, but it is a prerequisite for `cut_openings`.  

**Trajectory Reference**:  
- R19: `publish` rejected due to missing `floor_slabs` and `walls_with_openings` despite completing plan preparation steps.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Room Floor Slab Delivery Workflow

**Established Rules from Observations (Trajectory R20):**  
1. **Required Output Dependency**: `floor_slabs` (target deliverable) depends on `room_boundaries` (produced by `trace_rooms`).  
2. **Preprocessing Chain**:  
   - `weld_endpoints` (produces `wall_network`) must precede `trace_rooms` to ensure wall connectivity for room boundary detection.  
   - `trace_rooms` must occur before `build_floor_slabs` to define room geometries.  
3. **Inventory Validation**: The starting stock already included `assembled_plan`, `split_axes`, and `wall_axes`, which are prerequisites for `weld_endpoints` and `trace_rooms`.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out**: No need for `extrude_walls` or `cut_openings` in this task (observed in R20).  
- **Untested**: Whether alternative sequences (e.g., `stitch_sheets` → `calibrate_mosaic`) could replace `weld_endpoints` → `trace_rooms` for room boundary inference.  

**Limitations**:  
- A single trajectory cannot confirm universality; other instances may require different preprocessing (e.g., if `wall_axes` were missing).  
- Alternative explanations exist (e.g., `split_axes` might suffice for `trace_rooms` without `weld_endpoints`).  

**Applicability**:  
This workflow applies to tasks requiring `floor_slabs` from an existing `assembled_plan` with preprocessed wall axes. Reuse `weld_endpoints` → `trace_rooms` → `build_floor_slabs` when room boundaries are unconfirmed.
</trajectory_skill>