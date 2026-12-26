<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rule**:  
To deliver door positions in model coordinates, process the assembled plan through the following sequence:  
1. **Calibrate the assembled drawing** (`calibrate_mosaic`) to establish metric alignment.  
2. **Extract wall axes** (`extract_wall_axes`) to define structural boundaries.  
3. **Split axes at intersections** (`split_intersections`) to refine geometry.  
4. **Weld endpoints into a wall network** (`weld_endpoints`) to form continuous walls.  
5. **Resolve door positions** (`resolve_door_positions`) using the finalized wall network.  

**Applicability**:  
This workflow was successful in trajectory `R01` (door-position table for FP10). The `assembled_plan` (from starting_stock) required calibration before axis extraction, and all intermediate outputs (`split_axes`, `wall_network`) were necessary prerequisites for resolving door positions.  

**Unresolved Cases**:  
- Untested: Could `calibrate_east_sheet`/`calibrate_west_sheet` replace `calibrate_mosaic` if source sheets were unaligned?  
- Evidence rules out: Skipping `split_intersections` or `weld_endpoints` (both were required for `resolve_door_positions` to succeed).  

**Observations**:  
- `calibrate_mosaic` (step 1) produced `metric_mosaic`, which was unused but confirmed as a valid operation.  
- `resolve_door_positions` (step 5) directly generated the required `door_positions` output, enabling submission via `publish`.  

**Alternative Explanations**:  
Other workflows (e.g., using `trace_rooms` or `build_wall_footprints`) were not tested in this instance.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: **Cut Openings in Wall Solids to Achieve Target Output**

**Supported Rule:**  
To deliver `walls_with_openings`, the `cut_openings` tool **must** be executed **after** `extrude_walls` (which produces `wall_solids`). This is inferred from the trajectory where `extrude_walls` was completed (step 7), but `cut_openings` was never called, leaving `walls_with_openings` absent from the inventory. The failed submission (step 8) confirms that the required output was missing.

**Applicability:**  
- **Required Dependency:** `cut_openings` depends on `wall_solids` (produced by `extrude_walls`).  
- **Ordering Constraint:** `cut_openings` must follow `extrude_walls` and precede `publish`.  

**Observations from Trajectory R02:**  
- `extrude_walls` was successfully executed (step 7), producing `wall_solids`.  
- `cut_openings` was **not** called, so `walls_with_openings` was never generated.  
- Submission failed because the required output `walls_with_openings` was missing.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Whether other steps (e.g., `build_floor_slabs`, `build_wall_footprints`) are strictly necessary for `walls_with_openings` (they may be ancillary to the overall model but not directly required for the target output).  
- **Ruled Out:** The absence of `cut_openings` definitively prevents fulfillment of the task. The trajectory confirms that `walls_with_openings` cannot be achieved without this step.  

**Alternative Explanations Preserved:**  
- The failure could theoretically stem from an error in prior steps (e.g., invalid `wall_solids`), but the trajectory shows no evidence of such issues.  
- The need for `cut_openings` is inferred from the task’s explicit requirement, not from indirect validation.  

**Actionable Insight:**  
In future tasks, prioritize `cut_openings` immediately after `extrude_walls` to ensure `walls_with_openings` is available for submission.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Room Floor Slab Construction Workflow

**Supported Rules:**  
1. **Split Axes First**  
   - `split_intersections` must precede `weld_endpoints` to process wall axes into a network.  
   - *Observation R03*: `split_axes` was required to generate `wall_network` for room boundary detection.  

2. **Wall Network → Room Boundaries**  
   - `weld_endpoints` (producing `wall_network`) is a prerequisite for `trace_rooms` (producing `room_boundaries`).  
   - *Observation R03*: `wall_network` was explicitly needed to identify enclosed rooms.  

3. **Direct Floor Slab Dependency**  
   - `build_floor_slabs` requires `room_boundaries` as input.  
   - *Observation R03*: `room_boundaries` were present in the inventory when `build_floor_slabs` was executed.  

4. **Submission Triggers**  
   - `publish` is only valid when `floor_slabs` are confirmed in the inventory.  
   - *Observation R03*: Submission occurred after `floor_slabs` were explicitly listed in `available_outputs`.  

**Unresolved Cases:**  
- **Alternative Pathways?**  
  - Untested: Could `stitch_sheets` or `calibrate_mosaic` influence this workflow?  
  - Ruled Out: No evidence that `extrude_walls` or `cut_openings` are required for floor slabs in this task.  

**Constraints:**  
- Starting stock must include `wall_axes` (as in R03).  
- Reordering `split_intersections`/`weld_endpoints` would void the candidate (per public rules).  

**Caveat:**  
This skill is provisional. A single example cannot confirm that `split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` is universally required. Alternative dependencies (e.g., using `source_sheets` directly) remain untested.  

---  
*Trajectory R03 establishes these rules but does not invalidate other potential workflows.*
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Floor-Plan Model Completion

**Supported Rule**:  
To deliver the `complete_model`, both `floor_slabs` and `walls_with_openings` must be present in the confirmed inventory before using the `publish` tool.  

**Applicability**:  
- **Required Dependency**: The trajectory shows that `walls_with_openings` were successfully generated (step 6), but `floor_slabs` were never produced. The failed `publish` attempt (step 7) confirms that incomplete inventory (missing `floor_slabs`) invalidates the deliverable.  
- **Order of Operations**: The `build_floor_slabs` tool must be executed after `cut_openings` (step 6) to ensure all prerequisites (e.g., `room_boundaries` from step 3) are available.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `build_floor_slabs` have been executed earlier (e.g., before `extrude_walls`)? The evidence does not rule this out, but the trajectory’s success depends on `room_boundaries` (produced by `trace_rooms` in step 3), which may require prior wall network processing.  
- **Evidence-Ruled-Out Case**: The absence of `floor_slabs` in the final inventory definitively prevents `publish` success. Repeating `build_floor_slabs` would void the candidate (per rules), so it must be executed once and only once.  

**Trajectory Reference**:  
- **Failed Publication**: Step 7 (`publish`) rejected due to missing `floor_slabs` (observed in `available_outputs`).  
- **Missing Operation**: `build_floor_slabs` was never called, despite being required for `complete_model`.  

**Actionable Insight**:  
Always verify the presence of `floor_slabs` and `walls_with_openings` in the inventory before final submission. Prioritize `build_floor_slabs` after `trace_rooms` and `cut_openings` to align with dependency chains.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Model Assembly Workflow

**Supported Rule**:  
To deliver `walls_with_openings`, execute **`build_wall_footprints` → `extrude_walls` → `cut_openings`** in sequence. This chain is required when starting stock includes `door_positions` (for scheduling openings) and prerequisites like `wall_network`/`split_axes` (for footprint derivation).  

**Applicability**:  
- Confirmed by trajectory **R05**, where these steps completed the target output with 3 calls (excluding submission).  
- `build_wall_footprints` depends on implicit wall network data (`wall_network` in starting_stock).  
- `cut_openings` requires `door_positions` (present in starting_stock) to locate openings.  

**Unresolved Cases**:  
- **Untested**: Whether `extrude_walls` could bypass `build_wall_footprints` if `wall_solids` were pre-existing.  
- **Ruled Out**: Reordering steps (e.g., `cut_openings` before `extrude_walls`) would fail due to missing `wall_solids` input.  

**Observations**:  
- Starting_stock already included `wall_network` and `split_axes`, enabling `build_wall_footprints`.  
- `metric_mosaic`/`assembled_plan` were unused in this path, suggesting they are optional for this target.  

**Alternative Explanations**:  
- If `door_positions` were absent, `resolve_door_positions` might precede `cut_openings`.  
- Calibration steps (`calibrate_*`) were unnecessary here, but their omission is untested.  

This rule applies to instances where wall footprints must be generated from a network and openings scheduled via pre-existing positions.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Room Floor Delivery (Instance FP10)

**Supported Rule:**  
To deliver room floor slabs (`floor_slabs`), **build_floor_slabs** must be executed **after** establishing a `wall_network` via the sequence:  
`extract_wall_axes → split_intersections → weld_endpoints → build_floor_slabs → publish`.  

**Applicability:**  
- Observed in trajectory **R06**: Steps `extract_wall_axes`, `split_intersections`, and `weld_endpoints` were completed (confirmed by `available_outputs` and `process_score` progression).  
- **Missing**: `build_floor_slabs` was never invoked, and `floor_slabs` was absent from `available_outputs` during the failed `publish` attempt.  

**Unresolved Cases:**  
- **Untested possibility**: Whether `build_floor_slabs` depends on additional prerequisites (e.g., `room_boundaries` from `trace_rooms`).  
- **Evidence rules out**: Publishing without `floor_slabs` (trajectory R06’s rejected `publish` confirms this).  

**Alternative Explanations:**  
- The `assembled_plan` and `metric_mosaic` in `starting_stock` might bypass some steps, but the failure to generate `floor_slabs` directly invalidates the deliverable.  

**Trajectory Evidence:**  
- R06: `publish` failed despite completing wall-network steps, indicating `floor_slabs` were not built.  
- `process_score` reached 0.5 (3/6 steps completed) but task success was `false`.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Door Position Calibration Dependency

**Observations from Trajectory R07**  
- The required output `door_positions` was never generated, leading to a rejected publication.  
- Available outputs included `wall_network` (from `weld_endpoints`) and `assembled_plan` (starting stock), but `resolve_door_positions` was never executed.  
- The `resolve_door_positions` tool is the **only producer** of `door_positions` (required for publication).  

**Established Rule**  
To fulfill a work order targeting `door_positions`, the `resolve_door_positions` tool **must be executed** after:  
1. `wall_network` (produced by `weld_endpoints`), and  
2. `assembled_plan` (starting stock or from `stitch_sheets`).  

**Untested Possibility vs. Ruled-Out Cases**  
- **Untested**: Whether `resolve_door_positions` requires additional inputs (e.g., `metric_mosaic` or `room_boundaries`) beyond `wall_network` and `assembled_plan`.  
- **Ruled Out**: The assumption that `door_positions` can be derived from `wall_axes` or `split_axes` alone (no tool produces `door_positions` without explicit `resolve_door_positions`).  

**Alternative Explanations**  
- The `resolve_door_positions` tool might depend on unlisted prerequisites (e.g., `door_schedules` from `source_sheets`).  
- The `publish` action was attempted prematurely, before `resolve_door_positions` was called.  

**Applicability**  
This rule applies to work orders requiring `door_positions` when `assembled_plan` and `wall_network` are confirmed in inventory.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Instance FP10-R08

**Supported Rule:**  
To produce `walls_with_openings`, the required sequence is:  
1. **`extrude_walls`** (to generate `wall_solids`)  
2. **`resolve_door_positions`** (to obtain `door_positions`)  
3. **`cut_openings`** (to finalize `walls_with_openings`).  

**Observations from Trajectory R08:**  
- The attempt to run **`build_wall_footprints`** at step 6 resulted in an irreversible failure (`candidate_voided: true`), indicating this operation is **not required** for achieving `walls_with_openings`.  
- Prior steps (e.g., `stitch_sheets`, `calibrate_mosaic`, `extract_wall_axes`, `split_intersections`, `weld_endpoints`) produced intermediate outputs like `assembled_plan`, `metric_mosaic`, `wall_network`, but none of these directly contributed to `walls_with_openings`.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** `build_wall_footprints` is **not part of the valid path** for this task (evidence: failure at step 6).  
- **Untested:** Whether `extrude_walls` and `resolve_door_positions` are prerequisites for `cut_openings` (not executed in this trajectory).  

**Alternative Explanations Preserved:**  
- The failure at `build_wall_footprints` may stem from missing dependencies (e.g., `wall_solids` or `door_positions`) rather than inherent invalidity.  
- The correct sequence may involve `extrude_walls` → `resolve_door_positions` → `cut_openings`, but this remains unverified in this case.  

**Note:** A single trajectory cannot confirm universal rules. This skill applies to this instance but requires validation across additional cases.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Floor-Plan Model Completion

**Supported Rule**:  
Building floor slabs (`build_floor_slabs`) is a required step for the `complete_model` deliverable, but it is insufficient on its own. The trajectory shows that floor slabs were produced (observed in `available_outputs` after step 6), yet publication failed, indicating additional prerequisites are unmet.

**Applicability**:  
The `complete_model` likely requires both `floor_slabs` and `walls_with_openings` (generated via `extrude_walls` → `cut_openings`). The trajectory did not execute these wall-related steps, leaving their necessity untested. However, the failure to publish after building floor slabs rules out the possibility that floor slabs alone satisfy the deliverable.

**Unresolved Cases**:  
- Whether `walls_with_openings` is a mandatory component of `complete_model` (not confirmed here).  
- Whether other outputs (e.g., `wall_network`, `door_positions`) contribute to the deliverable (no evidence of their sufficiency).  

**Observations from Trajectory R09**:  
- `floor_slabs` were produced but publication was rejected.  
- `walls_with_openings` were never generated or inspected.  
- The `publish` tool was invoked prematurely, suggesting incomplete dependency resolution.  

**Alternative Explanations**:  
- The `complete_model` might require additional calibration steps (e.g., `calibrate_mosaic`) or room-boundary validation.  
- The failure could stem from missing geometric consistency checks (e.g., unaligned `wall_network` with `assembled_plan`).  

**Preserved Uncertainty**:  
A single trajectory cannot confirm whether wall processing is strictly required or if alternative paths (e.g., skipping `extrude_walls`) might still yield acceptance.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Door Positioning First**: Resolve door positions (`resolve_door_positions`) before extruding walls to ensure openings align with model coordinates.  
   - *Observation*: Trajectory R10 executed `resolve_door_positions` (Step 1) before wall operations.  
2. **Room Boundaries Dependency**: Trace rooms (`trace_rooms`) to define room boundaries before building floor slabs.  
   - *Observation*: `trace_rooms` (Step 2) preceded `build_floor_slabs` (Step 3) in R10.  
3. **Wall Assembly Sequence**:  
   - Build wall footprints (`build_wall_footprints`) → Extrude walls (`extrude_walls`) → Cut openings (`cut_openings`).  
   - *Observation*: R10 followed this sequence (Steps 4–6) to produce `walls_with_openings`.  
4. **Submission Triggers**: Use `publish` only when `floor_slabs`, `walls_with_openings`, and `room_boundaries` are confirmed.  
   - *Observation*: R10 submitted successfully after all required artifacts were present (Step 7).  

**Applicability**  
- Requires starting_stock with `assembled_plan`, `wall_network`, and `split_axes` (as in R10).  
- Avoids recalibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or stitching sheets (`stitch_sheets`) since these were already provided.  

**Unresolved Cases**  
- *Untested Possibility*: Could `weld_endpoints` or `split_intersections` be skipped if `wall_network` is already provided?  
- *Evidence Rules Out*: Repeating `extrude_walls` or `build_wall_footprints` (single-use operations).  

**Trajectory Evidence**  
- R10 successfully completed `resolve_door_positions` → `trace_rooms` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `cut_openings` → `publish`.  
- All steps earned reward 1, confirming their necessity for `complete_model`.  

**Alternative Explanations**  
- If `wall_solids` were precomputed, `extrude_walls` might be skipped. However, R10’s trajectory shows it was required.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Floor Slab Construction Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms (`floor_slabs`), the following sequence is required:  
1. **Weld endpoints** (`weld_endpoints`) to form a connected wall network (`wall_network`).  
2. **Trace rooms** (`trace_rooms`) to identify room boundaries (`room_boundaries`).  
3. **Build floor slabs** (`build_floor_slabs`) using the resulting wall network and room boundaries.  

**Applicability:**  
- This workflow was successful in trajectory **R11**, where `floor_slabs` were produced after `wall_network` and `room_boundaries` were confirmed.  
- The starting inventory included `wall_axes` and `split_axes`, but these alone were insufficient; `weld_endpoints` and `trace_rooms` were explicitly required.  

**Unresolved Cases:**  
- **Untested possibilities:** Whether `extrude_walls` or `cut_openings` could be omitted or reordered (not tested here).  
- **Alternative explanations:** The `wall_network` might implicitly depend on prior steps like `extract_wall_axes` or `split_intersections`, but these were already present in the starting stock.  

**Evidence Rules Out:**  
- Direct construction of `floor_slabs` without first resolving `wall_network` and `room_boundaries`.  

**Trajectory Reference:**  
- R11: `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish` (task success).
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Wall Opening Preparation Workflow

**Supported Rule:**  
To deliver *walls_with_openings*, the sequence **build_wall_footprints → extrude_walls → cut_openings** is required. This chain ensures wall geometry is defined (via footprints), extended to full height (via extrusion), and then openings are cut based on pre-registered door positions.

**Applicability:**  
- **Observed Conditions (Trajectory R12):**  
  - Starting stock included `door_positions` and `wall_network`, but not `wall_footprints` or `wall_solids`.  
  - `build_wall_footprints` created wall footprints, which were extruded into `wall_solids`.  
  - `cut_openings` used `wall_solids` and `door_positions` to produce `walls_with_openings`.  
  - Submission via `publish` succeeded only after `walls_with_openings` was confirmed.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `weld_endpoints` or `split_intersections` could be omitted if wall networks are already topologically complete (not required here).  
- **Ruled Out:**  
  - Calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`) were unnecessary, as `metric_mosaic` and `assembled_plan` were already in starting_stock.  
  - `trace_rooms` and `stitch_sheets` were irrelevant to the wall-opening workflow, as room boundaries and sheet registration were not prerequisites for `walls_with_openings`.  

**Alternative Explanations Preserved:**  
- The success of `build_wall_footprints` might depend on unobserved preprocessing (e.g., `weld_endpoints`).  
- `extrude_walls` could theoretically use alternative inputs (e.g., `wall_axes` instead of `wall_footprints`), but this was not tested.  

**Trajectory Evidence:**  
- R12 confirmed the workflow `build_wall_footprints → extrude_walls → cut_openings` achieved the target.  
- No evidence supports reordering these steps or substituting tools.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: Resolve Door Positions for Target Output

**Supported Rule**:  
To deliver *door_positions* (the required output for this task), the `resolve_door_positions` tool **must be executed**. This is the only operation that directly produces the target artifact.  

**Applicability**:  
- Observed in trajectory **R13**: The task failed because `resolve_door_positions` was never called. The final attempt to `publish` was rejected, confirming that *door_positions* was missing from the inventory.  
- The `resolve_door_positions` tool depends on prior processing (e.g., `wall_solids` from `extrude_walls` or `wall_network` from `weld_endpoints`), but no such dependency was explicitly blocked in this case.  

**Unresolved Cases**:  
- The trajectory does not confirm whether `resolve_door_positions` would succeed if called. Alternative explanations (e.g., missing inputs like `door_opening_data` or `model_coordinates`) are not ruled out by the evidence.  
- The failure to publish does not prove `resolve_door_positions` is invalid; it only confirms the output was not generated.  

**Action**:  
In future tasks, prioritize invoking `resolve_door_positions` **before** attempting to publish, ensuring all prerequisites (e.g., `wall_solids`, `room_boundaries`) are present in the inventory.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Trace Rooms First**: `trace_rooms` must precede floor slab construction (`build_floor_slabs`) to define room boundaries. Observed in trajectory R14, where `room_boundaries` were generated before `floor_slabs`.  
2. **Wall Workflow Sequence**:  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` is required to produce `walls_with_openings`. Confirmed in R14: `wall_footprints` → `wall_solids` → `walls_with_openings` were sequentially generated.  
3. **Publication Dependency**: `publish` requires `floor_slabs` and `walls_with_openings` in inventory. R14 succeeded after both were confirmed.  

**Applicability**  
- Starting stock must include `assembled_plan`, `door_positions`, and `wall_network` (as in R14).  
- Avoid redundant steps like `calibrate_east_sheet`/`calibrate_west_sheet` if `metric_mosaic` is already present.  

**Unresolved Cases**  
- **Untested Possibility**: Could `split_intersections` or `weld_endpoints` be omitted if `wall_network` is pre-existing? Not ruled out here.  
- **Alternative Paths**: Reordering `trace_rooms` after `extrude_walls` might work if room boundaries depend on wall geometry, but this was untested in R14.  

**Citations**  
- Trajectory R14: Steps 1–6 confirmed dependencies.  
- Observations: `room_boundaries` enabled `floor_slabs`; `walls_with_openings` were required for `publish`.  

**Note**: This skill applies to instances with pre-assembled plans and door positions. Other configurations may require calibration or intersection-splitting steps.
</trajectory_skill>

<trajectory_skill id="R15">


### Skill: Floor Slab Generation for Enclosed Rooms

**Supported Rule**:  
To deliver `floor_slabs` for enclosed rooms, **`trace_rooms`** must first identify `room_boundaries`, which are required as input for **`build_floor_slabs`**. The trajectory confirms this dependency:  
- `trace_rooms` (step 1) produced `room_boundaries`, enabling subsequent slab generation.  
- `build_floor_slabs` was never executed, leading to missing `floor_slabs` in the inventory when `publish` was called (step 4).  

**Applicability**:  
This rule applies when the target is `floor_slabs` and `room_boundaries` are present. The trajectory shows that even with `wall_solids` and other artifacts, publication fails without `floor_slabs`.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `build_floor_slabs` require additional inputs (e.g., `wall_footprints` or `wall_network`)? The evidence does not confirm this, as the trajectory includes these but fails to generate slabs.  
- **Evidence-Ruled-Out**: The steps `build_wall_footprints` (step 2) and `extrude_walls` (step 3) are unnecessary for `floor_slabs` generation, as their outputs (`wall_footprints`, `wall_solids`) were not used in the final deliverable.  

**Trajectory ID**: R15  
**Observation**: `publish` failed due to missing `floor_slabs`, despite `room_boundaries` being available.  

**Alternative Explanation**: The task might require `floor_slabs` to depend on `wall_network` or `room_boundaries` in combination with other untested dependencies, but the evidence does not confirm this.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Extrude Walls Before Cutting Openings**

**Supported Rules & Observations:**  
- **Required Dependency Chain**: To produce `walls_with_openings`, the trajectory must include `extrude_walls` (to generate `wall_solids`) followed by `cut_openings`. This is inferred from the failed submission in **R16**, where `walls_with_openings` was absent despite completing `build_wall_footprints` and other steps.  
- **Critical Missing Steps**: The trajectory omitted `extrude_walls` and `cut_openings` entirely, leading to the rejection of the publication attempt. The presence of `wall_footprints` alone (from step 7) is insufficient for the target deliverable.  
- **Irrelevant Steps**: `build_floor_slabs` (step 6) and `trace_rooms` (step 5) were executed but do not contribute to `walls_with_openings`. Their inclusion does not invalidate the dependency chain but may reflect over-optimization.  

**Unresolved Cases**:  
- Whether `extrude_walls` can be skipped if `wall_solids` are already present in `starting_stock` (not the case here).  
- Whether alternative paths (e.g., reusing `assembled_plan` directly) could bypass `wall_footprints` and `extrude_walls` (not tested here).  

**Applicability**:  
This rule applies to work orders targeting `walls_with_openings` when `wall_solids` are not pre-existing. The evidence in **R16** explicitly rules out skipping `extrude_walls` and `cut_openings`.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Wall Opening Integration for Floor-Plan Completion

**Supported Rule**:  
To deliver a `complete_model` requiring *room floors and walls with scheduled door openings*, the `cut_openings` operation **must** be executed **after** `resolve_door_positions` and `extrude_walls`. This produces `walls_with_openings`, a required artifact for publication.  

**Applicability**:  
- Observed in trajectory **R17**: The sequence `resolve_door_positions` (step 3) → `extrude_walls` (step 7) → `cut_openings` (unexecuted) was incomplete. The attempt to publish (step 8) failed, as `walls_with_openings` were not in the inventory.  
- The `publish` tool requires all artifacts listed in `required_output` (`complete_model`), which depends on `floor_slabs` (built in step 5), `walls_with_openings` (missing), and `door_positions` (present).  

**Unresolved Cases**:  
- **Untested possibility**: Could `cut_openings` be omitted if `door_positions` are redundant? (Evidence does not confirm this.)  
- **Evidence rules out**: Publishing without `walls_with_openings` (trajectory R17’s failure confirms this dependency).  

**Alternative Explanations**:  
- The `wall_solids` produced by `extrude_walls` (step 7) might be mistaken for sufficient wall data, but the task explicitly requires *door openings* in walls, necessitating `cut_openings`.  

**Actionable Insight**:  
Always execute `cut_openings` after `resolve_door_positions` and `extrude_walls` to satisfy `complete_model` publication requirements.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Wall Opening Fabrication Workflow

**Supported Rule:**  
To deliver walls with scheduled openings, **build_wall_footprints** → **extrude_walls** → **resolve_door_positions** → **cut_openings** is a valid sequence. This path was confirmed in trajectory **R18**, where the required output `walls_with_openings` was achieved after these steps, enabling successful publication.

**Applicability:**  
- **Starting Stock Requirements:** If `wall_network`, `wall_axes`, and `assembled_plan` are pre-existing (as in R18), **build_wall_footprints** can be executed directly without prior calibration or room tracing.  
- **Dependency Order:** `extrude_walls` must precede `resolve_door_positions` (as in R18), since door coordinates require solid wall geometry.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `calibrate_east_sheet`/`calibrate_west_sheet` be skipped if `metric_mosaic` is already in starting_stock? The evidence does not rule this out, but it was unnecessary in R18.  
- **Alternative Paths:** The trajectory does not confirm whether `split_intersections` or `trace_rooms` are required for `build_wall_footprints` (they were not used in R18).  

**Observations from R18:**  
- `walls_with_openings` was produced after `cut_openings`, which consumed 1 work unit and 1 call.  
- Publication succeeded only after all required artifacts (including `door_positions`) were confirmed in `available_outputs`.  

**Note:** A single trajectory does not establish universal dependencies. For example, `resolve_door_positions` might be optional if no openings are scheduled, but this case assumes openings were required.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Sequential Processing for Structural Elements**  
   - *Observations*: Trajectory R19 successfully completed `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` to generate foundational elements (`floor_slabs`, `wall_solids`).  
   - *Applicability*: These steps are required to establish the base geometry before adding openings or calibrations.  
   - *Evidence*: All intermediate outputs (`floor_slabs`, `wall_solids`) were confirmed in `available_outputs` before `cut_openings` and `publish`.  

2. **Door Openings Require Position Resolution**  
   - *Observations*: `resolve_door_positions` (producing `door_positions`) was executed before `cut_openings` (producing `walls_with_openings`).  
   - *Applicability*: Door positions must be resolved in model coordinates prior to modifying wall solids.  
   - *Evidence*: The trajectory’s process_score incremented after `resolve_door_positions`, indicating it was a required step for the deliverable.  

3. **Publication Depends on Full Inventory**  
   - *Observations*: `publish` succeeded only after all required artifacts (`floor_slabs`, `walls_with_openings`, etc.) were in `available_outputs`.  
   - *Applicability*: Submission requires the complete set of outputs listed in the work order’s `required_output` (`complete_model`).  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**: Whether `calibrate_east_sheet`/`calibrate_west_sheet` could be omitted if `metric_mosaic` (already in starting_stock) suffices for calibration.  
- **Ruled Out**: Repeating prior operations (e.g., re-running `extrude_walls`) would void the candidate, as confirmed by the "single-use processing" rule in the context.  

**Alternative Explanations**  
- The order of `build_wall_footprints` and `extrude_walls` might be flexible if wall footprints are implicitly derived from `wall_network` (in starting_stock). However, the trajectory explicitly executed both, suggesting explicit generation is required.  

**Cited Trajectory**  
- R19: Steps 1–6 confirm the sequence and dependencies for delivering `complete_model`.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rule:**  
When starting_stock includes `assembled_plan`, `door_positions`, `room_boundaries`, `wall_network`, and `split_axes`, the required steps to deliver `complete_model` are:  
1. **Build floor slabs** (requires `room_boundaries` from starting_stock).  
2. **Construct wall footprints** (requires `wall_network` from starting_stock).  
3. **Extrude walls** (requires `wall_footprints` and `split_axes` from prior steps).  
4. **Cut openings** (requires `wall_solids` from extrusion and `door_positions` from starting_stock).  
5. **Publish** only when `floor_slabs`, `walls_with_openings`, and all starting_stock artifacts are confirmed in inventory.  

**Applicability:**  
This sequence succeeded in trajectory **R20** with a `task_success` outcome. The steps align with dependencies:  
- `build_floor_slabs` and `build_wall_footprints` reuse starting_stock prerequisites.  
- `extrude_walls` depends on `wall_footprints` (produced in step 2) and `split_axes` (from starting_stock).  
- `cut_openings` requires `wall_solids` (produced in step 3) and `door_positions` (from starting_stock).  

**Unresolved Cases:**  
- No evidence confirms whether reordering steps (e.g., `extrude_walls` before `build_wall_footprints`) would fail or succeed.  
- The role of `metric_mosaic` and `source_sheets` in starting_stock remains untested; they may be redundant or required for alternate validation paths.  

**Observations from R20:**  
- `publish` was valid only after all required outputs (`floor_slabs`, `walls_with_openings`) were in inventory.  
- Repeating prior steps (e.g., re-running `build_floor_slabs`) would void the candidate, as confirmed by the irreversible failure rule.  

**Alternative Explanations Preserved:**  
- The success might depend on unobserved interactions between `assembled_plan` and `metric_mosaic` in starting_stock.  
- `split_axes` and `wall_axes` in starting_stock may have been preprocessed by prior, unrecorded operations.
</trajectory_skill>