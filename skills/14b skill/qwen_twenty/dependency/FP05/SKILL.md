<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution Workflow

**Established Rule**:  
To resolve door positions in model coordinates (`door_positions`), the following sequence is required:  
1. **Stitch fragments** (`stitch_sheets`) to assemble the plan.  
2. **Extract wall axes** (`extract_wall_axes`) and **split intersections** (`split_intersections`).  
3. **Weld endpoints** (`weld_endpoints`) to form a coherent wall network.  
4. **Resolve door positions** (`resolve_door_positions`) using the processed geometry.  

**Observations from Trajectory R01**:  
- The successful resolution of `door_positions` depended on prior completion of `assembled_plan`, `split_axes`, and `wall_network`.  
- Calibration of the west fragment (`calibrate_west_sheet`) was necessary to generate `west_metric`, which, along with pre-existing `east_metric`, enabled `stitch_sheets`.  
- The workflow adhered to dependencies implied by the tool outputs (e.g., `split_intersections` required `wall_axes`).  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: Alternative paths (e.g., skipping `split_intersections` or using `wall_footprints` directly) are not ruled out by this instance.  
- **Ruled Out**: No evidence supports bypassing `stitch_sheets` or `weld_endpoints` for door positioning in this context.  

**Limitations**:  
This sequence is provisional and context-specific. A single example cannot confirm it as an *always* rule. Other instances may require different preprocessing steps or tool orders.  

**Cited Trajectory**: R01 (successful `door_positions` generation via the above workflow).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: **Room Floor Slab Workflow**

**Supported Rules**  
- **Sequence Requirement**: To produce `floor_slabs`, the following steps are required in this order:  
  1. `stitch_sheets` (to assemble fragments into `assembled_plan`)  
  2. `extract_wall_axes` → `split_intersections` → `weld_endpoints` (to generate `wall_network`)  
  3. `build_wall_footprints` (to create `wall_footprints`)  
  4. `trace_rooms` (to identify `room_boundaries`)  
  5. `build_floor_slabs` (final output).  

**Applicability**  
- This sequence is valid when starting with `east_metric`, `west_metric`, and `source_sheets` (as in this instance).  
- `calibrate_east_sheet`/`calibrate_west_sheet` are **not required** here, as their outputs (`east_metric`, `west_metric`) were already present in `starting_stock`.  

**Unresolved Cases**  
- **Untested Possibility**: Could `calibrate_east_sheet`/`calibrate_west_sheet` be omitted if `east_metric`/`west_metric` are already available? (This instance confirms it is possible, but no evidence rules out other scenarios where calibration might be mandatory.)  
- **Alternative Paths**: Reordering independent steps (e.g., `split_intersections` before `weld_endpoints`) is untested here but not explicitly ruled out by the observations.  

**Observations**  
- Trajectory **R02** confirms success with this sequence, but a single example cannot establish universal rules.  
- `trace_rooms` must precede `build_floor_slabs` (as `room_boundaries` is a prerequisite for floor slabs).  

**Note**: Always verify `available_outputs` via `inspect` before reusing prior steps to avoid voiding the candidate.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: **Build Floor Slabs Before Submission**

**Supported Rules:**  
- To deliver the "complete_model" (room floors + walls with door openings), **`floor_slabs`** must be present in the inventory at submission time.  
- The trajectory confirms that **`walls_with_openings`** (from `cut_openings`) and other prerequisites were completed, but **`floor_slabs`** were never generated. This explains the `publication_rejected` outcome (observed in step 6).  

**Applicability:**  
- **Required:** If the target includes "room floors," `build_floor_slabs` must be executed **after** wall-related steps (e.g., `cut_openings`) but **before** `publish`.  
- **Untested Possibility:** Could `floor_slabs` be generated earlier in the workflow? The evidence does not rule this out, but the current trajectory shows it was omitted.  

**Unresolved Cases:**  
- Whether `floor_slabs` depends on prior steps like `trace_rooms` or `build_wall_footprints` (not explicitly tested here).  
- Alternative explanations for the rejection (e.g., missing `metric_mosaic` calibration) are not ruled out by this trajectory alone.  

**Cited Evidence:**  
- Trajectory **R03** shows `floor_slabs` was never produced, yet `publish` failed.  
- Observations after step 5 confirm `walls_with_openings` were available but `floor_slabs` were not.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Wall Model Preparation

**Supported Rules:**
- To deliver `walls_with_openings`, **`cut_openings`** must be executed **after** `extrude_walls` (to generate `wall_solids`) and **after** `resolve_door_positions` (to locate openings in model coordinates).  
- **`resolve_door_positions`** is required to provide input for `cut_openings`.  
- **`extrude_walls`** must be performed before `cut_openings` to generate the wall solids that openings are cut into.  

**Applicability:**  
This applies to work orders targeting `walls_with_openings` when `wall_footprints` (not `wall_solids`) are in the starting inventory. The trajectory `R04` confirms that omitting `extrude_walls` prevents `cut_openings` from being triggered, leading to publication failure.  

**Unresolved Cases:**  
- Whether `build_floor_slabs` is necessary for `walls_with_openings` (trajectory `R04` included it but the deliverable failed; no evidence confirms its relevance).  
- Alternative paths using `wall_network` or `room_boundaries` to infer wall geometry (not tested here).  

**Observations from R04:**  
- `resolve_door_positions` (step 1) and `trace_rooms` (step 2) were executed but did not contribute to `walls_with_openings`.  
- `build_floor_slabs` (step 3) added `floor_slabs` but did not enable publication.  
- `publish` failed because `walls_with_openings` was not in the inventory.  

**Untested Possibility:**  
- If `extrude_walls` were executed before `build_floor_slabs`, would `cut_openings` then succeed? (Not ruled out by evidence.)  

**Evidence-Ruled-Out Possibility:**  
- `publish` can succeed without `walls_with_openings` (trajectory `R04` attempted this but failed).  

---  
This skill prioritizes `extrude_walls` → `cut_openings` as the critical path for `walls_with_openings`, while preserving ambiguity about non-essential steps like `build_floor_slabs`.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Instance FP05

**Rule Supported by Observations:**  
To generate `door_positions`, the `resolve_door_positions` tool **must be executed** after wall axes and split axes are available. The trajectory shows that even after producing `split_axes` (step 4), the required `door_positions` output was never generated, and publication failed. This establishes that `resolve_door_positions` is a **mandatory missing step** in the sequence.

**Applicability:**  
- **Required Dependency:** `resolve_door_positions` depends on `split_axes` (produced by `split_intersections`) and likely wall network data (not explicitly present in the inventory).  
- **Ordering:** `resolve_door_positions` must occur after `split_intersections` but before `publish`.

**Unresolved Cases:**  
- The trajectory does not test whether `resolve_door_positions` requires additional inputs (e.g., `wall_network` or `room_boundaries`) beyond `split_axes`.  
- It is unclear if `resolve_door_positions` can be executed earlier if `split_axes` is available sooner.

**Cited Evidence:**  
- Trajectory R05 steps 1–4 produced `split_axes` but omitted `resolve_door_positions`, leading to a failed publication attempt (step 5).  
- The `door_positions` output was never added to `available_outputs`, confirming the tool was not executed.  

**Alternative Explanations Preserved:**  
- The failure might also stem from missing prerequisites for `resolve_door_positions` (e.g., incomplete wall network data).  
- The tool might require explicit input from `wall_solids` or `walls_with_openings`, which were not part of the inventory.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Wall Model Construction Workflow

**Supported Rules**  
1. **Sequential Dependency Chain**:  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`  
   *Observations (R06):* Each step in this chain was executed in order, producing required intermediate outputs (`wall_axes`, `split_axes`, `wall_network`, `wall_solids`, `door_positions`, `walls_with_openings`) to enable subsequent operations.  

2. **Input-Output Reuse**:  
   - Starting stock (`assembled_plan`, `east_metric`, `west_metric`) was reused without recalibration.  
   - `wall_solids` (from `extrude_walls`) was used as input for `cut_openings`.  

**Applicability**  
- This workflow applies when the deliverable is `walls_with_openings` and starting stock includes `assembled_plan` + calibrated fragments.  
- Assumes no missing inputs (e.g., `wall_axes` from `extract_wall_axes` is required before `split_intersections`).  

**Unresolved Cases**  
- **Untested Possibility**: Could `resolve_door_positions` be reordered before `extrude_walls`? (Not tested here; depends on whether door positions require wall solids.)  
- **Evidence-Ruled Out**: Repeating prior steps (e.g., rerunning `extract_wall_axes`) is invalid, as confirmed by the "single-use processing" rule in the context.  

**Alternative Explanations**  
- If `split_intersections` or `weld_endpoints` failed, the workflow would require fallbacks (e.g., manual axis adjustment).  
- The success here does not guarantee the same sequence works for other deliverables (e.g., `floor_slabs`).  

Cite: Trajectory R06 (steps 1–8), observations confirming irreversible_success for each operation.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Room Floor Slab Workflow**

**Supported Rules:**  
- To deliver `floor_slabs`, the workflow must include:  
  1. Calibrating both east and west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) to produce `east_metric` and `west_metric`.  
  2. Stitching fragments into an `assembled_plan` via `stitch_sheets`.  
  3. Extracting wall axes (`extract_wall_axes`) and splitting intersections (`split_intersections`) to generate `split_axes`.  
  4. Welding endpoints into a `wall_network` via `weld_endpoints`.  
  5. Tracing enclosed rooms (`trace_rooms`) to produce `room_boundaries`.  
  6. Building floor slabs (`build_floor_slabs`) using `room_boundaries` as input.  

**Applicability:**  
- Observed in **trajectory R07**: Calibration, stitching, and axis extraction were completed, but `floor_slabs` were not generated before submission. The attempt to `publish` failed because `floor_slabs` were missing from the inventory.  
- The required output `floor_slabs` depends on `room_boundaries`, which requires `trace_rooms` (not executed in R07).  

**Unresolved Cases:**  
- **Untested possibility**: Whether `split_intersections` and `weld_endpoints` are strictly required for `room_boundaries` (trajectory R07 skipped these steps).  
- **Evidence rules out**: Publishing without `floor_slabs` in inventory (R07’s failed submission confirms this).  

**Alternative Explanations:**  
- If `trace_rooms` or `build_floor_slabs` were omitted due to missing inputs (e.g., incomplete wall networks), the task would still fail.  

**Cited Trajectory:**  
- **R07**: Steps 1–3 (calibration, stitching, axis extraction) completed but `floor_slabs` missing; `publish` rejected.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Wall Opening Preparation Workflow

**Supported Rule:**  
To deliver a complete floor-plan model with scheduled door openings, **`cut_openings`** must be executed after **`extrude_walls`** (to generate `wall_solids`) and **`resolve_door_positions`** (to obtain `door_positions`). This sequence ensures wall solids are modified with openings before final submission.

**Applicability:**  
- Observed in trajectory **R08**: The `resolve_door_positions` step (step 4) successfully produced `door_positions`, and `build_wall_footprints` (step 3) was executed. However, **`extrude_walls`** (required to generate `wall_solids` for `cut_openings`) was never performed.  
- The failed `publish` attempt (step 7) indicates the required `walls_with_openings` output was missing from the inventory, despite `door_positions` being available.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested**: Whether `extrude_walls` could have been used with existing `wall_axes` (from starting_stock) to generate `wall_solids`, followed by `cut_openings` using `door_positions`.  
- **Ruled Out**: The assumption that `build_wall_footprints` (step 3) directly produces wall solids compatible with `cut_openings`—this is invalid, as `cut_openings` explicitly requires `wall_solids` (produced by `extrude_walls`).  

**Unresolved Cases:**  
- No evidence confirms whether `extrude_walls` was intentionally skipped or omitted due to a misinterpretation of dependencies.  
- Alternative paths (e.g., reusing `wall_axes` without extrusion) remain untested and could theoretically bypass `cut_openings`, though this would violate the tool’s documented input requirements.  

**Cited Trajectory:**  
- **R08**: Steps 1–6 show partial wall preparation but omit `extrude_walls` and `cut_openings`, leading to a failed `publish` due to missing `walls_with_openings`.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Model Completion

**Supported Rule:**  
To deliver a complete floor-plan model with rooms and door openings, **extrude walls** to generate solids, **resolve door positions**, **cut openings** in walls, **trace room boundaries**, and **build floor slabs**. Finalize with `publish` when all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are confirmed.

**Applicability:**  
- **Dependencies:**  
  - `extrude_walls` requires `wall_footprints` (available in starting_stock).  
  - `cut_openings` depends on `wall_solids` (produced by `extrude_walls`).  
  - `trace_rooms` needs `wall_network` (available in starting_stock).  
  - `build_floor_slabs` requires `room_boundaries` (produced by `trace_rooms`).  

- **Ordering:**  
  The sequence `extrude_walls → resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs` ensures prerequisites are met for subsequent steps.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `trace_rooms` be deferred until after `cut_openings`? This trajectory does not test this.  
- **Evidence-Ruled-Out:** Repeating prior steps (e.g., rerunning `extrude_walls`) is invalid, as confirmed by the "single-use" rule and the trajectory’s irreversible progress.  

**Instance-Specific Context:**  
Trajectory **R09** (instance `FP05`) succeeded using this workflow. However, a single example cannot confirm universal rules—alternative paths (e.g., reordering independent steps like `calibrate_mosaic` or `stitch_sheets`) remain untested.  

**Preserved Alternatives:**  
- Whether `split_axes` or `weld_endpoints` could substitute for `wall_network` in `trace_rooms`.  
- If `door_positions` could be derived from `wall_axes` instead of `resolve_door_positions`.  

This skill reflects observed dependencies in **R09** but avoids overgeneralization.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: **Extrude Walls and Cut Openings for Final Deliverable**

**Supported Rules:**  
- To produce `walls_with_openings`, the required sequence is:  
  `wall_network` → `extrude_walls` (producing `wall_solids`) → `resolve_door_positions` (producing `door_positions`) → `cut_openings`.  
- `trace_rooms` is not required for this deliverable and may conflict with the workflow if executed prematurely (as seen in **R10**, step 5).  

**Applicability:**  
- This rule applies when the target is `walls_with_openings` and `wall_network` is confirmed in the inventory (as in **R10**, step 4).  
- `stitch_sheets`, `extract_wall_axes`, and `split_intersections` are preparatory steps for generating `wall_network` but are not directly part of the final sequence.  

**Unresolved Cases:**  
- **Untested possibility:** Whether `calibrate_mosaic` or `build_floor_slabs` could influence `cut_openings` outcomes (not addressed in **R10**).  
- **Evidence rules out:** `trace_rooms` as a mandatory step for this deliverable, given its failure in **R10** and absence in the correct path to `walls_with_openings`.  

**Cited Trajectory:**  
- **R10** (steps 1–4): Confirmed `wall_network` availability but failed due to premature `trace_rooms` execution.  
- **R10** (step 5): Demonstrates that `trace_rooms` is not part of the valid path for `walls_with_openings`.  

**Alternative Explanations Preserved:**  
- The failure in **R10** might stem from incomplete resource allocation (e.g., missing `door_positions` input for `cut_openings`).  
- Other workflows (e.g., with different `starting_stock`) might require `trace_rooms` for room boundary validation before extrusion.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rule**:  
When the target is to deliver `door_positions` and the starting inventory includes `assembled_plan`, `east_metric`, and `west_metric`, the required processing sequence is:  
1. `extract_wall_axes` → produces `wall_axes`  
2. `split_intersections` → produces `split_axes`  
3. `weld_endpoints` → produces `wall_network`  
4. `resolve_door_positions` → produces `door_positions`  

**Applicability**:  
This sequence was confirmed in trajectory **R11** (observed steps 1–4). The `assembled_plan` in starting_stock bypassed the need for `stitch_sheets`, and the presence of `east_metric`/`west_metric` avoided recalibration steps.  

**Unresolved Cases**:  
- Untested: Could `split_intersections` be skipped if `wall_axes` are already non-intersecting?  
- Evidence rules out: No need to run `calibrate_mosaic` or `build_wall_footprints` when `assembled_plan` is already present.  

**Alternative Explanations**:  
Other paths (e.g., using `trace_rooms` first) are not invalidated but untested here. This skill assumes the observed sequence is optimal for this configuration.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Floor Slab Generation Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms, process wall axes by first splitting intersections (`split_intersections`), then welding endpoints to form a wall network (`weld_endpoints`). Subsequent steps require building wall footprints (`build_wall_footprints`), tracing room boundaries (`trace_rooms`), and finally generating floor slabs (`build_floor_slabs`). This sequence ensures the required dependencies (`room_boundaries`, `wall_network`) are met before slab creation.

**Applicability:**  
Observed in trajectory **R12** (success). The workflow aligns with the starting inventory (`wall_axes`, `assembled_plan`) and required output (`floor_slabs`). Intermediate outputs like `split_axes`, `wall_network`, and `room_boundaries` were confirmed as prerequisites.

**Unresolved Cases:**  
- **Untested Possibility:** Could `trace_rooms` be bypassed if `room_boundaries` are already present in the starting stock?  
- **Ruled Out:** Directly building `floor_slabs` without prior `room_boundaries` (trajectory R12 failed if this were attempted).  

**Alternative Explanations Preserved:**  
The order of `split_intersections` → `weld_endpoints` is inferred from R12, but other valid sequences (e.g., reordering independent operations like `calibrate_mosaic` or `extrude_walls`) are not excluded by this evidence.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Floor Slab Generation Workflow

**Supported Rules:**  
- To deliver `floor_slabs`, the following sequence is required:  
  1. Calibrate both drawing fragments (`calibrate_east_sheet`, `calibrate_west_sheet`).  
  2. Stitch fragments into an `assembled_plan` (`stitch_sheets`).  
  3. Extract wall axes (`extract_wall_axes`).  
  4. Trace enclosed rooms to generate `room_boundaries` (`trace_rooms`).  
  5. Build floor slabs using room boundaries (`build_floor_slabs`).  
  6. Submit via `publish` only when `floor_slabs` is in the inventory.  

**Applicability:**  
- Observed in **trajectory R13**: The attempt to `publish` failed because `floor_slabs` were missing. The inventory after `extract_wall_axes` (step 3) lacked `room_boundaries`, which is a prerequisite for `build_floor_slabs`.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out**: The `publish` step cannot succeed without `floor_slabs` (confirmed by the rejection in R13).  
- **Untested**: Whether intermediate steps like `split_intersections` or `weld_endpoints` are required for `trace_rooms` (not addressed in R13).  

**Alternative Explanations:**  
- The failure in R13 might also stem from incomplete wall network processing (e.g., missing `wall_network` or `wall_solids`), but these are not directly tied to the `floor_slabs` target.  

**Citations:**  
- Trajectory R13: Steps 1–3 confirmed calibration, stitching, and axis extraction but omitted `trace_rooms` and `build_floor_slabs`.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Wall Opening Fabrication Workflow

**Supported Rule:**  
To produce `walls_with_openings`, the following sequence is required:  
1. **Split wall axes** (`split_intersections`) to handle crossings.  
2. **Weld endpoints** (`weld_endpoints`) to form a connected wall network.  
3. **Build wall footprints** (`build_wall_footprints`) to define base geometry.  
4. **Extrude walls** (`extrude_walls`) to create full-height solids.  
5. **Resolve door positions** (`resolve_door_positions`) to map openings to model coordinates.  
6. **Cut openings** (`cut_openings`) using `wall_solids` and `door_positions`.  

**Applicability:**  
This sequence applies when starting with `assembled_plan`, `wall_axes`, and calibration metrics (`east_metric`, `west_metric`). It assumes `split_axes` and `wall_network` are prerequisites for `build_wall_footprints` and `extrude_walls`.  

**Observations from R14:**  
- All steps completed successfully, ending with `publish` after `walls_with_openings` was confirmed.  
- Intermediate outputs (`split_axes`, `wall_network`, `wall_solids`, `door_positions`) were sequentially validated.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `resolve_door_positions` could precede `extrude_walls` (e.g., using 2D axes instead of 3D solids).  
- **Ruled Out:** Reusing incomplete outputs (e.g., `wall_axes` without `split_axes`) or skipping `weld_endpoints` (which would leave disconnected segments).  

**Alternative Explanations:**  
The order of `split_intersections` → `weld_endpoints` may be specific to the input geometry. If `wall_network` could be derived differently (e.g., from `assembled_plan` directly), this sequence might be bypassed. However, this case confirms the validity of the current workflow.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Resolve Door Positions for Model Coordinates

**Supported Rule**:  
To deliver scheduled door positions in model coordinates (`door_positions`), the `resolve_door_positions` tool must be executed. This is required because the `door_positions` output is not generated by any other tool in the trajectory, and the publication failed when this output was missing from the inventory.

**Applicability**:  
- **Required Input**: The tool likely depends on prior wall or axis data (e.g., `wall_network`, `wall_axes`, or `wall_footprints`), which were successfully generated in the trajectory (steps 1–3).  
- **Timing**: `resolve_door_positions` should be executed **after** wall-related operations (e.g., `weld_endpoints`, `build_wall_footprints`) but **before** submission.  

**Observations from Trajectory R15**:  
- The `publish` action failed because `door_positions` was not in the confirmed inventory.  
- The `resolve_door_positions` tool was never called, despite its output being the task’s required deliverable.  

**Untested Possibilities**:  
- Could `resolve_door_positions` require additional inputs (e.g., `assembled_plan` or `metric_mosaic`) not present in the starting stock?  
- Might `door_positions` be derivable from `wall_footprints` or `split_axes` without explicit processing?  

**Evidence-Ruled-Out Cases**:  
- The `door_positions` output cannot be generated by tools other than `resolve_door_positions` (per the tool definitions).  
- Repeating prior steps (e.g., `split_intersections`, `weld_endpoints`) does not produce `door_positions`.  

**Alternative Explanations**:  
- The `resolve_door_positions` tool may have been omitted due to a misinterpretation of dependencies.  
- The task might require calibration steps (e.g., `calibrate_mosaic`) to align fragments before resolving door positions, but this was not tested.  

**Actionable Insight**:  
Future tasks requiring `door_positions` must explicitly call `resolve_door_positions` after ensuring prerequisite wall or axis data is available.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules:**  
- **Wall Footprints → Extrusion → Door Positioning → Opening Cut → Room Tracing → Floor Slabs → Publish**  
  The trajectory confirms that `build_wall_footprints` must precede `extrude_walls` (step 1 → 2), as wall footprints are required to generate wall solids. Door positions (`resolve_door_positions`, step 3) must be resolved *before* cutting openings (`cut_openings`, step 4), as door coordinates are needed to modify wall solids. Room boundaries (`trace_rooms`, step 5) depend on `walls_with_openings`, which are produced by step 4. Floor slabs (`build_floor_slabs`, step 6) are final and require all prior steps to complete.  

**Applicability:**  
- This sequence applies to instances where the deliverable requires *both* floor slabs and walls with openings. The starting_stock must include `wall_network` (as in this case) to enable `extrude_walls`.  

**Unresolved Cases:**  
- **Alternative Paths:** The trajectory does not test whether `trace_rooms` could be deferred until after `build_floor_slabs`, or if `stitch_sheets`/`calibrate_mosaic` (not used here) are required for other configurations.  
- **Untested Possibility:** Could `build_floor_slabs` be executed earlier if room boundaries are not strictly required for slab geometry? The evidence does not rule this out.  

**Evidence Cited:**  
- Trajectory R16 successfully used the sequence: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish`.  
- Observations confirm that repeating steps (e.g., reusing `wall_network` from starting_stock) is allowed, but missing inputs (e.g., attempting `cut_openings` without `door_positions`) would void the candidate.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Extrude Walls Before Cutting Openings**

**Supported Rule:**  
To produce `walls_with_openings`, the `extrude_walls` operation (producing `wall_solids`) must precede `cut_openings`. This is inferred from the failed submission in trajectory **R17**, where `publish` was attempted without `walls_with_openings` in the inventory. The available outputs after step 7 included `wall_footprints` but not `wall_solids` or `walls_with_openings`, indicating that `extrude_walls` and `cut_openings` were unexecuted.

**Applicability:**  
This rule applies when the target deliverable is `walls_with_openings`. The sequence `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required to generate the final output. The trajectory confirms that omitting `extrude_walls` and `cut_openings` blocks submission.

**Unresolved Cases:**  
- Whether `resolve_door_positions` (producing `door_positions`) is strictly required before `cut_openings` remains untested in this instance.  
- The evidence rules out direct generation of `walls_with_openings` from `wall_footprints` alone.  

**Alternative Explanations Preserved:**  
Other dependencies (e.g., calibration steps) might indirectly affect `cut_openings`, but the trajectory does not confirm or refute this.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Room Floor Slab Generation Workflow

**Supported Rules:**
- To deliver floor slabs for enclosed rooms, the sequence **weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs** is effective when starting with `assembled_plan`, `split_axes`, and `wall_axes` in inventory (observed in trajectory R18).
- The required output `floor_slabs` depends on prior completion of `wall_network` (from `weld_endpoints`), `wall_footprints` (from `build_wall_footprints`), and `room_boundaries` (from `trace_rooms`).

**Applicability:**
- This workflow assumes the starting inventory includes `assembled_plan`, `split_axes`, `wall_axes`, and calibrated metrics (`east_metric`, `west_metric`). These prerequisites were present in the initial stock of R18.
- The order of operations is critical: `weld_endpoints` must precede `build_wall_footprints` to ensure wall connectivity before footprint generation.

**Unresolved Cases:**
- **Untested possibility:** Could `trace_rooms` be bypassed if `room_boundaries` are already present in starting_stock? (Not addressed in R18.)
- **Evidence rules out:** Repeating `build_wall_footprints` or `weld_endpoints` after completion would void the candidate (per public rules). R18’s success relied on single-use processing without redundancy.

**Alternative Explanations:**
- The success in R18 might depend on implicit dependencies between `assembled_plan` and `split_axes` (e.g., alignment of room boundaries). Other trajectories may require `stitch_sheets` or `calibrate_mosaic` if fragments are unaligned.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Assemble Wall Network and Calibrate Mosaic for Complete Model

**Supported Rules**  
- **Wall Network Preparation**: The trajectory confirms that `stitch_sheets`, `extract_wall_axes`, `split_intersections`, and `weld_endpoints` can be executed in sequence to produce a `wall_network` (observed in R19, step 5). This suggests a valid pathway to prepare wall geometry.  
- **Calibration Dependency**: The `assembled_plan` (produced by `stitch_sheets`) requires subsequent calibration via `calibrate_mosaic` to generate `metric_mosaic`, which may be necessary for publication (though untested in this case).  

**Applicability**  
- This skill applies when the goal is to deliver a `complete_model` requiring both `floor_slabs` and `walls_with_openings`. The current trajectory lacks `floor_slabs` and `walls_with_openings`, which are critical for the deliverable.  
- The failure to publish in R19 indicates that the `wall_network` alone is insufficient; `walls_with_openings` (via `cut_openings`) and `floor_slabs` (via `build_floor_slabs`) must also be generated.  

**Unresolved Cases**  
- **Untested Possibility**: Whether `calibrate_mosaic` (on `assembled_plan`) is required before publication. The evidence does not confirm this, as R19 failed publication without it.  
- **Evidence-Ruled-Out Possibility**: The assumption that `wall_network` alone satisfies the `complete_model` requirement is invalid, as the publication was rejected.  

**Alternative Explanations**  
- The missing `floor_slabs` and `walls_with_openings` could be due to unexecuted steps (`build_floor_slabs`, `extrude_walls`, `resolve_door_positions`, `cut_openings`).  
- The `metric_mosaic` (from `calibrate_mosaic`) might be a prerequisite for publication, but this remains unverified.  

**Cited Trajectory**  
- R19: Failed publication after producing `wall_network` but lacking `floor_slabs` and `walls_with_openings`.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Wall Opening Production Sequence

**Supported Rule:**  
To produce `walls_with_openings`, the sequence `build_wall_footprints` → `extrude_walls` → `cut_openings` is required. This was confirmed in trajectory **R20**, where these steps succeeded with the starting_stock containing `wall_network` and other preprocessed outputs. The final `publish` action validated the deliverable.

**Applicability:**  
This sequence applies when `walls_with_openings` is the target, and `wall_footprints` is not already present in the inventory. The starting_stock in R20 included `wall_network` but required explicit `build_wall_footprints` to generate the necessary base geometry for extrusion and cutting.

**Unresolved Cases:**  
- **Untested Possibility:** Could `wall_network` (from `weld_endpoints`) be repurposed to bypass `build_wall_footprints`? The evidence does not rule this out, as the starting_stock in R20 included `wall_network` but the successful path still used `build_wall_footprints`.  
- **Alternative Explanations:** The need for `build_wall_footprints` might stem from dependencies in the toolchain (e.g., `extrude_walls` requiring explicit footprints). This remains unverified without testing alternate paths.

**Observations from R20:**  
- `build_wall_footprints` was required despite existing `wall_network` in starting_stock.  
- `cut_openings` succeeded only after `extrude_walls` generated `wall_solids`.  
- The submission tool `publish` was used only after `walls_with_openings` was confirmed in available_outputs.  

**Note:** A single trajectory cannot establish universal rules. This skill reflects the observed pattern but allows for alternative workflows in other instances.
</trajectory_skill>