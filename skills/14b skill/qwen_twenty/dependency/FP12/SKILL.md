<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rules**  
1. **Calibration Prerequisite**: To process the assembled plan, calibrate the mosaic (`calibrate_mosaic`) must first be executed. This generates `metric_mosaic`, which is required for subsequent wall-axis extraction.  
   - *Applicability*: Confirmed in trajectory R01, where `calibrate_mosaic` was the first step.  
   - *Unresolved*: Whether `metric_mosaic` is strictly necessary if `assembled_plan` is already calibrated (not tested here).  

2. **Wall Network Dependency**: `resolve_door_positions` requires prior completion of:  
   - `split_axes` (via `split_intersections` on `wall_axes`),  
   - `wall_network` (via `weld_endpoints` on `split_axes`),  
   - `room_boundaries` (via `trace_rooms`).  
   - *Applicability*: Trajectory R01 successfully resolved door positions after these steps.  
   - *Unresolved*: Whether `room_boundaries` is strictly required for door positioning (not explicitly tested here).  

3. **Submission Condition**: Use `publish` only when `door_positions` is in the inventory.  
   - *Applicability*: Trajectory R01 submitted successfully after `resolve_door_positions` generated `door_positions`.  

**Untested Possibilities**  
- Could `calibrate_east_sheet`/`calibrate_west_sheet` replace `calibrate_mosaic` if source sheets are uncalibrated?  
- Might `resolve_door_positions` bypass `trace_rooms` if room boundaries are inferred from `wall_network` alone?  

**Evidence-Ruled-Out Cases**  
- Repeating prior steps (e.g., re-running `calibrate_mosaic`) voids the candidate (trajectory R01 did not attempt this).  
- Publishing without `door_positions` is invalid (trajectory R01 only published after confirming its presence).  

**Trajectory Reference**  
- *R01* confirmed the sequence: `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `resolve_door_positions` → `publish`.  

**Alternative Explanations**  
- The order of `split_intersections` and `weld_endpoints` might be flexible if wall-axis topology is pre-validated.  
- `metric_mosaic` might be a byproduct of `calibrate_mosaic` rather than a direct input for later steps.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: **Cut Openings in Wall Solids to Achieve Deliverable**

**Supported Rule**:  
To deliver `walls_with_openings`, the `cut_openings` tool must be executed **after** `extrude_walls` (producing `wall_solids`) and `resolve_door_positions` (producing `door_positions`). This step is required to finalize the wall model with openings.

**Applicability**:  
- Observed in trajectory **R02**: The agent completed `extrude_walls` (step 6) and `resolve_door_positions` (step 7) but **did not invoke `cut_openings`**, leading to a failed publication.  
- The `walls_with_openings` output was never generated, confirming that `cut_openings` is a missing dependency for the deliverable.  

**Unresolved Cases**:  
- Alternative explanations (e.g., `cut_openings` being redundant or optional) are **ruled out** by the rejected publication, which implies the required output was absent.  
- No evidence suggests `cut_openings` was previously executed or that `walls_with_openings` was already in the inventory.  

**Actionable Insight**:  
Always check for `cut_openings` as a mandatory step when the deliverable is `walls_with_openings`. This trajectory confirms that skipping it results in failure, even if prior steps are correct.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Room Floor Slab Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms (`floor_slabs`), the following sequence is required:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to resolve crossings in axes.  
3. **Weld endpoints** (`weld_endpoints`) to form connected wall networks (`wall_network`).  
4. **Trace rooms** (`trace_rooms`) to identify room boundaries (`room_boundaries`).  
5. **Build floor slabs** (`build_floor_slabs`) using room boundaries as input.  
6. **Publish** (`publish`) when `floor_slabs` is confirmed in inventory.  

**Applicability:**  
This workflow applies when the starting inventory includes `assembled_plan` and `metric_mosaic` (as in trajectory R03). The steps rely on processing wall geometry before slab generation, ensuring room boundaries are derived from a resolved wall network.  

**Unresolved Cases:**  
- **Untested possibilities:** Could `calibrate_east_sheet`/`calibrate_west_sheet` or `extrude_walls` be bypassed if `metric_mosaic` already encodes sufficient spatial data?  
- **Evidence rules out:** Directly building `floor_slabs` without prior `trace_rooms` (as `room_boundaries` are explicitly required for slab placement).  

**Observations from R03:**  
- All steps earned reward 1, confirming their necessity for task success.  
- `process_score` incremented with each required operation, validating the sequence.  
- Final submission succeeded only after `floor_slabs` was confirmed in inventory.  

**Alternative Explanations:**  
Other trajectories might bypass `split_intersections` if axes are pre-resolved, or use `stitch_sheets` to derive `assembled_plan` first. However, R03’s success confirms this specific dependency chain for the given starting stock.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: **Ensure Floor Slabs Are Constructed Before Final Publication**

**Observations from Trajectory R04:**  
- The work order required a `complete_model` including "room floors and walls with all scheduled door openings."  
- The trajectory completed wall footprints (`wall_footprints`), extruded walls (`wall_solids`), resolved door positions (`door_positions`), and cut openings (`walls_with_openings`).  
- However, **`floor_slabs`** were never constructed, and the final `publish` attempt failed.  

**Established Dependencies:**  
- The `complete_model` deliverable requires **both** `walls_with_openings` and `floor_slabs` (implied by the task description and the failure to publish without them).  
- The `build_floor_slabs` tool was never invoked, and its output was absent from the final inventory.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** The model cannot be complete without `floor_slabs` (as evidenced by the failed publication).  
- **Untested:** Whether other components (e.g., `metric_mosaic` or `room_boundaries`) were sufficient for publication—though the task explicitly required floors and walls.  

**Alternative Explanations Preserved:**  
- The `starting_stock` did not include `floor_slabs`, but the trajectory did not attempt to build them. This could indicate an oversight or a missing dependency rule.  

**Applicability:**  
- Always check for `floor_slabs` in the inventory before using `publish` for this task.  
- If `floor_slabs` are missing, invoke `build_floor_slabs` first.  

**Unresolved Case:**  
- Whether `floor_slabs` are derived from `room_boundaries` or require separate construction (the trajectory assumes the latter).
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Model Assembly Workflow

**Supported Rules:**
- To deliver `walls_with_openings`, the sequence **`extrude_walls` → `resolve_door_positions` → `cut_openings`** is required.  
  - *Observation R05*: These steps were executed in order, producing `wall_solids`, `door_positions`, and finally `walls_with_openings` (confirmed in `available_outputs` before `publish`).  
- `extrude_walls` depends on prior wall network data (e.g., `wall_footprints`, `wall_network` in `starting_stock`).  
  - *Observation R05*: `wall_footprints` and `wall_network` were present in `starting_stock`, enabling `extrude_walls` without prior calibration or stitching steps.  

**Applicability:**  
- This workflow applies when `wall_footprints`/`wall_network` are pre-existing (as in R05) and the target is `walls_with_openings`.  
- No need to repeat prior steps (e.g., `stitch_sheets`, `calibrate_mosaic`) if their outputs are already in `starting_stock`.  

**Unresolved Cases:**  
- **Untested possibility**: Could `resolve_door_positions` precede `extrude_walls` if door positions are precomputed?  
  - *Evidence*: R05 required `resolve_door_positions` after `extrude_walls`, but this may not be universally necessary.  
- **Evidence rules out**: Repeating `extrude_walls` or `cut_openings` (as they void the candidate).  

**Alternative Explanations Preserved:**  
- The `starting_stock` may have included intermediate outputs (e.g., `wall_network`) from prior unobserved steps (e.g., `weld_endpoints`).  
- A single trajectory (R05) does not confirm that `resolve_door_positions` is strictly required for `cut_openings` in all cases.  

**Trajectory Reference:**  
- R05 confirmed the sequence `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish` with `task_success = true`.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Wall Model Assembly Workflow

**Supported Rules:**
- **Prerequisite Order:** `stitch_sheets` → `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` (observed in trajectory R06, steps 1–4; failure at step 6 suggests `build_wall_footprints` is not a valid predecessor to `cut_openings`).
- **Inventory Dependency:** `cut_openings` requires `wall_solids` (produced by `extrude_walls`) and `door_positions` (produced by `resolve_door_positions`), both untested in this trajectory.

**Applicability:**
- The trajectory confirms that `build_wall_footprints` cannot be used to generate `walls_with_openings` directly (ruled out by irreversible failure in step 6).
- Untested possibility: `extrude_walls` → `resolve_door_positions` → `cut_openings` may be the correct path to `walls_with_openings`.

**Unresolved Cases:**
- No evidence confirms whether `extrude_walls` or `resolve_door_positions` is required for `cut_openings` (trajectory R06 did not execute these steps).
- Alternative explanations for failure: `build_wall_footprints` might depend on uncalibrated metrics (e.g., `east_metric`/`west_metric`), but this is speculative.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Resolve Door Positions After Wall Network Construction

**Supported Rule**:  
To deliver `door_positions`, the `resolve_door_positions` tool must be executed **after** generating a `wall_network` (via `weld_endpoints`) and `room_boundaries` (via `trace_rooms`). These prerequisites establish spatial context for locating openings.

**Applicability**:  
- Observed in trajectory **R07**: Steps included `split_intersections`, `weld_endpoints` (producing `wall_network`), and `trace_rooms` (producing `room_boundaries`), but **`resolve_door_positions` was omitted**, leading to a missing `door_positions` output when attempting publication.  
- The `inspect` tool confirms that `door_positions` is not derivable from `assembled_plan`, `metric_mosaic`, or intermediate axes/split data alone.

**Unresolved Cases**:  
- **Untested possibility**: Could `resolve_door_positions` require `wall_solids` (not present in starting_stock) or `door_positions`-specific input metadata?  
- **Evidence rules out**: `door_positions` cannot be generated without explicitly invoking `resolve_door_positions`, as no other tool produces it.  

**Action Plan**:  
1. After `weld_endpoints` (for `wall_network`) and `trace_rooms` (for `room_boundaries`), **invoke `resolve_door_positions`** to generate `door_positions`.  
2. Confirm `door_positions` is in `available_outputs` before using `publish`.  

**Trajectory Reference**:  
- **R07**: Failed publication due to missing `door_positions` despite completing `wall_network` and `room_boundaries`.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Floor Slab Construction Dependency

**Established Rule:**  
To deliver `floor_slabs` for enclosed rooms, the `build_floor_slabs` operation must be executed **after** obtaining both `room_boundaries` (via `trace_rooms`) and `wall_footprints` (via `build_wall_footprints`). The trajectory demonstrates that omitting `build_floor_slabs` results in a rejected publication, as `floor_slabs` was never generated.

**Observations from Trajectory R08:**  
- `split_intersections`, `weld_endpoints`, and `trace_rooms` were executed successfully, producing `split_axes`, `wall_network`, and `room_boundaries`.  
- `build_wall_footprints` was called, adding `wall_footprints` to inventory, but the reward was 0 (suggesting it was not strictly required for the deliverable).  
- `publish` failed because `floor_slabs` (the required output) was missing from `available_outputs`.

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** The absence of `build_floor_slabs` in the trajectory definitively rules out publication without explicitly generating `floor_slabs`.  
- **Untested:** Whether `build_wall_footprints` is strictly necessary (its reward was 0) or if alternative pathways (e.g., using `wall_network` directly) could achieve the deliverable.  

**Alternative Explanations:**  
- The `build_wall_footprints` step might have been a red herring, as its omission could have been tolerated if `wall_network` or other outputs sufficed for `build_floor_slabs`.  
- The failure to call `build_floor_slabs` was the sole barrier to publication, but this does not confirm it as the *only* required predecessor (e.g., could `room_boundaries` alone suffice?).  

**Applicability:**  
This rule applies to work orders requiring `floor_slabs` when `room_boundaries` and `wall_footprints` are present. Future tasks should prioritize `build_floor_slabs` after these prerequisites.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules:**
- **Floor Slab Dependency:** Building `floor_slabs` (via `build_floor_slabs`) is required for the `complete_model` deliverable. Observations from trajectory **R09** confirm this step was completed successfully (step 5), contributing to partial fulfillment.
- **Door Positioning Limitation:** Resolving `door_positions` (via `resolve_door_positions`) is necessary but **insufficient** for publication. Trajectory **R09** shows this step was completed (step 6), yet `publish` failed, indicating missing dependencies (e.g., `walls_with_openings`).

**Applicability:**
- The `complete_model` requires both `floor_slabs` and `walls_with_openings`. Trajectory **R09** omitted `extrude_walls` (produces `wall_solids`) and `cut_openings` (produces `walls_with_openings`), which are prerequisites for final publication. These steps were untested in this case but are implied by the failed `publish` outcome.

**Unresolved Cases:**
- **Untested Possibility:** Whether `extrude_walls` and `cut_openings` could be omitted if `walls_with_openings` were already present in `starting_stock` (not the case here). 
- **Evidence-Ruled-Out:** The assumption that `resolve_door_positions` alone suffices for publication is invalid, as shown by the rejected `publish` attempt in trajectory **R09**.

**Actionable Insight:**  
To achieve `complete_model`, ensure:  
1. `floor_slabs` are built.  
2. `walls_with_openings` are generated via `extrude_walls` → `cut_openings` after `resolve_door_positions`.  
3. All required artifacts are confirmed in inventory before calling `publish`.  

**Trajectory Reference:**  
- **R09** demonstrates that missing `walls_with_openings` voids publication despite successful `floor_slabs` and `door_positions`.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Model Assembly Workflow

**Supported Rules:**  
- **Dependency Chain for Walls:**  
  `weld_endpoints` → `trace_rooms` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`  
  *Observations (R10):* All steps in this chain were executed sequentially, producing `wall_network`, `room_boundaries`, `wall_solids`, and `walls_with_openings` required for the deliverable.  

- **Floor Slab Integration:**  
  `build_floor_slabs` must follow `trace_rooms` to ensure room boundaries are defined before slab creation.  
  *Observations (R10):* `floor_slabs` was generated after `room_boundaries` (step 3).  

- **Publication Trigger:**  
  `publish` is valid only when `floor_slabs` and `walls_with_openings` are confirmed.  
  *Observations (R10):* Submission occurred after all required outputs were present (step 8).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Reordering `trace_rooms` and `weld_endpoints` (dependency order not validated).  
- **Ruled Out:** Need for `calibrate_east_sheet`/`calibrate_west_sheet` (starting_stock already included `metric_mosaic`, implying calibration was precompleted).  

**Alternative Explanations:**  
- `stitch_sheets` or `split_intersections` might be bypassed if `assembled_plan` is prevalidated (not tested here).  
- `extrude_walls` could theoretically precede `resolve_door_positions` if door coordinates are model-independent (not confirmed).  

**Caveat:** This trajectory does not confirm universal dependencies—only the specific sequence that succeeded here.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Wall Model Construction with Openings

**Supported Rules & Observations**  
- **Required Path**: To deliver `walls_with_openings`, the sequence `extrude_walls → cut_openings` is necessary.  
  - `extrude_walls` generates `wall_solids` (prerequisite for `cut_openings`).  
  - `cut_openings` produces the target `walls_with_openings`.  

- **Observed Valid Steps** (from trajectory **R11**):  
  - `extract_wall_axes`, `split_intersections`, and `weld_endpoints` were successfully executed, producing `wall_network`.  
  - These steps likely contributed to wall structure definition but are not directly required for `walls_with_openings`.  

- **Failed Attempt**:  
  - `resolve_door_positions` was attempted but caused irreversible failure. This step is unrelated to `walls_with_openings` and likely part of an alternative (untested) workflow for door placement.  

- **Unresolved Dependencies**:  
  - The trajectory omitted `extrude_walls` (required to generate `wall_solids` for `cut_openings`).  
  - No evidence confirms whether `extrude_walls` is optional or if `wall_network` can substitute for `wall_solids`.  

**Applicability**  
- This skill applies to tasks requiring `walls_with_openings` when `assembled_plan` and `metric_mosaic` are already available.  
- **Untested Possibility**: `wall_network` might indirectly support `cut_openings` if `wall_solids` are derived from it (not confirmed by evidence).  
- **Evidence-Ruled-Out Possibility**: The path involving `resolve_door_positions` is invalid for this task.  

**Alternative Explanations**  
- The failure at `resolve_door_positions` may stem from missing `door_positions` input or incorrect prior processing.  
- The absence of `extrude_walls` in the trajectory leaves uncertainty about its necessity; it may be redundant if `wall_solids` are already present in `starting_stock` (unconfirmed).  

**Actionable Insight**  
Prioritize `extrude_walls` → `cut_openings` to achieve `walls_with_openings`. Avoid `resolve_door_positions` unless door-coordinate data is explicitly required.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Floor-Plan Model Assembly Workflow

**Supported Rules:**  
1. **Room Boundary Identification First:** `trace_rooms` must precede floor slab construction (`build_floor_slabs`) to define spatial boundaries for flooring.  
2. **Wall Network to Solids Pipeline:** `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` is required to generate walls with openings.  
3. **Publication Dependency:** `publish` is only valid when `floor_slabs`, `walls_with_openings`, and `assembled_plan` are confirmed in inventory.  

**Applicability:**  
- Observed in trajectory **R12** (successful outcome).  
- Starting_stock included `wall_network`, which enabled `extrude_walls` without prior `build_wall_footprints` (suggesting `wall_network` may implicitly satisfy wall footprint requirements).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `split_intersections` or `weld_endpoints` have been used to refine wall axes/network before extrusion? (Not required in this case but not ruled out.)  
- **Evidence-Ruled Out:** Reusing `source_sheets` directly for publication is invalid, as `assembled_plan` and `metric_mosaic` were required for acceptance.  

**Alternative Explanations:**  
- The `wall_network` in starting_stock might have been generated via unstated prior steps (e.g., `stitch_sheets` + `split_intersections`).  
- `resolve_door_positions` could theoretically precede `cut_openings`, but this trajectory confirms the observed order as valid.  

**Caveat:** This sequence is provisional; dependencies may vary across instances.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Wall Model Assembly with Openings

**Supported Rule**:  
To deliver walls with scheduled openings cut, perform the sequence:  
1. `build_wall_footprints` → 2. `extrude_walls` → 3. `resolve_door_positions` → 4. `cut_openings` → 5. `publish`.  

**Applicability**:  
- **Observations**: In trajectory R13, this sequence completed the required output `walls_with_openings` with 4 processing steps and 1 submission, achieving `task_success`. The starting inventory included preprocessed data (`assembled_plan`, `wall_network`, etc.), so no calibration or stitching steps were needed.  
- **Dependencies**: `extrude_walls` requires `wall_footprints` (produced by step 1). `cut_openings` requires `wall_solids` (from step 2) and `door_positions` (from step 3).  

**Unresolved Cases**:  
- **Untested Possibility**: Could `resolve_door_positions` be reordered with `extrude_walls`? The evidence does not rule this out.  
- **Alternative Explanations**: The starting inventory might have included `wall_solids` or `door_positions` implicitly, but the trajectory explicitly shows their production.  

**Evidence Rules Out**:  
- Calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`) were unnecessary here, as the starting stock already included `metric_mosaic` and `assembled_plan`.  

**Note**: This rule applies to this instance but cannot be generalized as an "always" rule without further testing.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Resolve Door Positions Explicitly

**Supported Rule**:  
To obtain `door_positions`, the `resolve_door_positions` tool must be explicitly invoked. This step is required even if intermediate outputs like `wall_solids` or `assembled_plan` are present. The evidence from trajectory **R14** shows that publication failed when `door_positions` were not generated, despite completing `extrude_walls` and other structural steps.

**Applicability**:  
- **Required for deliverables**: If the target is `door_positions`, `resolve_door_positions` must be called **after** wall geometry is fully defined (e.g., `wall_solids` produced by `extrude_walls`).  
- **Inventory check**: Ensure `wall_solids` or `wall_network` are in the confirmed inventory before invoking `resolve_door_positions`.  

**Unresolved Cases**:  
- The trajectory does not confirm whether `resolve_door_positions` depends on `metric_mosaic` or `split_axes` (both present in starting_stock). This dependency remains untested.  
- Alternative paths (e.g., using `wall_axes` or `room_boundaries` as inputs) are not ruled out but require further validation.  

**Observations from R14**:  
- Attempting to publish without `door_positions` resulted in rejection.  
- `resolve_door_positions` was never called, even though `wall_solids` were available.  
- The evidence **rules out** automatic generation of `door_positions` from prior steps.  

**Action Plan for Future Tasks**:  
1. After `extrude_walls` (producing `wall_solids`), invoke `resolve_door_positions` to generate `door_positions`.  
2. Verify `door_positions` is in the inventory before using `publish`.  
3. Avoid assuming `door_positions` are generated by other tools (e.g., `trace_rooms`, `weld_endpoints`).  

**Note**: A single failed attempt (R14) does not establish an "always" rule, but the pattern of publication failure without `door_positions` strongly indicates this step is mandatory.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Floor Slab Delivery Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms (`floor_slabs`), **weld endpoints** (`weld_endpoints`) must first generate a wall network (`wall_network`), then **trace rooms** (`trace_rooms`) must identify room boundaries (`room_boundaries`), and finally **build floor slabs** (`build_floor_slabs`) can be executed. Submission via `publish` is valid only when `floor_slabs` is confirmed in inventory.

**Applicability:**  
- **Trajectory R15** confirms this sequence:  
  - `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish`  
  - Starting stock included `wall_axes` and `split_axes`, but `wall_network` was explicitly required for `trace_rooms`.  
  - `floor_slabs` was the sole required output for acceptance.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `trace_rooms` bypass `weld_endpoints` if `wall_network` already existed in starting_stock?  
- **Ruled Out:** `calibrate_east_sheet`/`calibrate_west_sheet` were unused here, but their outputs (`east_metric`, `west_metric`) are unrelated to `floor_slabs`.  

**Alternative Explanations Preserved:**  
- The dependency chain assumes `wall_network` is mandatory for `trace_rooms`. If `wall_network` could be derived from `wall_axes` directly (without `weld_endpoints`), this would be an alternative path. However, R15’s success depends on the explicit use of `weld_endpoints`.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Floor Slab Construction Dependency

**Supported Rule:**  
To deliver room floor slabs (`floor_slabs`), the `build_floor_slabs` tool must be executed after room boundaries are defined. The trajectory **R16** demonstrates that even with `room_boundaries` in starting_stock and completed operations like `extrude_walls` and `cut_openings`, the required output `floor_slabs` was absent, leading to `publish` rejection. This establishes that `build_floor_slabs` is a mandatory, untested prerequisite for the deliverable.

**Applicability:**  
- **Confirmed:** The failure in **R16** rules out completing the task without explicitly calling `build_floor_slabs`.  
- **Untested:** Whether `build_floor_slabs` depends on additional unmentioned inputs (e.g., `wall_solids` or `room_boundaries` refinement) remains unresolved.  

**Observations from R16:**  
- `floor_slabs` was never produced despite `room_boundaries` being present.  
- The final `publish` attempt failed because the required output was missing, confirming the necessity of `build_floor_slabs`.  

**Unresolved Cases:**  
- No evidence confirms or denies if `build_floor_slabs` requires `wall_solids` or `walls_with_openings` as inputs.  
- Alternative paths (e.g., bypassing `extrude_walls`) are untested.  

**Actionable Insight:**  
Always verify `floor_slabs` is explicitly generated via `build_floor_slabs` before submission, even if intermediate steps like `extrude_walls` or `cut_openings` succeed.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Cut Openings After Resolving Door Positions

**Supported Rule**:  
To deliver a `complete_model` requiring walls with scheduled door openings, **`cut_openings` must be executed after `resolve_door_positions`** to generate `walls_with_openings`. This step is critical for publication acceptance, as evidenced by the failed submission in trajectory **R17** when `walls_with_openings` was absent.

**Applicability**:  
- **Observed Conditions**: In R17, `resolve_door_positions` (producing `door_positions`) was executed, but `cut_openings` (required to produce `walls_with_openings`) was skipped. The subsequent `publish` attempt failed, confirming that `walls_with_openings` is a required artifact for the deliverable.  
- **Inventory Check**: At step 8, available outputs included `door_positions` and `wall_solids` but not `walls_with_openings`, directly linking the missing step to the publication rejection.

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled Out**: The necessity of `cut_openings` is confirmed by the failed publication. No alternative path to `walls_with_openings` exists in the toolset.  
- **Untested**: Whether reordering `resolve_door_positions` and `extrude_walls` could optimize the workflow (e.g., resolving door positions before wall extrusion). However, the current trajectory shows `extrude_walls` precedes `resolve_door_positions`, which may be valid but untested.

**Alternative Explanations**:  
- The failure might also stem from missing `build_wall_footprints` or `weld_endpoints`, but these were successfully executed in R17. The sole missing required output was `walls_with_openings`, directly tied to the omitted `cut_openings` step.  

**Actionable Insight**:  
Future tasks must ensure `cut_openings` is invoked **after** `resolve_door_positions` and **after** `extrude_walls` (to use `wall_solids` as input). This aligns with the dependency chain:  
`extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Wall Model Assembly with Openings

**Supported Rule:**  
To deliver `walls_with_openings`, the required sequence is:  
1. **Build wall footprints** (`build_wall_footprints`) to establish foundational wall geometry.  
2. **Extrude walls** (`extrude_walls`) to generate full-height wall solids (`wall_solids`).  
3. **Resolve door positions** (`resolve_door_positions`) to map openings to model coordinates (`door_positions`).  
4. **Cut openings** (`cut_openings`) using `wall_solids` and `door_positions` to produce `walls_with_openings`.  
5. **Publish** only after confirming `walls_with_openings` is in the inventory.  

**Applicability:**  
- This sequence succeeded in trajectory **R18** with a `task_success` outcome.  
- Pre-existing inventory (`starting_stock`) included `wall_network`, `split_axes`, and `assembled_plan`, which likely bypassed earlier steps like `stitch_sheets` or `trace_rooms`.  
- `resolve_door_positions` and `cut_openings` were critical for achieving the target output.  

**Unresolved Cases:**  
- **Untested possibility:** Could `build_wall_footprints` be omitted if `wall_network` directly feeds into `extrude_walls`? (Not confirmed here; `build_wall_footprints` was executed in R18.)  
- **Evidence rules out:** Calibration of fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or mosaic registration (`stitch_sheets`, `calibrate_mosaic`) since `assembled_plan` and `metric_mosaic` were already in `starting_stock`.  

**Alternative Explanations:**  
- The `wall_network` in `starting_stock` might have implicitly included footprint data, but `build_wall_footprints` was still required in R18.  
- `extrude_walls` might depend on `wall_footprints` rather than `wall_network` (as per tool descriptions).  

**Observations from R18:**  
- Each step completed without voiding the candidate.  
- `process_score` reached 1.0 upon successful `publish` after `walls_with_openings` was confirmed.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Floor-Plan Model Completion

**Supported Rule**:  
To deliver a complete floor-plan model with rooms, walls, and door openings, the sequence `extrude_walls → resolve_door_positions → cut_openings → publish` is effective when starting from an inventory containing `assembled_plan`, `floor_slabs`, `wall_network`, and `split_axes`. This chain produces `walls_with_openings`, which, combined with pre-existing `floor_slabs`, satisfies the required output `complete_model`.

**Applicability**:  
- **Observations**: Trajectory **R19** confirmed that `extrude_walls` (generating `wall_solids`), `resolve_door_positions` (producing `door_positions`), and `cut_openings` (yielding `walls_with_openings`) were necessary to fulfill the deliverable. The `publish` step succeeded only after all required artifacts were present.  
- **Inventory Context**: Pre-existing `assembled_plan`, `floor_slabs`, and `wall_network` (from `starting_stock`) eliminated the need for calibration, stitching, or room-tracing steps.  

**Unresolved Cases**:  
- **Untested Possibilities**: Alternative paths (e.g., reusing `wall_footprints` instead of `extrude_walls`) or different orderings of `resolve_door_positions` and `cut_openings` are not ruled out by this evidence.  
- **Constraints**: This rule applies only when `assembled_plan`, `floor_slabs`, and `wall_network` are already present. If these are missing, calibration (`calibrate_east_sheet`, `calibrate_west_sheet`, `stitch_sheets`) or room-tracing (`trace_rooms`) might be required.  

**Caveat**: A single trajectory cannot establish universal dependencies. This skill is provisional and context-specific to the starting_stock of **R19**.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor-Plan Model Completion

**Supported Rule**:  
To deliver a complete floor-plan model with rooms, floors, and walls including scheduled door openings, the required sequence involves:  
1. **`build_wall_footprints`** (to create wall foundations)  
2. **`extrude_walls`** (to generate full-height wall solids)  
3. **`resolve_door_positions`** (to locate openings in model coordinates)  
4. **`cut_openings`** (to finalize wall solids with openings)  
5. **`publish`** (once all required artifacts are confirmed).  

**Applicability**:  
- The starting inventory included `floor_slabs`, `assembled_plan`, and `wall_network`, but `walls_with_openings` was missing. The trajectory explicitly filled this gap by executing the above steps.  
- The `publish` step succeeded only after `walls_with_openings` was produced, confirming it as a required artifact for `complete_model`.  

**Unresolved Cases**:  
- **Untested**: Whether `build_wall_footprints` could be skipped if `wall_network` sufficed (not tested here).  
- **Evidence Rules Out**: Reusing `wall_solids` from prior steps (e.g., `extrude_walls` was required despite `wall_solids` being in starting_stock, implying it was incomplete or outdated).  

**Trajectory ID**: R20  
**Observation**: The process_score increased incrementally with each required operation, peaking at 1.0 upon successful publication.
</trajectory_skill>