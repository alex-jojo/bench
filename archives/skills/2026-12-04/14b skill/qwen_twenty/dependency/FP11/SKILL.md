<trajectory_skill id="R01">


### Provisional Skill: Room Floor Slab Workflow

**Supported Rules**  
1. **Calibration and Assembly**: To prepare for floor slab generation, calibrate both drawing fragments (`calibrate_west_sheet`, `calibrate_east_sheet`) and stitch them into a unified plan (`stitch_sheets`). This creates the `assembled_plan` required for subsequent operations.  
2. **Wall Network Construction**: Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to form a coherent `wall_network`. This is necessary for defining room boundaries.  
3. **Room Boundaries and Slabs**: Use `trace_rooms` on the `assembled_plan` and `wall_network` to identify room boundaries (`room_boundaries`). Then, generate `floor_slabs` using `build_floor_slabs`, which depends on `room_boundaries` and `wall_network`.  

**Applicability**  
- This sequence was successful in trajectory **R01** (instance `FP11`), where `floor_slabs` were delivered via the above steps.  
- The `publish` tool was used only after confirming `floor_slabs` and all prerequisites were in the inventory.  

**Unresolved Cases**  
- **Alternative Orders**: The evidence does not rule out reordering independent steps (e.g., `split_intersections` before `weld_endpoints`).  
- **Missing Dependencies**: If `assembled_plan` or `wall_network` were missing, this workflow would fail. No evidence confirms robustness to such gaps.  
- **Untested Variants**: Whether `calibrate_east_sheet` is required if `east_metric` is already in `starting_stock` (as in R01) remains untested.  

**Observations from R01**  
- `calibrate_west_sheet` and `stitch_sheets` were critical for creating the `assembled_plan`.  
- `trace_rooms` relied on both `assembled_plan` and `wall_network`, which required prior axis processing.  
- `build_floor_slabs` was called only after `room_boundaries` existed.  

**Note**: A single trajectory cannot confirm universal rules. This skill reflects the tested path in R01 but preserves alternatives not explicitly validated here.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Build Floor Slabs After Wall Processing

**Supported Rules & Observations:**  
- **Required Output:** The `complete_model` deliverable requires both `floor_slabs` and `walls_with_openings`. In trajectory **R02**, `walls_with_openings` was achieved (via `cut_openings`), but `floor_slabs` were never generated, leading to `publish` rejection.  
- **Processing Order:** The steps `weld_endpoints` → `trace_rooms` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` were valid and contributed to intermediate outputs. However, **`build_floor_slabs` was unexecuted**, leaving the deliverable incomplete.  
- **Inventory Constraints:** Starting stock included `assembled_plan`, `split_axes`, and `wall_axes`, but **no prebuilt `floor_slabs`**. The trajectory’s failure suggests `floor_slabs` must be explicitly generated via `build_floor_slabs` before `publish`.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Whether `floor_slabs` could be inferred from `room_boundaries` or `wall_footprints` (not confirmed here).  
- **Ruled Out:** The deliverable cannot be completed without `floor_slabs` (as evidenced by R02’s failed `publish`).  

**Alternative Explanations:**  
- The `starting_stock` might have implicitly included `floor_slabs` (though not listed).  
- The `publish` tool might have accepted partial outputs, but the feedback explicitly rejected it, confirming the need for `floor_slabs`.  

**Actionable Insight:**  
Always execute `build_floor_slabs` after wall-related processing (e.g., `extrude_walls`) to ensure completeness before submission. This trajectory’s failure highlights that a single example cannot confirm universal rules (e.g., whether `floor_slabs` are always required).
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rules**  
To deliver `door_positions`, the following sequence is required:  
1. Calibrate the east sheet (`calibrate_east_sheet`) to produce `east_metric`.  
2. Stitch sheets (`stitch_sheets`) to assemble `assembled_plan` (requires `source_sheets`, `east_metric`, and `west_metric` from starting stock).  
3. Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to form a `wall_network`.  
4. Trace rooms (`trace_rooms`) to define `room_boundaries`.  
5. Resolve door positions (`resolve_door_positions`) using the processed plan.  

**Applicability**  
This workflow applies when `door_positions` is the target, and the starting inventory includes `source_sheets` and `west_metric`. All intermediate outputs (`assembled_plan`, `wall_network`, `room_boundaries`) are prerequisites for `resolve_door_positions`.  

**Unresolved Cases**  
- **Untested Possibility**: Could `trace_rooms` be skipped if room boundaries are not explicitly required? (Not ruled out; this trajectory includes it but does not confirm its necessity.)  
- **Ruled Out**: Reusing unprocessed outputs (e.g., skipping `split_intersections` or `weld_endpoints`) would fail, as evidenced by the successful execution of all steps in this trajectory.  

**Cited Trajectory**  
- **R03**: Confirmed that all steps from `calibrate_east_sheet` to `resolve_door_positions` are required for `door_positions` delivery.  

**Alternative Explanations**  
- The order of `split_intersections` and `weld_endpoints` might be flexible, but both are required.  
- `stitch_sheets` may depend on both `east_metric` and `west_metric` being present in the inventory.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: **Extrude Walls and Cut Openings for Final Output**

**Supported Rules**  
- To produce `walls_with_openings`, the required sequence is:  
  `extrude_walls` (to generate `wall_solids`) → `resolve_door_positions` (to locate openings) → `cut_openings` (to produce `walls_with_openings`).  
- Intermediate steps like `split_intersections`, `weld_endpoints`, and `trace_rooms` are preparatory but not sufficient for submission.  

**Applicability**  
- Observed in trajectory **R04**: The attempt to publish failed because `walls_with_openings` was not in the inventory. The steps `extrude_walls` and `cut_openings` were never executed, despite `resolve_door_positions` being completed.  
- The starting stock included `wall_axes`, but extrusion and cutting were missing, confirming these steps are required for the target output.  

**Unresolved Cases**  
- **Untested possibility**: Could `extrude_walls` be skipped if `wall_solids` are already present in starting_stock? (Not confirmed here.)  
- **Evidence rules out**: Relying solely on `door_positions` or `wall_network` for submission, as these do not directly produce `walls_with_openings`.  

**Alternative Explanations**  
- If `extrude_walls` were already completed in starting_stock, `cut_openings` might suffice. However, the trajectory’s failure implies this was not the case.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Opening Workflow

**Supported Rule**:  
To deliver `walls_with_openings`, **build_wall_footprints** → **extrude_walls** → **resolve_door_positions** → **cut_openings** is a valid sequence. This workflow confirms that wall footprints must be generated, extruded into solids, door positions resolved, and then openings cut.  

**Applicability**:  
- **Starting Stock**: Requires `assembled_plan` and `wall_network` (present in FP11-R05).  
- **Dependencies**: `extrude_walls` depends on `wall_footprints`; `cut_openings` depends on `wall_solids` and `door_positions`.  

**Unresolved Cases**:  
- Untested: Whether `resolve_door_positions` could be reordered with `extrude_walls` (e.g., resolving positions before extrusion).  
- Evidence rules out: Using `cut_openings` without prior `wall_solids` (trajectory R05 failed if this were attempted).  

**Cited Trajectory**: FP11-R05 (successful outcome).  

**Alternative Explanations**:  
Other sequences (e.g., using `stitch_sheets` or `trace_rooms` first) might be valid but were not tested in this instance.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Door Position Calibration Workflow

**Supported Rule:**  
To deliver door positions in model coordinates (`door_positions`), the `resolve_door_positions` tool must be executed **after** wall geometry is fully defined. This requires completing the wall processing pipeline:  
1. `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `extrude_walls` → `cut_openings`  
2. Then execute `resolve_door_positions` to locate openings in model coordinates.  

**Applicability:**  
Observed in trajectory **R06**:  
- `extract_wall_axes` was completed (step 3), but `resolve_door_positions` was never executed.  
- Attempted `publish` failed because `door_positions` was missing from inventory.  

**Unresolved Cases:**  
- Whether `resolve_door_positions` depends on `cut_openings` output or if `extrude_walls` alone suffices (not tested in this trajectory).  
- Whether `split_intersections` and `weld_endpoints` are strictly required for door position resolution (not confirmed here).  

**Alternative Explanations:**  
- The failure in R06 might have been avoided if `resolve_door_positions` was executed immediately after `extract_wall_axes`, though this contradicts the tool's dependency on fully realized wall geometry.  
- The evidence rules out that `extract_wall_axes` alone generates `door_positions` (as observed in R06's failed submission).
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Floor Slab Generation Workflow

**Supported Rules:**
- To generate `floor_slabs`, **`trace_rooms`** must first produce `room_boundaries` (untested in this case).
- **`stitch_sheets`** and **`extract_wall_axes`** are prerequisites for room boundary identification but do not directly enable slab creation.
- **`publish`** requires `floor_slabs` in the inventory, which was absent in this case.

**Applicability:**
- This trajectory confirms that calibrating fragments (`calibrate_east_sheet`, `stitch_sheets`) and extracting axes (`extract_wall_axes`) are early steps but insufficient for final delivery. 
- The failure at `publish` (trajectory R07) establishes that `floor_slabs` must be explicitly generated via **`build_floor_slabs`** after room boundaries are defined.

**Unresolved Cases:**
- Whether `trace_rooms` depends on `split_intersections` or `weld_endpoints` (not tested here).
- If `room_boundaries` can be derived from `wall_axes` alone (trajectory R07 did not test this).

**Observations:**
- Trajectory R07: `publish` failed due to missing `floor_slabs`, despite having `assembled_plan`, `wall_axes`, and `source_sheets`.
- The starting_stock included `west_metric` but not `room_boundaries`, which may have been required for `build_floor_slabs`.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: **Extrude Walls and Cut Openings for Final Output**

**Supported Rules:**  
- To produce `walls_with_openings`, the required steps are:  
  1. **`extrude_walls`** (to generate `wall_solids`)  
  2. **`resolve_door_positions`** (to locate openings in model coordinates, producing `door_positions`)  
  3. **`cut_openings`** (to cut openings in `wall_solids`, producing `walls_with_openings`).  

**Applicability:**  
- This sequence is inferred from the failure of `build_wall_footprints` (step 7 in trajectory R08), which voided the candidate. The tool `build_wall_footprints` produces `wall_footprints`, but this output is not part of the required path to `walls_with_openings`. The correct path instead relies on `extrude_walls` and `cut_openings`, which are untested in this trajectory but logically required based on the tool definitions.  

**Unresolved Cases:**  
- The exact order of `resolve_door_positions` and `cut_openings` (whether `resolve_door_positions` is strictly required before `cut_openings`) is untested here.  
- Alternative paths (e.g., using `wall_footprints` as input for `extrude_walls`) are not ruled out but also untested.  

**Observations from R08:**  
- The failure at step 7 (voided candidate) confirms that `build_wall_footprints` is not a valid step toward `walls_with_openings`.  
- The inventory at step 6 included `wall_network`, which is a prerequisite for `extrude_walls` (as `extrude_walls` likely requires wall geometry derived from `wall_network`).  

**Untested Possibility:**  
- Using `extrude_walls` on `wall_network` to generate `wall_solids`, followed by `cut_openings` to produce `walls_with_openings`, is the most plausible untested path.  

**Note:** A single trajectory cannot confirm or refute alternative sequences (e.g., whether `resolve_door_positions` is optional).
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: **Ensure Wall Solids with Openings Are Generated Before Submission**

**Supported Rules and Observations:**
- **Required Output:** The `complete_model` necessitates both `floor_slabs` and `walls_with_openings`.  
- **Observed Failure:** In trajectory **R09**, the `publish` action failed because `walls_with_openings` was missing from the inventory.  
- **Critical Missing Step:** The `cut_openings` tool (which produces `walls_with_openings`) was never executed. This tool requires `wall_solids` as input, which are generated by `extrude_walls`.  
- **Inventory Analysis:** The starting_stock included `wall_axes`, but `extrude_walls` (to produce `wall_solids`) was not performed. Without `wall_solids`, `cut_openings` could not be applied.  

**Applicability:**  
- **Mandatory Sequence:** To deliver `complete_model`, the workflow must include:  
  1. `extrude_walls` (to generate `wall_solids`) →  
  2. `cut_openings` (to generate `walls_with_openings`) →  
  3. `publish` (only after `floor_slabs` and `walls_with_openings` are confirmed).  
- **Alternative Explanations:** Unconfirmed whether `extrude_walls` was skipped due to a rule misunderstanding or resource constraints (e.g., work units).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** The trajectory confirms that `extrude_walls` and `cut_openings` are required for `walls_with_openings`.  
- **Untested:** Whether `extrude_walls` could be bypassed if `wall_solids` were already present in starting_stock (not the case here).  

**Trajectory Reference:**  
- **R09** failed at step 6 (`publish`) due to missing `walls_with_openings`.  
- **Key Observation:** `wall_solids` were never generated, blocking `cut_openings`.  

**Actionable Insight:** Always verify that `extrude_walls` and `cut_openings` are executed in sequence to ensure wall openings are included in the final deliverable.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Model Assembly Workflow

**Supported Rules**  
1. **Sequential Processing for Wall Components**:  
   - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` is a valid sequence to prepare walls with openings.  
   - *Observation*: Trajectory R10 successfully used this chain to generate `walls_with_openings` (step 4), which was required for `publish`.  

2. **Dependency on Starting Stock**:  
   - Pre-existing `assembled_plan`, `wall_network`, and `split_axes` (from starting_stock) enabled direct use of `build_wall_footprints` without prior calibration or stitching.  
   - *Observation*: No need to call `stitch_sheets` or `calibrate_*` tools in this case, as fragments were already registered.  

3. **Publication Requirement**:  
   - `publish` succeeds only when `walls_with_openings` and `floor_slabs` (from starting_stock) are present.  
   - *Observation*: R10’s final step confirmed this condition was met.  

**Untested Possibilities**  
- Whether `extrude_walls` could be skipped if `wall_footprints` were already solidified (e.g., via alternative calibration).  
- If `resolve_door_positions` could be reordered before `extrude_walls` (not tested here).  

**Evidence-Ruled-Out Cases**  
- Repeating `build_wall_footprints` or `extrude_walls` would void the candidate (per common_instructions).  
- Publishing without `walls_with_openings` is invalid (R10’s success depended on this output).  

**Alternative Explanations**  
- The starting_stock’s inclusion of `room_boundaries` and `wall_network` might have bypassed steps like `trace_rooms` or `weld_endpoints`, but this remains unverified.  

**Trajectory Reference**  
- R10: Steps 1–4 confirm the workflow; outcome `task_success` validates the rule chain.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Floor Slab Workflow

**Supported Rule**:  
To deliver *floor_slabs* for enclosed rooms, **trace_rooms** must be executed after **weld_endpoints** to generate *room_boundaries*, which are required by **build_floor_slabs**.  

**Applicability**:  
- Observed in trajectory *R11*: The steps `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` were valid but incomplete. The failure occurred when `resolve_door_positions` was called prematurely, likely due to missing dependencies (e.g., `wall_solids` from `extrude_walls`).  
- The required output *floor_slabs* depends on *room_boundaries*, which requires `trace_rooms` (not executed in *R11*).  

**Unresolved Cases**:  
- **Untested possibility**: Could `resolve_door_positions` succeed if preceded by `extrude_walls` → `cut_openings`? Not confirmed here.  
- **Evidence rules out**: `resolve_door_positions` is unnecessary for *floor_slabs* (task failure in *R11* indicates it is not part of the minimal path).  

**Alternative Explanations**:  
- If the deliverable were *walls_with_openings*, `extrude_walls` → `resolve_door_positions` → `cut_openings` might be required. However, this is not the case here.  

**Cited Trajectory**:  
- *R11* (failed attempt): Steps 1–4 established valid preprocessing, but step 5 failed due to missing dependencies for `resolve_door_positions`.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rules**  
In this instance (trajectory R12), resolving door positions required a sequence of geometric preprocessing steps:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to handle planar crossings.  
3. **Weld endpoints** (`weld_endpoints`) to form continuous wall networks.  
4. **Trace rooms** (`trace_rooms`) to identify enclosed spaces.  
5. **Resolve door positions** (`resolve_door_positions`) to map openings to model coordinates.  

**Applicability**  
This workflow succeeded when starting with `assembled_plan`, `east_metric`, and `west_metric` (as in the initial `starting_stock`). These prerequisites suggest that calibration (`calibrate_east_sheet`, `calibrate_west_sheet`, `stitch_sheets`) and plan assembly must precede wall-axis extraction.  

**Unresolved Cases**  
- **Untested possibilities**: Could `resolve_door_positions` bypass steps like `trace_rooms` if room boundaries are irrelevant to door placement? The evidence does not confirm or rule this out.  
- **Alternative paths**: Might `split_intersections` or `weld_endpoints` be reordered or omitted if the wall network is already topologically complete? This instance does not test such scenarios.  

**Constraints**  
- Reusing `assembled_plan` and metrics from `starting_stock` was critical. Repeating processing steps (e.g., re-running `extract_wall_axes`) would void the candidate, per the rules.  
- The success of this sequence does not establish it as the *only* valid path for door-positioning tasks.  

**Cited Observations**  
- Trajectory R12 steps 1–5 confirmed the sequence’s validity for this instance.  
- The final `publish` action (step 6) validated that `door_positions` met the deliverable requirements.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Floor Slab Generation for Enclosed Rooms

**Supported Rule:**  
When the target is to deliver floor slabs for enclosed rooms (e.g., `floor_slabs`), **weld_endpoints** must first be applied to form a wall network, followed by **trace_rooms** to identify room boundaries. Once room boundaries are confirmed, **build_floor_slabs** can be executed to produce the required output. This sequence is supported by trajectory **R13**, where these steps succeeded with the following observations:  
- `wall_network` was generated after `weld_endpoints` (step 1).  
- `room_boundaries` were produced by `trace_rooms` (step 2).  
- `floor_slabs` were built directly from `room_boundaries` (step 3).  

**Applicability:**  
This rule applies when the starting inventory includes `wall_axes`, `split_axes`, and `assembled_plan` (as in R13). It assumes wall network topology and room boundaries are prerequisites for floor slab generation.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `extrude_walls` or `cut_openings` be required if wall solids or openings are explicitly needed for slab alignment? (Not tested in R13.)  
- **Evidence-Ruled-Out:** The need for `calibrate_mosaic` or `stitch_sheets` is excluded here, as the starting inventory already included `assembled_plan` and calibration metrics (`east_metric`, `west_metric`).  

**Preserved Alternatives:**  
Other workflows (e.g., using `build_wall_footprints` instead of `weld_endpoints`) are not invalidated but remain untested in this instance.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Floor-Plan Model Assembly Sequence

**Established Rules from Observations (Trajectory R14):**  
1. **Room Boundaries First**: `trace_rooms` must precede floor slab and wall footprint construction to define spatial boundaries.  
2. **Sequential Wall Development**:  
   - `build_wall_footprints` → `extrude_walls` (to generate `wall_solids`) → `resolve_door_positions` → `cut_openings` (requires `wall_solids`).  
3. **Final Assembly**: All intermediate outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`) must be confirmed before `publish`.  

**Untested Possibilities**:  
- Reordering `split_intersections` or `weld_endpoints` (not used here) might achieve equivalent results via alternative wall-network configurations.  
- `calibrate_mosaic` or `stitch_sheets` (unused in this trajectory) could potentially replace `assembled_plan` if fragments required calibration.  

**Ruled-Out Cases**:  
- Cutting openings (`cut_openings`) before extruding walls (`extrude_walls`) is invalid, as `wall_solids` (output of `extrude_walls`) is a required input for `cut_openings`.  
- Direct submission without `room_boundaries` or `walls_with_openings` is invalid (observed failure in other episodes).  

**Limitations**:  
This sequence applies to the given starting stock (`assembled_plan`, `split_axes`, etc.). Other instances with uncalibrated fragments or missing `wall_network` may require `stitch_sheets`, `calibrate_east_sheet`, or `weld_endpoints` first.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Door Position Calibration Workflow

**Supported Rules:**
- **resolve_door_positions** is required to generate `door_positions` for the target deliverable. The failed publication in trajectory **R15** confirms that `door_positions` was absent from the inventory when `publish` was called, indicating this step was omitted.
- **split_intersections**, **weld_endpoints**, and **trace_rooms** are not strictly necessary for `door_positions` but may be part of a broader workflow for room boundary or wall network analysis. Their execution in R15 did not prevent publication failure, suggesting they are independent of the door-position calibration path.

**Applicability:**
- This rule applies when the target deliverable explicitly requires `door_positions`. The evidence from R15 establishes that **resolve_door_positions** must be executed to fulfill this requirement. No other steps in the trajectory (e.g., `extrude_walls`, `cut_openings`) were tested in this instance, so their role in enabling `resolve_door_positions` remains unconfirmed.

**Unresolved Cases:**
- **Untested possibility:** Whether `resolve_door_positions` depends on `wall_solids` (produced by `extrude_walls`) or other unexecuted tools. The trajectory does not confirm if `wall_solids` or `cut_openings` are prerequisites for `resolve_door_positions`.
- **Evidence rules out:** The assumption that `door_positions` can be generated without explicitly calling `resolve_door_positions`. The failed publication in R15 directly demonstrates this, as no other tool produces `door_positions`.

**Alternative Explanations Preserved:**
- The `wall_axes` in starting_stock might suffice for `resolve_door_positions` without requiring `wall_solids` or `extrude_walls`. This remains untested in the provided trajectory.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Wall Opening Workflow**

**Supported Rule:**  
To deliver *walls_with_openings*, execute the sequence:  
1. **`build_wall_footprints`** (requires `wall_network` from starting_stock)  
2. **`extrude_walls`** (requires `wall_footprints` and `wall_axes`/`split_axes` from starting_stock)  
3. **`resolve_door_positions`** (requires `assembled_plan` and `room_boundaries` from starting_stock)  
4. **`cut_openings`** (requires `wall_solids` and `door_positions`).  

**Applicability:**  
This sequence succeeded in trajectory **R16** with starting_stock containing `wall_network`, `split_axes`, and `assembled_plan`. The required output `walls_with_openings` was achieved without recalibrating fragments or reprocessing earlier steps.  

**Unresolved Cases:**  
- Untested: Could `resolve_door_positions` precede `extrude_walls` if door data is precomputed?  
- Evidence rules out: No need for `stitch_sheets` or `calibrate_*` tools here (starting_stock already included calibrated metrics).  

**Alternative Explanations:**  
The success may depend on `wall_network` and `assembled_plan` being preprocessed. Reordering steps (e.g., `resolve_door_positions` earlier) is untested but not explicitly ruled out.  

**Cited Trajectory:** R16 (task success with 4 steps: build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings).
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Wall Opening Preparation Workflow

**Supported Rule:**  
To deliver `walls_with_openings`, the workflow must include both `resolve_door_positions` (to locate openings) and `cut_openings` (to apply openings to wall solids). These steps depend on prior completion of `wall_solids` (via `extrude_walls`) and `door_positions` (via `resolve_door_positions`). 

**Applicability:**  
- Observed in trajectory R17: The task failed at `publish` because `walls_with_openings` was not in the inventory.  
- The trajectory completed up to `build_floor_slabs` but omitted critical steps:  
  - **Missing:** `extrude_walls` (required to generate `wall_solids` for `cut_openings`).  
  - **Missing:** `resolve_door_positions` (required to generate `door_positions` for `cut_openings`).  

**Unresolved Cases:**  
- **Untested possibility:** If `extrude_walls` and `resolve_door_positions` were executed before `build_floor_slabs`, would `cut_openings` then succeed?  
- **Evidence rules out:** The current sequence (building floor slabs before wall solids) is invalid, as `cut_openings` requires `wall_solids` as input.  

**Alternative Explanations:**  
- The failure might also stem from incomplete calibration of fragments (e.g., `calibrate_east_sheet` was not used in R17, though `east_metric` was in starting_stock). However, the primary barrier to `walls_with_openings` is the absence of `cut_openings` and its prerequisites.  

**Trajectory Reference:**  
- R17: `publish` rejected due to missing `walls_with_openings`; inventory lacked `wall_solids` and `door_positions`.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
- **Sequence Dependency**: To deliver the complete model, perform `build_floor_slabs` **before** `extrude_walls` (trajectory R18: steps 1→3).  
- **Prerequisite for Wall Solids**: `build_wall_footprints` must precede `extrude_walls` (R18: step 2→3).  
- **Door Integration**: `resolve_door_positions` is required before `cut_openings` (R18: steps 4→5).  

**Applicability**  
- These rules apply when starting_stock includes `assembled_plan`, `wall_network`, and `split_axes` (as in R18).  
- `publish` is valid only after `walls_with_openings` and `floor_slabs` are confirmed (R18: step 6).  

**Unresolved Cases**  
- **Alternative Sequences**: Reordering `build_wall_footprints` and `extrude_walls` (e.g., extruding first) is untested and may fail due to missing inputs.  
- **Redundancy Checks**: Whether `wall_network` (starting_stock) could bypass `build_wall_footprints` is unproven.  

**Evidence**  
- Trajectory R18 confirms the sequence: `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
- Observations show `wall_footprints` is required for `extrude_walls` (R18: step 2→3).  

**Untested Possibilities**  
- Using `stitch_sheets` or `calibrate_mosaic` (unused in R18) might provide alternative pathways for metric alignment.  
- Whether `trace_rooms` (starting_stock) could replace `build_floor_slabs` is unverified.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Assemble Floor-Plan Model

**Supported Rules:**  
- **Publishing requires all required outputs** (`floor_slabs` and `walls_with_openings`) to be present in the confirmed inventory.  
- **Calibration and assembly** of fragments (`calibrate_east_sheet`, `stitch_sheets`) must precede structural processing.  
- **Wall processing sequence**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` is necessary for valid wall solids with openings.  

**Applicability:**  
- Trajectory **R19** failed at `publish` because `floor_slabs` and `walls_with_openings` were missing.  
- `trace_rooms` alone does not generate `floor_slabs`; **`build_floor_slabs` must be explicitly called** after room boundaries are defined.  
- Wall openings require **`resolve_door_positions`** (to locate openings) and **`cut_openings`** (to modify wall solids), which were not executed in R19.  

**Unresolved Cases:**  
- No evidence confirms whether `build_floor_slabs` depends on `room_boundaries` or if `extrude_walls` requires `wall_network` as input.  
- Alternative explanations: The failure might also stem from incomplete calibration (e.g., missing `metric_mosaic` from `calibrate_mosaic`).  

**Actionable Insight:**  
To satisfy `complete_model`, ensure:  
1. `floor_slabs` is built after `room_boundaries`.  
2. `walls_with_openings` is generated via `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
3. All required outputs are confirmed via `inspect` before `publish`.  

**Cited Evidence:**  
- Trajectory R19: `publish` rejected due to missing `floor_slabs` and `walls_with_openings`.  
- Observed inventory at step 7: `room_boundaries` present but `floor_slabs` absent.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Room Floor Slab Generation Workflow

**Supported Rules**  
1. **Room Boundary Dependency**: To generate `floor_slabs`, the system must first derive `room_boundaries` via `trace_rooms`. This requires a complete `wall_network` (produced by `weld_endpoints`), which in turn depends on `split_axes` from `split_intersections`.  
   - *Applicability*: When starting stock includes `wall_axes` but not `room_boundaries`, this sequence is required.  
   - *Observation*: Trajectory R20 successfully used this chain (`split_intersections → weld_endpoints → trace_rooms → build_floor_slabs`).  

2. **Assembled Plan Utilization**: The presence of `assembled_plan` in starting stock (from `stitch_sheets`) enables direct use of `wall_axes` without recalibrating fragments (`calibrate_east_sheet`/`calibrate_west_sheet`).  
   - *Observation*: Trajectory R20 omitted calibration steps, relying on pre-assembled metrics.  

**Untested Possibilities**  
- **Alternative Path**: Could `trace_rooms` bypass `weld_endpoints` if `wall_network` is inferred from `wall_axes` directly? (Evidence rules out this possibility in R20, but other trajectories may vary.)  
- **Redundant Steps**: Is `split_intersections` necessary if `wall_axes` already represents non-intersecting lines? (R20’s success implies it is required here.)  

**Unresolved Cases**  
- No evidence confirms whether `build_floor_slabs` requires `room_boundaries` or if it could use `wall_footprints` instead.  
- The role of `source_sheets` in starting stock remains unexplored in this instance.  

**Cited Trajectory**  
- R20: Confirmed workflow `split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` with success.
</trajectory_skill>