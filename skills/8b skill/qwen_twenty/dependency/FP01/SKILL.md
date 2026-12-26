<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution via Assembled Plan Calibration  
**Supported Rule**: To deliver `door_positions`, calibrate both fragments (`calibrate_east_sheet`, `calibrate_west_sheet`), stitch them into an assembled plan (`stitch_sheets`), extract and split wall axes (`extract_wall_axes`, `split_intersections`), weld endpoints into a network (`weld_endpoints`), and resolve door positions using the network (`resolve_door_positions`).  
**Applicability**: Valid when starting stock includes `east_metric` and `source_sheets`, and the target requires `door_positions` derived from fragmented drawings.  
**Observations**:  
- Trajectory R01 confirms this sequence produces `door_positions` successfully (step 6, `process_score` = 1.0).  
- Intermediate outputs (`assembled_plan`, `wall_network`) are critical for resolving door positions.  
**Untested Possibility**: Alternative paths (e.g., bypassing `stitch_sheets` via direct calibration) may exist but are not validated here.  
**Evidence Rules Out**: Reordering steps (e.g., resolving doors before assembling sheets) would fail due to missing dependencies (e.g., `assembled_plan` is required for `resolve_door_positions`).  
**Note**: This sequence does not establish an "always" rule but provides a validated pathway for similar tasks.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Floor Slab Construction Dependency Chain  
**Supported Rules**:  
1. **floor_slabs** requires **room_boundaries** as a prerequisite.  
2. **room_boundaries** depends on **wall_network**, which is derived from **split_axes** and **wall_axes**.  
3. **wall_axes** and **split_intersections** must precede **weld_endpoints** to form a coherent wall network.  
4. **assembled_plan** (from **stitch_sheets**) and **calibration steps** (east/west metric) are foundational but not directly required for floor slabs, though their outputs are implicitly used in the workflow.  

**Observations**:  
- The trajectory successfully builds **floor_slabs** after tracing rooms, which relies on a fully resolved wall network.  
- All steps in the chain (calibrate → stitch → extract axes → split → weld → trace → build) are executed in sequence, with no skipped operations.  
- The **process_score** increments by 0.125 per step, indicating each operation contributes to the cumulative progress toward the deliverable.  

**Unresolved Cases**:  
- **Alternative Path**: Could **floor_slabs** be constructed without **room_boundaries** (e.g., via direct slab placement)? The evidence does not test this, so it remains untested.  
- **Calibration Dependency**: The **east_metric** and **west_metric** are generated early but not directly used in floor slab creation, suggesting their role is indirect or context-specific.  

**Applicability**: Valid for this instance (FP01, R02) but not generalized as an "always" rule. Subsequent tasks may require adjustments if workflows diverge.  

**Cited Trajectory**: R02 (FP01) demonstrates the chain from calibration to publication, with **floor_slabs** as the terminal output.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: **Floor Slabs Construction as a Required Precondition for Publication**

#### **Supported Rules and Applicability**  
1. **Sequence Dependency**:  
   - The trajectory demonstrates that steps like `weld_endpoints`, `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings` are valid and contribute to the process score. However, the final `publish` action failed, indicating that **floor slabs construction (`build_floor_slabs`)** is a missing prerequisite for the deliverable `complete_model`.  
   - This aligns with the observation that the `starting_stock` does not include `floor_slabs`, and the `required_output` (`complete_model`) explicitly includes "room floors."  

2. **Publication Rejection as Evidence**:  
   - The `publish` step was rejected (`publication_rejected`), which **rules out** the possibility that the deliverable could be accepted without `floor_slabs`. This confirms that `build_floor_slabs` is a **necessary step** in the workflow.  

3. **Unresolved Cases**:  
   - The trajectory does not test whether `build_floor_slabs` could be executed earlier (e.g., before `weld_endpoints`). While the sequence here skips it, alternative workflows might include it at different stages.  
   - The `assembled_plan` and `metric_mosaic` tools (not used in this trajectory) might also interact with floor slabs, but their absence in the steps does not invalidate the current rule.  

#### **Distinguished Possibilities**  
- **Ruled Out**: The deliverable cannot be accepted without `floor_slabs` (confirmed by the publication rejection).  
- **Untested**: Whether `build_floor_slabs` could be integrated into an earlier phase (e.g., before wall extrusion) without disrupting the workflow.  

#### **Caveats**  
- A single trajectory cannot confirm that `build_floor_slabs` is **always** required (e.g., in cases where floor slabs are pre-existing).  
- The `complete_model` might require additional steps (e.g., `calibrate_mosaic`) not tested here, but the rejection directly implicates `floor_slabs` as a missing component.  

#### **Trajectory Reference**  
- **ID**: R03 (FP01)  
- **Observation**: `floor_slabs` was absent from `available_outputs` at publication, directly causing the rejection.  

This skill emphasizes the necessity of `build_floor_slabs` for the deliverable, while preserving ambiguity about its placement in the workflow.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: **Resolving Door Positions Precedes Cutting Openings, But Requires Explicit Cutting Step**

**Supported Rules:**  
1. **resolve_door_positions** is a prerequisite for **cut_openings**, as locating openings in model coordinates is necessary before cutting them.  
2. **cut_openings** is the only tool that produces **walls_with_openings**, the required deliverable.  
3. **trace_rooms** and **build_floor_slabs** are unrelated to the target output and do not contribute to the required deliverable.  

**Applicability:**  
- This rule applies when the target is **walls_with_openings** and the starting inventory includes **door_positions** (from resolve_door_positions).  
- It applies to workflows where **cut_openings** is missing, leading to publication rejection.  

**Unresolved Cases:**  
- **resolve_door_positions** alone does not suffice to produce **walls_with_openings**; **cut_openings** must be explicitly called.  
- The trajectory’s rejection (task_success: false) confirms that **cut_openings** was omitted, even though **door_positions** existed.  

**Evidence:**  
- Trajectory **R04** (FP01) executed **resolve_door_positions** (step 1) but skipped **cut_openings**, resulting in **walls_with_openings** being absent at publication (step 4).  
- **trace_rooms** and **build_floor_slabs** were performed but are irrelevant to the required output.  

**Alternative Explanations:**  
- **cut_openings** might depend on additional inputs (e.g., wall_solids or wall_network) not explicitly listed in the starting stock.  
- The **assembled_plan** or **wall_network** could theoretically enable **cut_openings**, but the trajectory’s failure suggests these were not sufficient.  

**Conclusion:**  
The sequence **resolve_door_positions → cut_openings** is necessary, but **cut_openings** must be explicitly invoked. This trajectory demonstrates that omitting **cut_openings** invalidates the deliverable, even with prior steps.
</trajectory_skill>

<trajectory_skill id="R05">


### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required. This is inferred from the successful trajectory where each step's output was a prerequisite for the next.  

**Applicability**:  
- **Confirmed**: The order of operations is critical. For example, `resolve_door_positions` (step 3) must precede `cut_openings` (step 4) to locate openings in model coordinates.  
- **Unresolved**: The trajectory does not address alternative paths (e.g., using `split_intersections` or `weld_endpoints` before `extrude_walls`). These tools may or may not be relevant depending on the starting stock.  

**Excluded Possibilities**:  
- **Rules Out**: Skipping `resolve_door_positions` (e.g., attempting `cut_openings` directly on `wall_solids`) would fail, as evidenced by the irreversible failure in step 3 if this step were omitted.  
- **Untested**: The role of `stitch_sheets` or `calibrate_mosaic` in this workflow is not addressed, as they were not used in the successful trajectory.  

**Limitation**: This rule applies to the specific instance where `starting_stock` included `wall_network` and `room_boundaries`, which may not generalize to all scenarios. A single example cannot confirm that this sequence is universally required.  

**Citation**: Trajectory `R05` (FP01) demonstrates the sequence leading to `walls_with_openings` with `task_success`: true.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Floor Slab Construction Dependency**  
**Supported Rule**: To complete the task of delivering floor slabs for enclosed rooms, the sequence must include calibrating both fragments (`calibrate_west_sheet`), stitching sheets (`stitch_sheets`), extracting wall axes (`extract_wall_axes`), and explicitly building floor slabs (`build_floor_slabs`) before publication.  

**Observations**:  
- The trajectory successfully executed `calibrate_west_sheet`, `stitch_sheets`, and `extract_wall_axes`, producing intermediate outputs (`west_metric`, `assembled_plan`, `wall_axes`).  
- The final `publish` step failed because `floor_slabs`—the required deliverable—was absent from the inventory.  
- The process score incrementally increased with valid steps but plateaued at 0.375, confirming the missing critical operation (`build_floor_slabs`).  

**Distinguished Cases**:  
- **Ruled Out**: Publishing without `floor_slabs` is invalid (confirmed by the rejected publication).  
- **Untested Possibility**: Alternative paths (e.g., skipping wall axes extraction) might yield results, but the evidence here prioritizes the sequence involving `extract_wall_axes` as necessary for downstream steps.  

**Unresolved Case**: The absence of `build_floor_slabs` in the trajectory does not definitively prove it is always required, but it is the only missing step in the required output chain. Other steps (e.g., `resolve_door_positions`, `cut_openings`) are unrelated to the floor slab task.  

**Citation**: Trajectory `R06` (FP01) demonstrates that `floor_slabs` must be explicitly generated to satisfy the work order’s target.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Door Position Resolution Dependency  
**Supported Rule:** To deliver the required `door_positions`, the sequence **must** include:  
1. Calibrating both fragments (`calibrate_east_sheet`, `calibrate_west_sheet`).  
2. Stitching the sheets into an assembled plan (`stitch_sheets`).  
3. Extracting wall axes (`extract_wall_axes`) and splitting intersections (`split_intersections`).  
4. Extruding walls into solids (`extrude_walls`) and cutting openings (`cut_openings`).  
5. Resolving door positions via `resolve_door_positions`.  

**Applicability:** This rule applies when the target deliverable is `door_positions` and the starting stock includes `source_sheets` and one calibrated fragment (`west_metric`).  

**Unresolved Cases:**  
- The trajectory **R07** failed to execute `calibrate_west_sheet` or `resolve_door_positions`, leading to a rejected publication. This rules out skipping steps 1–5.  
- Alternative paths (e.g., using `metric_mosaic` instead of `assembled_plan`) are untested but could be viable if `calibrate_mosaic` is available.  

**Observation:** The trajectory’s failure confirms that missing steps (e.g., wall extrusion, opening cuts) prevent achieving `door_positions`, even if earlier steps (e.g., axis splitting) are completed.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill:  
**Rule:** If the publication fails after assembling the plan and resolving door positions, then the missing required outputs are `walls_with_openings` and `wall_solids`. This necessitates executing `cut_openings` and `extrude_walls` before publication.  

### Observations:  
- The trajectory successfully generated `assembled_plan`, `door_positions`, `room_boundaries`, `floor_slabs`, and other intermediate outputs but omitted `walls_with_openings` and `wall_solids`.  
- The final `publish` action was rejected, indicating the deliverable `complete_model` was incomplete.  
- The tools `cut_openings` (requires `door_positions`) and `extrude_walls` (requires `wall_network`) were not executed, leaving critical components missing.  

### Untested Possibility vs. Excluded Case:  
- **Untested Possibility:** Perhaps `complete_model` could be achieved without `walls_with_openings` or `wall_solids`, but the evidence rules this out since the rejection occurred despite other outputs.  
- **Excluded Case:** The sequence of steps (stitching, resolving doors, tracing rooms, building floors) is insufficient without wall extrusion and opening cuts, as these are explicitly required by the tool dependencies.  

### Alternative Explanations:  
- If `complete_model` required only `floor_slabs` and `assembled_plan`, the rejection might stem from a misaligned definition of the deliverable. However, the tools `cut_openings` and `extrude_walls` are explicitly tied to walls and openings, making their absence critical.  

### Applicability:  
This rule applies to trajectories where `publish` fails after assembling the plan and resolving door positions, but `walls_with_openings` and `wall_solids` are missing. It does not apply to cases where the deliverable definition excludes walls or openings.  

**Citation:** Trajectory `R08` (FP01), steps 1–8, and the terminal `publication_rejected` outcome.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
1. **Dependent Order of Operations:**  
   - Wall footprints (`build_wall_footprints`) must precede wall extrusion (`extrude_walls`) to generate `wall_solids`.  
   - Door positions (`resolve_door_positions`) are required before cutting openings (`cut_openings`) to produce `walls_with_openings`.  
   - Room boundaries (`trace_rooms`) must be resolved before constructing floor slabs (`build_floor_slabs`).  
   - All intermediate outputs (e.g., `wall_network`, `split_axes`, `assembled_plan`) from the starting stock are reusable and must be retained to avoid voiding the candidate.  

2. **Publication Trigger:**  
   - The `publish` tool is valid **only** when all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`, etc.) are present in the inventory.  

**Applicability:**  
This sequence applies to work orders requiring a complete model with walls, floors, and door openings, given starting stock including `assembled_plan`, `split_axes`, `wall_network`, and calibrated fragments (`east_metric`, `west_metric`).  

**Unresolved Cases:**  
- **Alternative Paths:** If `trace_rooms` were omitted, `room_boundaries` would be missing, invalidating `build_floor_slabs`. However, the evidence confirms `room_boundaries` was produced, ruling out this possibility.  
- **Missing Dependencies:** If `resolve_door_positions` were skipped, `cut_openings` would fail (observed as a voided candidate in invalid trajectories). This case rules out skipping door position resolution.  

**Cited Observations:**  
- Trajectory R09’s `process_score` increments by 1/7 per step, confirming each operation was required and missing earlier steps would reduce the score.  
- The terminal `publish` action succeeded only after all outputs were available, validating the dependency chain.  

**Limitation:**  
This skill applies to instances with the same starting stock and target deliverable. Variations in initial inventory (e.g., missing `assembled_plan`) may require different sequences.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rules:**  
1. **Extrude walls** (`extrude_walls`) must precede **resolving door positions** (`resolve_door_positions`) to generate `wall_solids`, which are required for `door_positions` and subsequent `walls_with_openings`.  
2. **Cut openings** (`cut_openings`) depends on both `door_positions` and `wall_solids` to produce `walls_with_openings`.  
3. **Trace rooms** (`trace_rooms`) requires `wall_network` (from starting_stock) and `wall_axes` (from starting_stock) to derive `room_boundaries`, which are needed for `floor_slabs`.  
4. **Build floor slabs** (`build_floor_slabs`) depends on `room_boundaries` and `wall_solids` to produce `floor_slabs`.  
5. **Publish** (`publish`) is valid only when all required outputs (`assembled_plan`, `walls_with_openings`, `floor_slabs`, `room_boundaries`, etc.) are present.  

**Applicability:**  
This sequence is validated by trajectory **R10**, where each step incrementally increases the `process_score` and culminates in a successful publication. The order ensures dependencies are met (e.g., `wall_solids` → `door_positions` → `walls_with_openings`).  

**Untested Possibilities:**  
- Could `trace_rooms` be reordered before `cut_openings`? The evidence does not rule this out, as `room_boundaries` and `walls_with_openings` might be independent in some workflows.  
- Could `calibrate_mosaic` or `stitch_sheets` be used to replace `assembled_plan`? The starting_stock includes `assembled_plan`, so its necessity is untested here.  

**Ruled Out Cases:**  
- Skipping `extrude_walls` would prevent `wall_solids`, which are critical for `cut_openings` and `walls_with_openings`.  
- Reusing `wall_network` (from starting_stock) without `split_axes` or `wall_axes` is invalid, as these are prerequisites for `wall_network` in other contexts.  

**Alternative Explanations:**  
This trajectory may not account for workflows where `calibrate_mosaic` or `stitch_sheets` are used earlier. The skill assumes the given sequence is optimal but does not exclude other valid paths.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Wall Openings Require Calibration and Extrusion  
**Supported Rules**:  
1. **Calibration is prerequisite**: Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching them (`stitch_sheets`) establishes a unified coordinate system necessary for subsequent operations.  
2. **Extrusion precedes openings**: To produce `walls_with_openings`, wall solids (`wall_solids`) must first be generated via `extrude_walls`. This step is missing in the trajectory.  
3. **Door positioning is critical**: `resolve_door_positions` must be executed before `cut_openings` to define openings in model coordinates.  

**Applicability**:  
- **Valid in this case**: The trajectory successfully calibrates and stitches sheets but skips extrusion and door resolution, directly causing the publication rejection.  
- **Untested possibility**: Could `cut_openings` operate without explicit door positions? The evidence rules this out here, as the missing `door_positions` (required input for `cut_openings`) invalidates the step.  

**Unresolved Cases**:  
- If `wall_solids` are already present from prior steps (not observed here), `cut_openings` might proceed without extrusion. However, this scenario is not validated in the trajectory.  
- The role of `trace_rooms` or `extract_wall_axes` in enabling openings is untested.  

**Citation**: Trajectory R11 (FP01) demonstrates failure due to absence of `extrude_walls` and `resolve_door_positions`, confirming that calibration alone is insufficient.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Sequential Processing for Floor Slab Generation  
**Supported Rules:**  
1. **Dependent Ordering:** To generate `floor_slabs`, the following sequence is required:  
   `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`.  
   Each step’s output is a prerequisite for the next (e.g., `wall_axes` → `split_axes` → `wall_network` → `room_boundaries`).  
2. **Publication Trigger:** `publish` is valid only when `floor_slabs` is in the inventory and all prior steps are completed.  

**Applicability:**  
This sequence is applicable for work orders requiring `floor_slabs` as the deliverable, provided starting_stock includes `east_metric`, `west_metric`, and `source_sheets`.  

**Unresolved Cases:**  
- **Alternative Paths:** The trajectory assumes a linear workflow; deviations (e.g., parallel processing of `calibrate_mosaic` or `extrude_walls`) may yield different outcomes.  
- **Missing Inputs:** If any intermediate output (e.g., `wall_solids` or `door_positions`) is absent, `build_floor_slabs` may fail, but this is not tested here.  

**Evidence:**  
Trajectory R12 (FP01) confirms success via incremental process_score increases and a publication_accepted terminal state. No irreversible failures occurred, validating the sequence.  

**Caveats:**  
A single successful instance does not confirm this sequence is universally optimal. Other workflows (e.g., calibrating fragments before stitching) may also work but are untested.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Door Position Resolution Dependency  
**Rule:** To deliver the required output `door_positions`, the step `resolve_door_positions` must be executed **after** constructing wall footprints (`build_wall_footprints`) and **before** publication.  

**Applicability:**  
- **Established by observations:** The trajectory (R13) completes `build_wall_footprints` (step 4) but skips `resolve_door_positions`, leading to a publication rejection (step 5). This confirms that `door_positions` is a prerequisite for submission.  
- **Untested possibility:** The absence of `resolve_door_positions` in the trajectory does not prove it is always required, but the failed publication rules out completing the task without it in this context.  

**Unresolved Cases:**  
- The tool `resolve_door_positions` is not explicitly called in the trajectory, so its dependency on prior outputs (e.g., `wall_solids` or `wall_network`) remains unverified.  
- Alternative paths (e.g., using `calibrate_mosaic` or `trace_rooms`) might indirectly enable door positioning, but the evidence does not confirm or refute this.  

**Citation:** Trajectory R13 (step 5: publication rejection) validates that `door_positions` is a required artifact for submission, while the absence of `resolve_door_positions` in the workflow explains the failure.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Wall Openings Workflow  
**Rule**: To deliver *walls_with_openings*, sequentially execute:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to resolve axis crossings.  
3. **Weld endpoints** (`weld_endpoints`) to form a continuous wall network.  
4. **Build wall footprints** (`build_wall_footprints`) from the network.  
5. **Extrude walls** (`extrude_walls`) to create full-height solids.  
6. **Resolve door positions** (`resolve_door_positions`) to locate openings.  
7. **Cut openings** (`cut_openings`) using resolved positions.  
8. **Publish** (`publish`) the final output.  

**Applicability**: Valid when starting stock includes `assembled_plan`, `east_metric`, `source_sheets`, and `west_metric`. Requires no prior wall solids or openings.  

**Observations**:  
- The trajectory confirms this sequence produces `walls_with_openings` with no irreversible failures.  
- Each step’s output is a prerequisite for the next (e.g., `wall_axes` → `split_axes` → `wall_network`).  
- The final `publish` action is accepted, validating the workflow.  

**Unresolved Cases**:  
- **Alternative paths**: Could `build_wall_footprints` be skipped if footprints are inferred from `assembled_plan`? The evidence does not test this.  
- **Tool redundancy**: `stitch_sheets` or `calibrate_mosaic` are unused here; their necessity for other configurations is untested.  

**Caveat**: This sequence works for this instance but does not generalize to all scenarios (e.g., pre-existing wall solids or different fragment calibration methods).
</trajectory_skill>

<trajectory_skill id="R15">


### Skill: **Mandatory Floor Slab Construction for Room Deliverables**
- **Rule**: When the target requires `floor_slabs`, the `build_floor_slabs` tool must be executed **before** publication.  
- **Applicability**: Valid for work orders where `floor_slabs` is the required output and starting_stock lacks this artifact.  
- **Evidence**: Trajectory R15 failed publication despite completing steps like `extrude_walls` and `resolve_door_positions` because `floor_slabs` was absent. The missing `build_floor_slabs` step directly violated the requirement.  
- **Unresolved Case**: If `floor_slabs` could theoretically be derived from other tools (e.g., `wall_solids`), this rule might not apply. However, the tool list explicitly ties `floor_slabs` to `build_floor_slabs`, ruling out alternative pathways in this context.  
- **Caveat**: A single failure does not confirm an "always" rule; other workflows might succeed if `floor_slabs` is pre-existing or derivable.  

**Trajectory Reference**: R15 (FP01) explicitly demonstrates that omitting `build_floor_slabs` leads to publication rejection, confirming its necessity.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Door Position Resolution Dependency  
**Rule:** To produce `door_positions`, the steps `split_intersections` and `weld_endpoints` must precede `resolve_door_positions`. This sequence ensures the wall network (`wall_network`) is available as a prerequisite for locating openings.  

**Observations:**  
- In trajectory **R16**, `split_intersections` (step 1) and `weld_endpoints` (step 2) were executed before `resolve_door_positions` (step 3), resulting in successful generation of `door_positions`.  
- The `resolve_door_positions` tool requires a wall network (`wall_network`) derived from `wall_axes` and `split_axes`, which were produced in earlier steps.  
- The process score increased incrementally (0.25 → 0.5 → 0.75 → 1.0), confirming each step contributed to the final deliverable.  

**Unresolved Cases:**  
- The exact dependencies of `resolve_door_positions` (e.g., whether `assembled_plan` or `wall_network` is critical) are not explicitly tested here.  
- Alternative sequences (e.g., resolving door positions before welding endpoints) may or may not work, but this instance does not rule them out.  

**Applicability:**  
This rule applies to workflows where `door_positions` depend on wall network geometry. It is **not universally applicable** but is supported by the success of trajectory R16.  

**Citation:** Trajectory R16 (FP01) demonstrates the validity of this sequence, but further testing is required to confirm broader applicability.
</trajectory_skill>

<trajectory_skill id="R17">


### Skill: **Mandatory Preprocessing for Wall Openings**  
**Rule:** To generate `walls_with_openings`, the steps `extrude_walls` (to produce `wall_solids`) and `resolve_door_positions` (to produce `door_positions`) must precede `cut_openings`.  
**Applicability:** This rule applies when the target output is `walls_with_openings` and the required inputs (`wall_solids`, `door_positions`) are not yet available.  
**Observations from R17:**  
- The trajectory failed to produce `walls_with_openings` because `extrude_walls` and `resolve_door_positions` were omitted.  
- The final `publish` action was rejected due to missing `walls_with_openings`.  
**Untested Possibility:** Could `cut_openings` operate without explicit `door_positions`? The evidence here rules this out, as `door_positions` is a prerequisite.  
**Alternative Explanation:** If `wall_solids` were already available externally, `resolve_door_positions` might be skipped, but this is not confirmed by the trajectory.  
**Note:** This rule is derived from a single failed episode and does not establish a universal "always" rule.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required.  
**Applicability**: Valid when starting stock includes `assembled_plan`, `wall_axes`, `east_metric`, and `west_metric`. The `cut_openings` step depends on prior wall solid generation and door position resolution.  
**Observations**:  
- Trajectory R18 successfully completes all steps, with `walls_with_openings` generated after `resolve_door_positions` (step 6).  
- The `publish` tool is valid only after `walls_with_openings` is in inventory (step 7).  
**Unresolved Cases**:  
- If `door_positions` is missing, `cut_openings` cannot proceed.  
- Alternative paths (e.g., skipping `split_intersections`) may fail, but this sequence is confirmed effective here.  
**Caveat**: This rule applies to the instance where `assembled_plan` and metric calibrations (`east_metric`, `west_metric`) are present. Other configurations may require adjustments.  

**Cited Evidence**: Trajectory R18 (steps 1–7), where all steps completed without failure and `walls_with_openings` was accepted.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Wall Network Assembly and Calibration Workflow**

**Supported Rules:**  
1. **Sequential Calibration:** Calibrate fragmented sheets (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`) before stitching to create an `assembled_plan`.  
2. **Axis Processing Pipeline:** Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to form a coherent `wall_network`.  
3. **Publication Dependency:** The `publish` tool requires **all** required outputs (e.g., `floor_slabs`, `wall_solids_with_openings`, `door_positions`) to be present in the inventory. Missing steps like `build_floor_slabs`, `extrude_walls`, `cut_openings`, or `resolve_door_positions` will result in publication rejection.  

**Applicability:**  
This workflow applies when the starting stock includes source sheets and at least one calibrated fragment (e.g., `west_metric`). It establishes that assembling the plan and creating a wall network are **necessary but insufficient** steps for final publication.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `calibrate_mosaic` or `metric_mosaic` be required in scenarios with more than two fragments?  
- **Evidence Rules Out:** In this case, the absence of `floor_slabs` and `walls_with_openings` directly caused publication failure, confirming these steps are critical for the `complete_model` deliverable.  

**Caveat:** A single trajectory cannot confirm whether intermediate steps like `trace_rooms` or `build_wall_footprints` are always required. Alternative explanations (e.g., different starting stocks) may alter dependencies.  

**Trajectory Reference:** R19 (FP01) demonstrates that the workflow up to `weld_endpoints` achieves 5/12 required operations, but publication fails without additional steps.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill:  
**Rule:** To produce `floor_slabs`, first create a wall network via `weld_endpoints`, then trace rooms with `trace_rooms`, and finally execute `build_floor_slabs`.  

**Applicability:**  
This sequence is valid when the starting inventory includes `wall_axes`, `split_axes`, and `assembled_plan`, and the target requires `floor_slabs`. The trajectory confirms this workflow succeeds in the given instance (trajectory R20).  

**Supported Observations:**  
- `weld_endpoints` (step 1) generates `wall_network`, which is a prerequisite for `trace_rooms` (step 2).  
- `trace_rooms` (step 2) produces `room_boundaries`, directly enabling `build_floor_slabs` (step 3).  
- `build_floor_slabs` (step 3) completes the required output, validated by the publication acceptance (step 4).  

**Unresolved Cases:**  
- Alternative methods to derive room boundaries (e.g., using `wall_solids` or `door_positions`) are untested here.  
- If `wall_network` is absent, `trace_rooms` might fail, but this case assumes the workflow is valid for the given inputs.  

**Caveat:**  
This rule applies to the specific conditions of trajectory R20. Variations in starting stock (e.g., missing `split_axes`) may necessitate different steps.
</trajectory_skill>