<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution via Sequential Calibration and Wall Network Formation  
**Supported Rules**:  
1. **Calibration First**: `calibrate_mosaic` must precede `extract_wall_axes` and `split_intersections` to establish a metric reference frame.  
2. **Wall Network Dependency**: `resolve_door_positions` requires `wall_network` as input, which depends on `weld_endpoints` (joining endpoints) and `split_intersections` (splitting axes at junctions).  
3. **Publishing Condition**: `publish` is valid only when `door_positions` is in the inventory, confirmed by the `resolve_door_positions` step.  

**Applicability**:  
- This sequence applies to work orders requiring `door_positions` as the target output, starting with `assembled_plan` and `source_sheets` in the inventory.  
- The steps are ordered to ensure metric alignment (`calibrate_mosaic`) before wall geometry processing.  

**Unresolved Cases**:  
- **Alternative Order**: Could `extract_wall_axes` or `split_intersections` be reordered without `calibrate_mosaic`? The evidence rules this out in this instance, as `metric_mosaic` is a prerequisite for `split_intersections`.  
- **Missing Inputs**: If `assembled_plan` were absent, the calibration steps would fail, but this is not tested here.  

**Cited Trajectory**:  
- **R01**: The successful sequence (steps 1–6) confirms the dependency chain and validates the skill.  

**Note**: This skill is provisional; other sequences might work if dependencies are met, but this path is empirically validated.
</trajectory_skill>

<trajectory_skill id="R02">


### Skill: Wall Openings Require Explicit Cutting  
**Supported Rule**: To deliver walls with scheduled openings, the `cut_openings` tool must be executed after resolving door positions (`resolve_door_positions`) and extruding walls (`extrude_walls`).  
**Applicability**: This rule applies when the target output is `walls_with_openings` and the inventory includes `door_positions`, `wall_solids`, and no `walls_with_openings`.  
**Observations**:  
- Trajectory R02 failed to produce `walls_with_openings` despite completing steps like `resolve_door_positions` and `extrude_walls`. The final inventory lacked `walls_with_openings`, indicating the missing `cut_openings` step.  
- The `cut_openings` tool is uniquely required to create the output, as no other tool produces it.  
**Unresolved Case**: If `cut_openings` is omitted, the process cannot generate the required deliverable. However, this does not rule out alternative workflows (e.g., using `split_intersections` or `weld_endpoints` to modify walls), though such paths are not tested here.  
**Citation**: Trajectory R02 (FP10) demonstrates the necessity of `cut_openings` for the target output.
</trajectory_skill>

<trajectory_skill id="R03">


### Skill: Floor Slab Construction Sequence  
**Applicability**: When starting with `assembled_plan`, `metric_mosaic`, `source_sheets`, and `wall_axes`, the sequence `split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` is required to produce `floor_slabs` for publication.  
**Observations**:  
- Trajectory R03 confirms this sequence works:  
  - `split_intersections` (step 1) and `weld_endpoints` (step 2) create `split_axes` and `wall_network`, enabling `trace_rooms` (step 3) to generate `room_boundaries`.  
  - `build_floor_slabs` (step 4) directly produces the required output `floor_slabs`, which is then published (step 5).  
- **Untested Possibility**: Alternative paths (e.g., skipping `split_intersections` or `trace_rooms`) might exist but are not validated here.  
- **Ruled Out**: Missing steps like `split_intersections` or `trace_rooms` would prevent `floor_slabs` generation, as shown by the trajectory’s dependency chain.  
**Note**: This sequence is confirmed for the given context but does not establish a universal rule. Other workflows may vary based on starting stock or deliverable requirements.
</trajectory_skill>

<trajectory_skill id="R04">


### Skill: **Floor Slab Construction Dependency**
**Rule:** After tracing room boundaries (`trace_rooms`), `build_floor_slabs` must be executed to complete the `complete_model` deliverable.  
**Applicability:** This rule applies when `room_boundaries` is present but `floor_slabs` are missing from the inventory, and publication is attempted without them.  
**Observations:**  
- Trajectory R04 failed publication because `floor_slabs` were absent (not produced in steps 1–7).  
- `trace_rooms` (step 3) generated `room_boundaries`, but `build_floor_slabs` was omitted, leaving a critical gap in the model.  
**Unresolved Cases:**  
- Could `floor_slabs` be built earlier (e.g., before `trace_rooms`)? The evidence does not test this alternative.  
- Might `floor_slabs` be inferred from other outputs (e.g., `source_sheets`)? No such dependency is established in the trajectory.  
**Caveat:** A single failure does not confirm a universal rule; `floor_slabs` may still be optional in other contexts.  

**Cited Trajectory:** R04 (publication rejected due to missing `floor_slabs`).
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Openings Workflow  
**Rule**: To produce `walls_with_openings`, the sequence `build_wall_footprints → extrude_walls → cut_openings` is required, assuming `door_positions` and `wall_network` are already available in the starting inventory.  

**Applicability**:  
- **Tested**: The trajectory confirms this sequence works when starting stock includes `door_positions`, `assembled_plan`, `metric_mosaic`, and `wall_network`.  
- **Unresolved**: If `wall_network` is absent, alternative steps (e.g., `weld_endpoints`) might be needed, but this case does not test such scenarios.  

**Observations**:  
- `build_wall_footprints` (step 1) and `extrude_walls` (step 2) generate intermediate outputs (`wall_footprints`, `wall_solids`) critical for `cut_openings` (step 3).  
- `door_positions` (from starting stock) directly feeds into `cut_openings`, validating its pre-existence.  
- The final `publish` action succeeds, confirming the workflow meets the target output `walls_with_openings`.  

**Alternative Explanations**:  
- If `wall_network` were missing, `build_wall_footprints` might not be strictly necessary, but this case relies on its presence.  
- Skipping `extrude_walls` would fail, as `cut_openings` requires `wall_solids` (not `wall_network` or `wall_footprints`).  

**Citation**: Trajectory `R05` (FP10) demonstrates this workflow’s validity under the given conditions.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Wall Network to Floor Slabs  
**Supported Rule**: After creating a wall network (`wall_network`), the next required step is to build floor slabs using `build_floor_slabs` to produce `floor_slabs`, which is the deliverable for the task.  
**Applicability**: This rule applies when the target output is `floor_slabs` and the inventory includes `wall_network` but not `floor_slabs`.  
**Observations**:  
- In trajectory R06, steps 1–3 generated `wall_network` but omitted `build_floor_slabs`, leading to a publication rejection (terminal `task_success`: **false**).  
- The required output `floor_slabs` was never produced, confirming that wall network creation alone is insufficient.  
**Unresolved Cases**:  
- The trajectory does not test whether `build_floor_slabs` is mandatory or if alternative steps (e.g., using `trace_rooms` or `calibrate_mosaic`) could substitute.  
- The failure could also stem from missing prerequisites for `build_floor_slabs` (e.g., unlisted dependencies).  
**Citation**: Trajectory R06 (FP10) demonstrates that `floor_slabs` must be explicitly generated; the evidence rules out omitting this step.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Door Position Resolution Dependency**

**Supported Rule:**  
To fulfill a work order requiring `door_positions`, the `resolve_door_positions` tool must be executed **before** `publish`. This step is critical for generating the required output, as no other tool in the inventory produces `door_positions`.

**Applicability:**  
This rule applies to work orders where the target deliverable explicitly requires `door_positions` (e.g., "Deliver the scheduled door positions in model coordinates"). It is valid when the starting inventory does not include `door_positions` and the required tools are available.

**Observations from Trajectory R07 (FP10):**  
- The trajectory failed to include `resolve_door_positions`, despite having `assembled_plan`, `metric_mosaic`, and `wall_axes` in the starting inventory.  
- The `publish` step was executed prematurely, leading to a **publication_rejected** outcome.  
- The `trace_rooms` and `build_floor_slabs` steps, while valid, do not contribute to the required `door_positions` output.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `split_intersections` or `weld_endpoints` indirectly enable door position resolution?  
- **Evidence Rules Out:** No tool in the trajectory (e.g., `stitch_sheets`, `extrude_walls`, `calibrate_mosaic`) produces `door_positions`. The only tool capable of this is `resolve_door_positions`, which was omitted.  

**Conclusion:**  
The failure in R07 demonstrates that omitting `resolve_door_positions` invalidates the deliverable. Future tasks must ensure this step is included when `door_positions` is required.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Wall Openings Require Extrusion and Door Positioning  

**Supported Rules**:  
1. **Extrude Walls First**: To produce `walls_with_openings`, wall solids (`wall_solids`) must be generated via `extrude_walls` before cutting openings.  
2. **Door Position Resolution**: `resolve_door_positions` is required to determine opening locations, as `cut_openings` depends on `door_positions`.  
3. **Avoid Unnecessary Steps**: `build_wall_footprints` is not required if `wall_network` (from `weld_endpoints`) is already available, as it was in this case.  

**Applicability**:  
- This rule applies when `wall_network` exists and `walls_with_openings` is the target output.  
- It is invalid if wall footprints are explicitly needed for downstream operations (e.g., specific design constraints).  

**Unresolved Cases**:  
- If `wall_network` is incomplete or missing, `build_wall_footprints` might be necessary.  
- Alternative paths could involve `trace_rooms` or `calibrate_mosaic` if alignment issues arise.  

**Evidence**:  
- Trajectory R08 failed at `build_wall_footprints` (step 6), indicating it was unnecessary.  
- `walls_with_openings` was never produced, likely due to missing `extrude_walls` and `resolve_door_positions` steps.  

**Caveats**:  
- A single failure does not confirm `build_wall_footprints` is always redundant.  
- `wall_network` must be fully formed and validated before skipping `build_wall_footprints`.  

**Citation**: Trajectory R08 (FP10) demonstrates that `build_wall_footprints` was voided, while `walls_with_openings` remained unproduced due to missing dependencies.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill:  
**Rule**: To complete a floor-plan model with scheduled door openings, the sequence `extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions → trace_rooms → build_floor_slabs` is necessary, but **cut_openings** must precede `build_floor_slabs` to generate `walls_with_openings`.  
**Applicability**: This rule applies when the starting stock includes `assembled_plan`, `metric_mosaic`, and `source_sheets`, and the target requires `complete_model` with door openings.  
**Unresolved Cases**: The trajectory failed at `publish`, likely due to missing `walls_with_openings` (required for `complete_model`). While `resolve_door_positions` produces `door_positions`, it does not directly create openings in walls.  
**Alternative Explanations**:  
1. The absence of `cut_openings` voids the need for `walls_with_openings`, which is critical for the final model.  
2. The order of operations might require `cut_openings` after `resolve_door_positions` to align openings with wall solids.  
**Cited Evidence**: Trajectory R09’s rejection at `publish` (process_score 0.6) confirms that `walls_with_openings` was absent, ruling out the possibility of completing the model without this step.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rules:**  
1. **Door Position Resolution → Room Tracing → Floor Slabs → Wall Footprints → Wall Extrusion → Openings Cut → Publication**  
   - Resolving door positions (`resolve_door_positions`) and tracing rooms (`trace_rooms`) must precede building floor slabs (`build_floor_slabs`) and wall footprints (`build_wall_footprints`).  
   - Extruding walls (`extrude_walls`) requires wall footprints and room boundaries.  
   - Cutting openings (`cut_openings`) depends on wall solids and door positions.  
   - Publication (`publish`) requires all prior steps to complete the `complete_model`.  

**Applicability:**  
Valid for trajectories where starting_stock includes `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, and `wall_network`.  

**Unresolved Cases:**  
- Alternative sequences (e.g., extruding walls before resolving door positions) may exist but are not tested here.  
- The dependency between `stitch_sheets`/`calibrate_east_west` and other steps is unexplored in this instance.  

**Observations:**  
- Trajectory R10 confirms this sequence works for the target deliverable.  
- No irreversible failures occurred, and publication was accepted.  

**Caveats:**  
- This rule is provisional; other workflows might succeed under different conditions.  
- Missing inputs (e.g., `source_sheets`) do not invalidate the sequence but may affect broader tasks.  

**Cited Evidence:**  
- Trajectory R10 (steps 1–7) demonstrates the sequence’s validity.  
- All outputs are available for publication, aligning with the required `complete_model`.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill:  
**"To deliver floor slabs, first weld wall endpoints into a network, then trace room boundaries, and finally build the floor slabs."**  

#### **Supported Rules and Applicability**  
1. **Weld Endpoints → Wall Network**:  
   - The trajectory shows `weld_endpoints` (producing `wall_network`) is a prerequisite for `trace_rooms` (producing `room_boundaries`). This step is necessary to form a coherent wall structure for room identification.  
   - **Observation**: Step 1 (`weld_endpoints`) was executed and validated, contributing to the process score.  

2. **Trace Rooms → Room Boundaries**:  
   - `trace_rooms` (producing `room_boundaries`) depends on the `assembled_plan` and `wall_network` (from Step 1). This step identifies enclosed rooms, which is critical for `build_floor_slabs`.  
   - **Observation**: Step 2 (`trace_rooms`) was executed, confirming room boundaries as a required intermediate output.  

3. **Build Floor Slabs → Final Output**:  
   - `build_floor_slabs` (producing `floor_slabs`) requires `room_boundaries` (from Step 2) and is the direct deliverable.  
   - **Observation**: Step 3 (`build_floor_slabs`) was executed, achieving the required output.  

4. **Publication**:  
   - `publish` is triggered only after all required outputs (`floor_slabs`) are confirmed.  
   - **Observation**: Step 4 (`publish`) was accepted, validating the sequence.  

#### **Unresolved Cases**  
- **Alternative Paths**:  
  - Could `trace_rooms` bypass `weld_endpoints`? The evidence rules this out, as `wall_network` (from `weld_endpoints`) is explicitly listed in the starting stock and used in Step 2.  
  - Could `build_floor_slabs` use `wall_solids` or `wall_footprints` instead of `room_boundaries`? The trajectory does not include these steps, and the starting stock lacks them, so this remains untested.  

#### **Citations**  
- **Trajectory R11**: Steps 1–4 confirm the sequence and successful publication (`task_success`: true).  
- **Observations**: Each step’s `process_score` increment aligns with the completion of required operations.  

This skill applies to instances with similar starting stocks (e.g., `assembled_plan`, `wall_axes`, `split_axes`) and target outputs (`floor_slabs`). Alternative dependencies (e.g., `wall_solids`) may exist but are not validated here.
</trajectory_skill>

<trajectory_skill id="R12">


### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `trace_rooms → build_wall_footprints → extrude_walls → cut_openings` is required. This chain ensures wall solids are generated from footprints and room boundaries before openings are cut.  
**Applicability**: Valid when starting_stock includes `assembled_plan`, `door_positions`, `split_axes`, `wall_axes`, and `wall_network` (as in this case). The `cut_openings` tool depends on `wall_solids` (produced by `extrude_walls`), which in turn requires `wall_footprints` (from `build_wall_footprints`).  
**Unresolved Case**: The role of `door_positions` and `assembled_plan` in this workflow is unspecified; they may influence `cut_openings` but are not directly tested here.  
**Evidence**: Trajectory R12 confirms this sequence works (process_score 1.0, task_success: true). Alternative paths (e.g., skipping `extrude_walls`) are ruled out by the dependency on `wall_solids`.  
**Caveat**: This rule applies to this instance; other workflows may vary.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Door Position Resolution Dependency  
**Rule**: To deliver the required output `door_positions`, the processing step `resolve_door_positions` must be executed **before** publication.  
**Applicability**: This rule applies when the target deliverable explicitly requires `door_positions` (e.g., a "Door-position table" task) and the inventory lacks this output.  
**Observations**:  
- In trajectory **R13**, the `publish` step failed because `door_positions` was absent from the inventory.  
- No step in the trajectory invoked `resolve_door_positions`, which is the sole tool producing this output.  
- The available outputs included `wall_solids`, `room_boundaries`, and others, but none related to door positions.  

**Unresolved Cases**:  
- **Untested Possibility**: Could a non-listed tool or intermediate step generate `door_positions`? The evidence rules this out, as the tools list explicitly defines outputs.  
- **Alternative Explanation**: If `door_positions` were implicitly derived from existing outputs (e.g., `wall_openings`), the trajectory would have included `cut_openings` or `resolve_door_positions`. Since it did not, the failure is attributable to missing processing.  

**Conclusion**: The trajectory demonstrates that omitting `resolve_door_positions` prevents task success. Future tasks requiring `door_positions` must include this step.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill:  
**Sequence of Operations for Complete Model Assembly**  
- **Established Rule**: To achieve a `complete_model`, the following steps must be executed in sequence:  
  1. `trace_rooms` → `room_boundaries`  
  2. `build_floor_slabs` → `floor_slabs`  
  3. `build_wall_footprints` → `wall_footprints`  
  4. `extrude_walls` → `wall_solids`  
  5. `cut_openings` → `walls_with_openings`  
  6. `publish` → `complete_model`  

- **Applicability**: This sequence is valid when the starting inventory includes `assembled_plan`, `door_positions`, `metric_mosaic`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network` (as in trajectory R14). These outputs are prerequisites for the required operations.  

- **Unraveled Possibilities**:  
  - **Ruled Out**: The trajectory confirms that `extrude_walls` (not `wall_solids` directly) is required to generate 3D wall solids. Skipping `extrude_walls` would void the process (as per the irreversible failure rule).  
  - **Untested**: Alternative paths (e.g., using `wall_network` instead of `build_wall_footprints`) are not ruled out but are not demonstrated here.  

- **Alternative Explanations**:  
  - The `metric_mosaic` and `assembled_plan` from the starting stock may implicitly satisfy calibration and registration steps, reducing the need for `calibrate_east_sheet`/`calibrate_west_sheet`/`stitch_sheets`.  
  - The `door_positions` in the starting stock may already align with `walls_with_openings`, but the trajectory explicitly uses `cut_openings`, suggesting a dependency on resolved door positions.  

- **Limitation**: This sequence is derived from a single successful trajectory (R14) and cannot generalize to all cases. Other workflows may exist depending on starting inventory or task constraints.  

**Citation**: Trajectory R14 (steps 1–6) demonstrates this sequence, with `process_score` reaching 1.0 upon publication.
</trajectory_skill>

<trajectory_skill id="R15">


### Skill: Floor Slab Construction Dependency  
**Supported Rule**: To deliver floor slabs, **trace_rooms** must be executed first to generate **room_boundaries**, which are prerequisites for **build_floor_slabs**.  
**Applicability**: Valid when the required output is **floor_slabs** and the starting inventory includes **assembled_plan**, **door_positions**, **metric_mosaic**, **split_axes**, **wall_axes**, **wall_network**, or **source_sheets**.  
**Unresolved Case**: The trajectory failed because **build_floor_slabs** was omitted, proving that its absence invalidates the deliverable. However, the necessity of intermediate wall operations (e.g., **extrude_walls**) remains untested in this context.  
**Observations**:  
- Trajectory R15’s failure (publication_rejected) confirms that **floor_slabs** was missing, despite completing **trace_rooms** (step 1).  
- **build_floor_slabs** was never called, even though **room_boundaries** (produced by **trace_rooms**) was available.  
**Alternative Explanation**: The workflow might require wall solids or footprints to align floor slabs with structural elements, but this was not tested in the provided instance.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Cut Openings After Door Position Resolution**  
**Applicability**: When door positions are resolved (`door_positions` is available), the next required step is to cut openings in wall solids to produce `walls_with_openings`. This is inferred from the trajectory’s failure to include `cut_openings` despite having `door_positions` and `wall_solids` (implied via `wall_network` and `wall_footprints`).  

**Observations**:  
- The trajectory successfully resolved door positions (Step 4) but skipped `cut_openings`, resulting in the absence of `walls_with_openings` at publication (Step 8).  
- The required output `walls_with_openings` was never generated, leading to publication rejection.  

**Untested Possibility**:  
- The missing `cut_openings` step might be necessary to produce the target output. However, this is not confirmed by the trajectory, as the process was terminated before attempting it.  

**Alternative Explanations**:  
- The workflow might require additional steps (e.g., `extrude_walls` to generate `wall_solids` before `cut_openings`), but this is not explicitly tested here.  
- The rejection could stem from missing dependencies (e.g., `wall_solids` not being fully prepared), though `wall_network` and `wall_footprints` suggest partial wall construction.  

**Rule**: If `door_positions` and `wall_solids` are available, `cut_openings` must be executed to satisfy the `walls_with_openings` requirement. This is supported by the trajectory’s failure to include this step, but cannot be generalized as an absolute rule without further validation.  

**Citation**: Trajectory R16 (FP10) demonstrates the necessity of `cut_openings` when door positions are resolved, but the absence of this step invalidates the final delivery.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Wall Openings Require Explicit Cutting**  
**Supported Rules:**  
1. **Sequence Dependency:** `resolve_door_positions` must precede `cut_openings` to ensure door openings are scheduled before cutting.  
2. **Completeness Requirement:** `walls_with_openings` (produced by `cut_openings`) is a mandatory artifact for `publish` to succeed.  
3. **Single-Use Constraint:** Repeating `cut_openings` or using incomplete inputs (e.g., missing `wall_solids`) voids the candidate.  

**Observations from Trajectory R17:**  
- The trajectory successfully executed steps up to `extrude_walls`, producing `wall_solids`, but omitted `cut_openings`.  
- The final `publish` failed, indicating `walls_with_openings` was absent.  
- `resolve_door_positions` (step 3) produced `door_positions`, but no subsequent step applied these to cut openings.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `resolve_door_positions` implicitly create `walls_with_openings`? The evidence rules this out, as `door_positions` alone does not satisfy the required output.  
- **Alternative Explanation:** Perhaps `metric_mosaic` or `assembled_plan` could substitute for `walls_with_openings`, but the rejection of `publish` suggests this is not valid.  

**Applicability:**  
This skill applies to workflows requiring door openings in walls. The trajectory demonstrates that omitting `cut_openings` leads to incomplete models, but the necessity of this step remains untested in other contexts.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: Wall Openings Workflow  
**Supported Rule**: To deliver walls with scheduled openings, execute `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish` in sequence.  
**Applicability**: Valid when starting_stock includes `assembled_plan`, `metric_mosaic`, `room_boundaries`, `split_axes`, `wall_axes`, and `wall_network`. Requires `work_units` ≥ 8 and `remaining_calls` ≥ 5 for this trajectory.  
**Unresolved Case**: The sequence assumes door positions are derived from `resolve_door_positions` after wall solids are extruded. Alternative workflows might prioritize calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) first, but this instance’s success rules out such deviations.  
**Evidence**: Trajectory R18’s process_score (1.0) confirms the workflow’s validity here. Repeating steps or omitting `resolve_door_positions` would void the candidate, as observed in step 4’s output.  
**Caveat**: This sequence is provisional; other instances may require adjustments (e.g., calibrating sheets before extrusion).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Sequential Construction of Floor and Wall Components with Door Openings

**Supported Rules:**  
1. **Dependent Processing Order:**  
   - `build_floor_slabs` and `build_wall_footprints` must precede `extrude_walls` (wall_solids) to establish foundational geometry.  
   - `resolve_door_positions` must occur before `cut_openings` to ensure openings align with modeled door locations.  
   - All intermediate outputs (e.g., `wall_solids`, `door_positions`) are prerequisites for `cut_openings` and final publication.  

2. **Publication Trigger:**  
   - Use `publish` only when `walls_with_openings` and `floor_slabs` are confirmed in the inventory, as these are explicitly required by the work order's `complete_model` target.  

**Observations Establish:**  
- The trajectory validates that the sequence of operations (floor slabs → wall footprints → extruded walls → door positioning → openings) is functionally valid for this instance.  
- The `metric_mosaic` and `assembled_plan` from starting_stock are reused without additional processing, confirming they are not critical to the missing operations in this case.  

**Untested Possibilities:**  
- Alternative workflows might prioritize `stitch_sheets` or `calibrate_east_sheet` earlier, but the evidence here rules out such deviations since the required outputs (`wall_solids`, `door_positions`) were achieved without them.  
- A "never" rule cannot be asserted for `split_intersections` or `weld_endpoints`, as their absence does not invalidate the current sequence.  

**Reservations:**  
- This trajectory does not address scenarios requiring fragmented sheet calibration (`calibrate_east_sheet`, `calibrate_west_sheet`) or room boundary tracing (`trace_rooms`).  
- The reliance on `resolve_door_positions` assumes pre-existing door schedules, which may not generalize to all instances.  

**Applicability:**  
Valid for work orders requiring floor slabs, extruded walls, and door-opening cuts, provided starting_stock includes `assembled_plan`, `metric_mosaic`, and `wall_network`.  

**Citation:**  
Trajectory R19 (FP10) demonstrates the skill's efficacy, with `process_score` reaching 1.0 upon successful publication.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rule:** To deliver a complete floor-plan model, perform operations in the following order:  
1. **Build floor slabs** (`build_floor_slabs`) to generate `floor_slabs`.  
2. **Build wall footprints** (`build_wall_footprints`) to produce `wall_footprints`.  
3. **Extrude walls** (`extrude_walls`) to create `wall_solids` from footprints.  
4. **Cut openings** (`cut_openings`) using `door_positions` to form `walls_with_openings`.  
5. **Publish** (`publish`) only after all artifacts (`assembled_plan`, `metric_mosaic`, `room_boundaries`, `walls_with_openings`, `floor_slabs`) are confirmed.  

**Applicability:** This sequence works when starting_stock includes `assembled_plan`, `door_positions`, `metric_mosaic`, `room_boundaries`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network`.  

**Unresolved Cases:**  
- **Alternative Order:** If `extrude_walls` is skipped, `wall_solids` (required for `cut_openings`) would be missing, invalidating the model.  
- **Untested Possibility:** Could `cut_openings` be performed before `extrude_walls`? The evidence rules this out, as `wall_solids` is a prerequisite for openings.  

**Observation Cite:** Trajectory R20 (FP10) shows all steps succeed in sequence, with `publish` accepted as the final action. This does not establish an "always" rule but confirms the sequence works in this context.
</trajectory_skill>