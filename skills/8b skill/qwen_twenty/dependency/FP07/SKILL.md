<trajectory_skill id="R01">


### Provisional Skill: Floor Slab Construction Workflow  
**Supported Rules:**  
1. **Sequence Dependency:** Building floor slabs (`build_floor_slabs`) requires prior completion of room boundary tracing (`trace_rooms`) and wall footprint construction (`build_wall_footprints`). This is evidenced by trajectory R01, where `trace_rooms` (step 6) and `build_wall_footprints` (step 5) precede `build_floor_slabs` (step 7).  
2. **Intermediate Steps:** The workflow necessitates assembling sheets (`stitch_sheets`), extracting wall axes (`extract_wall_axes`), splitting intersections (`split_intersections`), and welding endpoints (`weld_endpoints`) to form a coherent wall network (`wall_network`). These steps are validated in R01, where these tools are executed sequentially to enable subsequent operations.  
3. **Calibration Prerequisite:** The starting stock includes pre-calibrated fragments (`east_metric`, `west_metric`), suggesting that calibration (`calibrate_east_sheet`, `calibrate_west_sheet`) is not required in this instance. However, this does not rule out its necessity in other cases.  

**Unresolved Cases:**  
- **Extrusion Necessity:** The trajectory does not involve `extrude_walls` or `cut_openings`, yet floor slabs are completed. This implies that wall footprints alone may suffice in some scenarios, but alternative workflows involving extruded walls or openings might exist.  
- **Alternative Calibration Paths:** While pre-calibrated sheets are used here, other instances might require explicit calibration steps (e.g., `calibrate_mosaic`) to align fragments.  

**Observations:**  
- Trajectory R01 successfully completes the task without irreversible failures, confirming the validity of the sequence.  
- The `publish` tool is applied only after `floor_slabs` is generated, ensuring all required outputs are present.  

**Applicability:** This workflow applies to instances with pre-calibrated fragments and where wall footprints and room boundaries are directly derivable from the plan. It does not generalize to cases requiring extrusion or additional calibration.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: **Floor Slabs Construction as a Required Precondition for Publication**

**Supported Rules:**  
1. **Floor Slabs Must Be Built Before Publishing**: The trajectory's failed publication (step 7) indicates that the `complete_model` deliverable requires `floor_slabs` (produced by `build_floor_slabs`) as a missing artifact. This is inferred from the absence of `floor_slabs` in the final `available_outputs` list, despite all other components (e.g., `walls_with_openings`, `room_boundaries`) being present.  

**Applicability:**  
- This rule applies when the target deliverable explicitly requires both wall structures and floor slabs (as implied by the work order's title: "Deliver the room floors and walls...").  
- It is **not universally applicable** to all instances, as the failure here could stem from other untested dependencies (e.g., missing calibration steps like `calibrate_mosaic`).  

**Unresolved Cases:**  
- **Alternative Explanation**: The publication rejection might stem from a missing calibration step (e.g., `calibrate_mosaic` not being executed). However, the trajectory does not include this tool in the steps, and the starting stock includes `east_metric` and `west_metric`, which could be prerequisites for calibration.  
- **Untested Possibility**: The `complete_model` might require additional artifacts (e.g., `metric_mosaic`) not accounted for in the trajectory.  

**Citation:**  
- Trajectory `R02` (instance `FP07`) shows the absence of `floor_slabs` in the final inventory, directly correlating with the publication rejection. The steps do not include `build_floor_slabs`, ruling out its completion in this case.  

**Note**: This skill is provisional and cannot establish an "always" rule. Further testing is required to confirm if `floor_slabs` are universally necessary or if this instance's failure was due to other unobserved factors.
</trajectory_skill>

<trajectory_skill id="R03">


### Skill: Resolving Door Positions via `resolve_door_positions`  
**Supported Rule**: When the target output is `door_positions` and the inventory includes `wall_network`, `room_boundaries`, and `assembled_plan`, use `resolve_door_positions` to generate the required output.  
**Applicability**: Valid in trajectories where intermediate steps (e.g., `split_intersections`, `weld_endpoints`, `trace_rooms`, `build_wall_footprints`) have already produced `wall_network`, `room_boundaries`, and `assembled_plan`.  
**Unresolved Cases**:  
- **Alternative Path**: Could `door_positions` be derived without `wall_network` (e.g., via `wall_solids` or `cut_openings`)? The evidence does not rule this out, as the trajectory only demonstrates one valid path.  
- **Dependency Scope**: The necessity of `assembled_plan` for `resolve_door_positions` is inferred here but not explicitly stated in the tool descriptions.  

**Citation**: Trajectory `R03` (FP07) shows `resolve_door_positions` succeeds when `wall_network`, `room_boundaries`, and `assembled_plan` are present. No failures or conflicting paths are observed.  

**Note**: This skill is provisional and applies only to the recorded conditions. Other workflows may exist but are not tested here.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill:  
**Rule:** To produce `walls_with_openings`, the sequence `extrude_walls` → `resolve_door_positions` → `cut_openings` is required.  

**Applicability:** This rule applies when the target deliverable is `walls_with_openings`, and the inventory includes `wall_footprints` (to enable `extrude_walls`) and no prior `walls_with_openings` (to avoid redundancy).  

**Observations:**  
- In trajectory R04, `walls_with_openings` was never generated. The steps executed (`trace_rooms`, `build_floor_slabs`, `resolve_door_positions`, `publish`) omitted `extrude_walls` and `cut_openings`, which are prerequisites for the target output.  
- The `resolve_door_positions` step produced `door_positions`, but without `wall_solids` (from `extrude_walls`), `cut_openings` could not proceed.  
- The `publish` step failed because `walls_with_openings` was absent from the inventory.  

**Untested Possibility:**  
- Could `cut_openings` operate without `extrude_walls` (i.e., directly on `wall_footprints`)? The evidence does not confirm or refute this, as the trajectory did not attempt it.  

**Rule Exclusion:**  
- The trajectory rules out using `build_floor_slabs` or `trace_rooms` as direct pathways to `walls_with_openings`, as these steps did not contribute to the required output.  

**Alternative Explanations:**  
- If `wall_solids` were already present in the starting stock (not stated), `cut_openings` might have been viable. However, the starting stock lists `wall_footprints`, not `wall_solids`, implying `extrude_walls` is necessary.  
- The failure could also stem from insufficient work units or call limits, but the rejection was explicitly tied to missing outputs.  

**Citation:** Trajectory R04 (steps 1–4) demonstrates the necessity of `extrude_walls` and `cut_openings` for `walls_with_openings`, while excluding other steps.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Openings Require Extrusion Before Cutting  

**Supported Rules:**  
1. **Extrude Walls First:** To produce `walls_with_openings`, the wall solids (`wall_solids`) must be generated via `extrude_walls` before applying `cut_openings`.  
   - **Applicability:** This is inferred from the absence of `wall_solids` in the trajectory's available outputs (steps 1–6 only include `wall_network`, not `wall_solids`). The `cut_openings` tool requires wall solids as input, which were never created in this instance.  
   - **Unresolved Case:** The trajectory skipped `extrude_walls`, suggesting an untested possibility that `wall_network` could directly enable `cut_openings`. However, the failure at `trace_rooms` (step 7) rules out this alternative, as the candidate was voided, indicating dependency on prior steps.  

2. **Trace Rooms is Irrelevant to Openings:** The `trace_rooms` step (step 7) was unnecessary for the target output `walls_with_openings`.  
   - **Evidence:** The task failed after this step, and the required output `walls_with_openings` was never produced. This confirms that `trace_rooms` is unrelated to the deliverable and does not contribute to the workflow.  

**Alternative Explanations:**  
- **Missing Step:** The trajectory omitted `extrude_walls`, which could have generated `wall_solids` to enable `cut_openings`. This remains untested in this instance but is a logical prerequisite for the target output.  
- **Invalid Path:** Using `trace_rooms` instead of `cut_openings` led to failure, confirming that `trace_rooms` is not part of the correct sequence for this task.  

**Citation:**  
- Trajectory R05: The failure at step 7 (voided candidate) and absence of `wall_solids` in available outputs (steps 1–6) establish that `extrude_walls` was missing. The use of `trace_rooms` instead of `cut_openings` is explicitly ruled out by the task failure.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Wall Openings Workflow  
**Supported Rule**: To deliver walls with scheduled openings, the sequence **split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → trace_rooms → resolve_door_positions → cut_openings** is required. This chain ensures wall networks are formed, solids are generated, and openings are precisely located before cutting.  

**Observations**:  
- The trajectory successfully produced `walls_with_openings` by following this sequence, confirming the interdependency of steps (e.g., `split_intersections` and `weld_endpoints` form the `wall_network`, which is prerequisite for `build_wall_footprints`).  
- The starting stock included `assembled_plan` and calibration outputs (`east_metric`, `west_metric`), which were used to align fragments before processing.  

**Untested Possibility**:  
- Alternative ordering of `trace_rooms` and `resolve_door_positions` might be viable in other cases, but this instance adheres to the shown sequence.  

**Evidence Rules Out**:  
- Skipping `resolve_door_positions` would prevent accurate opening placement, as seen in the trajectory’s success relying on this step.  
- Reusing unprocessed outputs (e.g., `wall_axes` without `split_intersections`) is invalid, as the trajectory’s failure to include such steps would void the candidate.  

**Preserved Alternative**:  
- If `room_boundaries` or `door_positions` are absent, `cut_openings` might fail, but this instance’s success confirms their necessity.  

**Applicability**: Valid for workflows requiring calibrated fragments, wall networks, and precise opening placement. Not universally applicable without calibration or network formation steps.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: Resolving Door Positions Requires Wall Axes and Calibration  
**Supported Rule**: To produce `door_positions`, the tool `resolve_door_positions` must be executed after calibrating fragments (`east_metric`, `west_metric`) and extracting wall axes (`wall_axes`).  
**Applicability**: Valid when `assembled_plan`, `wall_axes`, and calibrated sheets (`east_metric`, `west_metric`) are in the inventory.  
**Unresolved Case**: If `wall_axes` are absent, `resolve_door_positions` cannot proceed. The trajectory failed because this step was omitted.  
**Evidence**: Trajectory R07’s publication rejection confirms `door_positions` was missing. The available outputs included `wall_axes` but not `door_positions`, ruling out alternative derivations.  
**Caveat**: A single failure does not confirm `resolve_door_positions` is always required; other workflows might bypass it if door positions are inferred differently.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: Room Boundary Tracing Precedes Floor Slab Construction  
**Supported Rule**: To generate `floor_slabs`, the intermediate output `room_boundaries` must first be produced via `trace_rooms`.  
**Applicability**: This rule applies when the target deliverable is `floor_slabs` and the inventory lacks `room_boundaries`.  
**Unresolved Case**: The trajectory omitted `trace_rooms`, leaving `room_boundaries` unproduced. Without it, `build_floor_slabs` cannot execute, invalidating the `publish` step (as observed in trajectory R08).  
**Evidence**:  
- Trajectory R08’s `publish` failed due to missing `floor_slabs` (confirmed by `available_outputs` post-step 3).  
- `trace_rooms` was not executed, so `room_boundaries` was absent.  
**Alternative Explanation**: If `room_boundaries` were available via other means (e.g., inferred from `wall_axes`), `build_floor_slabs` might proceed. However, the tools do not specify such a dependency, leaving this possibility untested.  
**Citation**: Trajectory R08 (steps 1–4), observation of `available_outputs` excluding `room_boundaries` and `floor_slabs`.
</trajectory_skill>

<trajectory_skill id="R09">


### Skill: Constructing Walls with Openings Requires Extrusion and Cutting  
**Supported Rules**:  
1. **Extrusion Prerequisite**: To generate walls_with_openings, walls must first be extruded into full-height solids (via `extrude_walls`), as wall_network alone cannot directly produce wall_solids.  
2. **Cutting Dependency**: `cut_openings` requires both wall_solids and door_positions as inputs. Resolving door positions (`resolve_door_positions`) alone is insufficient without prior wall extrusion.  
3. **Publication Condition**: The `publish` tool fails if `walls_with_openings` is missing from the inventory, as it is a required component of `complete_model`.  

**Applicability**:  
- **Valid in this instance**: The trajectory omitted `extrude_walls` and `cut_openings`, leaving `walls_with_openings` uncreated. This explains the publication rejection (trajectory R09).  
- **Untested possibility**: Could `walls_with_openings` be derived from `wall_network` and `door_positions` without extrusion? The evidence rules this out, as `wall_network` is a 2D axis network, not 3D solids.  

**Unresolved Cases**:  
- If `wall_solids` were present, would `cut_openings` suffice? The trajectory’s missing `extrude_walls` step prevents confirmation.  
- Could `assembled_plan` or `split_axes` bypass the need for `wall_network`? The starting_stock includes `wall_network`, suggesting it is a required intermediate.  

**Citation**: Trajectory R09’s failure confirms that `walls_with_openings` is mandatory for publication, but its construction depends on steps not executed in this instance.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
1. **Extrude walls first** to generate `wall_solids` (required for subsequent operations like `cut_openings`).  
2. **Trace rooms** after extruding walls to define `room_boundaries` (ensures rooms are identified based on solid wall structures).  
3. **Build floor slabs** after tracing rooms to align `floor_slabs` with room boundaries.  
4. **Resolve door positions** before cutting openings to determine precise locations for `walls_with_openings`.  
5. **Cut openings** using resolved door positions and wall solids to create final wall structures.  
6. **Publish** only after all components (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) are available.  

**Applicability:**  
This sequence is valid for cases where the starting stock includes `assembled_plan`, `wall_network`, and fragmented metrics (`east_metric`, `west_metric`). It assumes the need to extrude walls before modifying them (e.g., cutting openings) and that room tracing depends on solid wall geometry.  

**Unresolved Cases:**  
- **Alternative order:** Could `trace_rooms` be performed before `extrude_walls`? The evidence does not test this, so it remains unverified.  
- **Dependency gaps:** If `wall_solids` were missing, `cut_openings` would fail, but this case confirms the sequence works.  

**Cited Observations:**  
- Trajectory R10 successfully completes the task without irreversible failures, confirming the validity of the sequence.  
- All intermediate outputs (e.g., `wall_solids`, `room_boundaries`, `walls_with_openings`) are produced in the correct order.  

**Note:** This skill is context-specific to the given instance and does not generalize to all possible workflows.
</trajectory_skill>

<trajectory_skill id="R11">


### Skill: Door Position Resolution Dependency  
**Supported Rule**: Resolving door positions (`resolve_door_positions`) requires the intermediate output `walls_with_openings`, which is produced by `cut_openings`. This step was missing in trajectory R11, leading to a failed candidate.  
**Applicability**: This rule applies when the target output `door_positions` is required, and the inventory lacks `walls_with_openings`.  
**Unresolved Cases**:  
- The trajectory omitted `cut_openings`, but earlier steps (e.g., `extrude_walls` or `build_wall_footprints`) might also be prerequisites for `walls_with_openings`.  
- The failure in R11 could stem from missing prior steps (e.g., wall extrusion) rather than just `cut_openings`.  
**Evidence**:  
- Trajectory R11’s `resolve_door_positions` step failed due to absence of `walls_with_openings` (observed in step 6).  
- All prior steps (calibration, stitching, axis extraction, etc.) succeeded, ruling out irreparable errors in earlier operations.  
**Alternative Explanations**:  
- `walls_with_openings` might depend on `wall_solids` (from `extrude_walls`), which was not in the starting stock or processed.  
- The `source_sheets` and `west_metric` might require additional processing (e.g., `build_wall_footprints`) before `cut_openings`.  

This skill highlights the dependency chain but does not confirm all prerequisites, as the trajectory did not test them.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Door Position Resolution via Wall Network and Room Boundaries

**Supported Rules:**  
1. **Dependency Chain:** `resolve_door_positions` can be executed **after** `weld_endpoints` (produces `wall_network`) and `trace_rooms` (produces `room_boundaries`). This sequence ensures wall connectivity and room enclosures are defined before locating openings.  
   - *Observation:* Trajectory R12 successfully used `resolve_door_positions` after `wall_network` and `room_boundaries` were available (steps 3–6).  

2. **Assembled Plan Calibration:** If `assembled_plan` (from `stitch_sheets`) is already in the inventory, calibrating individual sheets (`calibrate_east_sheet`, `calibrate_west_sheet`) is **unnecessary**.  
   - *Observation:* R12’s starting stock included `assembled_plan` (from `stitch_sheets`), bypassing the need for east/west calibration.  

**Unresolved Cases:**  
- **Alternative Path:** If `assembled_plan` is missing, calibrating fragments (`east_metric`, `west_metric`) might be required before `stitch_sheets`. This was not tested in R12.  
- **Tool Redundancy:** The `calibrate_mosaic` tool (for assembled drawing calibration) was not used in R12. Its necessity depends on whether `assembled_plan` requires further alignment.  

**Evidence Rules Out:**  
- Repeating `resolve_door_positions` (step 6) after `door_positions` was already produced would void the candidate (per "single-use" rule).  
- Skipping `trace_rooms` (step 5) would leave `room_boundaries` missing, making `resolve_door_positions` invalid.  

**Applicability:** Valid for workflows where `assembled_plan` is pre-calibrated. Not generalizable to cases requiring fragment-specific calibration.  

**Trajectory Reference:** R12 (steps 3–6).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Room Boundary Tracing as a Prerequisite for Floor Slab Construction

**Supported Rule:**  
To produce `floor_slabs`, the operation `trace_rooms` (which generates `room_boundaries`) must be completed **before** `build_floor_slabs`. This sequence ensures that enclosed room boundaries are defined prior to slab creation.  

**Observations from Trajectory R13 (FP07):**  
1. **Step 3** explicitly uses `trace_rooms` to generate `room_boundaries`, which becomes an available output.  
2. **Step 4** invokes `build_floor_slabs` immediately after `room_boundaries` is available, confirming its dependency.  
3. The `floor_slabs` output is successfully produced and included in the final inventory, validated by the `publish` tool in **Step 5**.  

**Untested Possibility:**  
Alternative workflows might bypass `trace_rooms` if room boundaries are inferred from other outputs (e.g., `wall_network` or `assembled_plan`). However, this trajectory rules out such a path, as `room_boundaries` is explicitly required for `build_floor_slabs`.  

**Unresolved Case:**  
The dependency of `build_floor_slabs` on `room_boundaries` is established here, but other instances might involve different preconditions (e.g., direct use of `wall_footprints` or `split_axes`). This trajectory does not address those scenarios.  

**Applicability:**  
Valid for workflows where `room_boundaries` are not derivable from existing outputs like `wall_network` or `assembled_plan`. Requires `trace_rooms` to be executed prior to `build_floor_slabs`.  

**Citation:**  
Trajectory R13 (FP07) demonstrates the sequence `trace_rooms → build_floor_slabs` as critical for successful output.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill:  
**Rule:** To produce `walls_with_openings`, the steps `resolve_door_positions` and `cut_openings` must be executed in sequence, preceded by `trace_rooms` to establish room boundaries.  

**Applicability:**  
- **Confirmed by Trajectory R14 (FP07):**  
  - `trace_rooms` (step 1) generates `room_boundaries`, which indirectly informs door positioning.  
  - `resolve_door_positions` (step 2) produces `door_positions`, a prerequisite for `cut_openings` (step 3).  
  - `cut_openings` (step 3) successfully generates `walls_with_openings` using `door_positions` and existing `wall_solids` (from starting_stock).  
  - **Observation:** The sequence is valid here, but **no evidence rules out alternative paths** (e.g., bypassing `trace_rooms` if door positions are derived elsewhere).  

**Unresolved Cases:**  
- **Alternative Explanation:** If `wall_solids` were not in starting_stock, `cut_openings` might fail, but this instance assumes `wall_solids` is pre-existing.  
- **Generalization Caution:** This sequence works for FP07, but other instances may require additional steps (e.g., `extrude_walls` to create `wall_solids` from `wall_footprints`).  

**Caveat:** This rule is **instance-specific** and cannot establish a universal "always" or "never" pattern.
</trajectory_skill>

<trajectory_skill id="R15">


### Skill: Floor Slab Construction Dependency  
**Supported Rule**: If `wall_solids` are present in the inventory, `build_floor_slabs` must be executed prior to submission to fulfill the target deliverable `floor_slabs`.  
**Applicability**: Valid when the workflow includes `extrude_walls` (producing `wall_solids`) but lacks `build_floor_slabs` in the sequence.  
**Observations**:  
- Trajectory R15 failed because `floor_slabs` were never generated, despite `wall_solids` being created (step 7).  
- The `publish` step (step 8) was executed without `build_floor_slabs`, confirming the missing dependency.  
**Unresolved Case**: If `floor_slabs` could be derived from alternative outputs (e.g., `wall_solids` via implicit conversion), this rule would not apply. However, the toolset explicitly requires `build_floor_slabs` to produce `floor_slabs`.  
**Citation**: Trajectory R15 (steps 1–8) demonstrates that `build_floor_slabs` was omitted, leading to publication rejection.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Sequential Processing for Complete Model Assembly**  
**Supported Rules:**  
1. **Room Boundaries Must Precede Floor Slabs:** `trace_rooms` (produces `room_boundaries`) is required before `build_floor_slabs` (produces `floor_slabs`), as `room_boundaries` are a prerequisite for defining floor slab geometry.  
2. **Door Positions Enable Openings:** `resolve_door_positions` (produces `door_positions`) must precede `cut_openings` (produces `walls_with_openings`), as door positions determine where openings are cut in wall solids.  
3. **Integrated Calibration and Assembly:** `stitch_sheets` (produces `assembled_plan`) and calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`) are implicitly required to align fragments, as `assembled_plan` is in the starting stock.  

**Applicability:**  
This sequence applies when the starting inventory includes `assembled_plan`, `wall_axes`, `split_axes`, and wall solids, and the target requires finalizing door openings and floors.  

**Unresolved Cases:**  
- **Alternative Order for Wall Processing:** Could `extrude_walls` (produces `wall_solids`) precede `trace_rooms`? The evidence does not rule this out, as `wall_solids` is in the starting stock.  
- **Dependency on Calibration:** While `assembled_plan` is present, the role of `calibrate_mosaic` (produces `metric_mosaic`) remains untested in this trajectory.  

**Citations:**  
- Trajectory `R16` confirms `trace_rooms → build_floor_slabs → resolve_door_positions → cut_openings → publish` as a valid path.  
- Observations in steps 1–5 validate the necessity of intermediate outputs for subsequent tools.  

**Note:** This skill is instance-specific; other workflows may exist depending on starting stock or tool availability.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill:  
**Sequence for Walls with Openings**  
To produce `walls_with_openings`, the following steps must be executed in sequence:  
1. **Extrude walls** to generate `wall_solids` (via `extrude_walls`).  
2. **Resolve door positions** to determine opening locations (via `resolve_door_positions`).  
3. **Cut openings** in wall solids using resolved positions (via `cut_openings`).  

**Applicability**:  
This sequence is necessary when the target deliverable requires walls with scheduled openings. It assumes the availability of wall footprints (`wall_footprints`) or an assembled plan (`assembled_plan`) to derive wall solids.  

**Unresolved Cases**:  
- The trajectory **R17** failed to execute `extrude_walls` or `resolve_door_positions`, leaving `walls_with_openings` unproduced. This rules out premature publication (as in step 4 of R17).  
- Alternative explanations (e.g., `door_positions` already existing in starting_stock) are **invalidated** by the absence of `door_positions` in `available_outputs` after step 4.  
- The skill does **not** apply if openings are pre-defined in `wall_footprints` (e.g., via `build_wall_footprints`), but this scenario is untested.  

**Citation**:  
Trajectory R17’s failed publication (step 4) confirms that `walls_with_openings` is a prerequisite for submission, and its absence invalidates the deliverable.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: **Room Tracing Precedes Floor Slab Construction**  
**Supported Rule**: To generate `floor_slabs`, the operation `trace_rooms` must be executed after forming a coherent wall network (`wall_network`) via `split_intersections` and `weld_endpoints`, and after constructing wall footprints (`wall_footprints`).  
**Applicability**: This sequence is validated in trajectory R18 (FP07), where `trace_rooms` directly precedes `build_floor_slabs`, and all intermediate steps (splitting axes, welding endpoints, building wall footprints) are completed prior.  
**Unresolved Cases**:  
- **Untested Possibility**: Could `trace_rooms` be skipped if room boundaries are explicitly defined elsewhere?  
- **Ruled Out**: The evidence in R18 confirms that `build_floor_slabs` fails without `trace_rooms` (as `floor_slabs` is only produced after `trace_rooms` completes).  
**Alternative Explanation**: If `room_boundaries` were already available from a different process, `trace_rooms` might be redundant, but this is not tested here. The trajectory assumes `trace_rooms` is required for room identification.  

**Citation**: Trajectory R18 (steps 4–5) confirms `trace_rooms` → `build_floor_slabs` as a valid dependency chain.
</trajectory_skill>

<trajectory_skill id="R19">


### Skill: Completing the Floor-Plan Model  
**Supported Rules:**  
1. **Extrude walls** (`extrude_walls`) and **cut openings** (`cut_openings`) are required to generate `wall_solids` with scheduled door openings.  
2. **Build floor slabs** (`build_floor_slabs`) is necessary to fulfill the "room floors" requirement in the target deliverable.  
3. **Resolve door positions** (`resolve_door_positions`) must precede `cut_openings` to ensure openings are correctly placed in model coordinates.  

**Applicability:**  
These steps are critical for the `complete_model` deliverable, as evidenced by the rejection of the final publication in trajectory R19. The missing outputs `wall_solids`, `walls_with_openings`, and `floor_slabs` were not generated, and `door_positions` were absent from the inventory before submission.  

**Unresolved Cases:**  
- The trajectory did not use `calibrate_mosaic` or `trace_rooms`, which might be alternative paths to achieve the target, but their necessity is undetermined.  
- The order of `extrude_walls` and `build_floor_slabs` could vary without affecting the outcome, as no feedback rules out such flexibility.  

**Citations:**  
- Trajectory R19's publication rejection (step 7) confirms the absence of required artifacts (`wall_solids`, `walls_with_openings`, `floor_slabs`).  
- The starting stock lacked `east_metric` initially, but it was added via `calibrate_east_sheet` (step 1), highlighting the need for calibration steps before assembling the plan.  

**Alternative Explanations:**  
- The absence of `resolve_door_positions` might not always invalidate the model, but in this case, the lack of door positions directly correlates with the incomplete state of `walls_with_openings`.  
- The use of `build_wall_footprints` instead of `extrude_walls` suggests a potential deviation from the standard workflow, but no evidence rules out its validity in other contexts.
</trajectory_skill>

<trajectory_skill id="R20">


### Skill: Resolving Door Positions Requires Sequential Wall Preparation  
**Supported Rules:**  
1. **Dependency Chain:** `resolve_door_positions` requires prior completion of `weld_endpoints` (to create `wall_network`), `build_wall_footprints`, and `trace_rooms` (to generate `room_boundaries`). This sequence was critical in trajectory R20 to produce `door_positions`.  
2. **Inventory Prerequisites:** The initial inventory (`assembled_plan`, `split_axes`, `wall_axes`, `east_metric`, `west_metric`) must be combined with outputs from `weld_endpoints`, `build_wall_footprints`, and `trace_rooms` to enable `resolve_door_positions`.  

**Applicability:**  
- Valid in cases where wall networks, footprints, and room boundaries are explicitly required for door placement (as in R20).  
- **Untested Possibility:** Could `resolve_door_positions` bypass `trace_rooms` if room boundaries are inferred from other data?  
- **Evidence Rules Out:** Missing `wall_network` or `room_boundaries` would prevent `resolve_door_positions` in this instance (confirmed by R20’s step 4 success).  

**Unresolved Cases:**  
- Alternative workflows might exist if `wall_network` or `room_boundaries` are derived differently.  
- The role of `assembled_plan` and `split_axes` in door positioning remains unspecified.  

**Citation:** Trajectory R20 (steps 1–4) confirms the dependency chain; no contradictions observed.
</trajectory_skill>