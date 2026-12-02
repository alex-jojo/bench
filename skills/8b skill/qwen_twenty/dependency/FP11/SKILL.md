<trajectory_skill id="R01">


### Provisional Skill: Sequential Processing for Floor Slabs  
**Supported Rules**:  
1. **Calibration and Assembly**: Calibrate both east and west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) to produce `assembled_plan` via `stitch_sheets`. This ensures alignment of drawing fragments.  
2. **Wall Network Construction**: Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to form a coherent `wall_network`. This enables accurate room boundary detection.  
3. **Room Boundaries and Floor Slabs**: Trace rooms (`trace_rooms`) to identify `room_boundaries`, then build floor slabs (`build_floor_slabs`) using these boundaries.  

**Observations**:  
- The trajectory successfully completes all steps without irreversible failures, confirming the validity of this sequence.  
- The `assembled_plan` (from stitching) and `wall_network` (from axes processing) are prerequisites for `room_boundaries` and ultimately `floor_slabs`.  

**Untested Possibilities**:  
- Alternative orders (e.g., skipping `split_intersections` or `weld_endpoints`) might still produce valid wall networks, but this trajectory does not test them.  
- The absence of `door_positions` or `cut_openings` suggests this workflow does not involve door scheduling, leaving that as an unresolved case.  

**Citations**:  
- Trajectory `R01` demonstrates the sequence from `calibrate_west_sheet` to `build_floor_slabs` as a valid path.  
- The terminal `publish` action confirms `floor_slabs` meets the deliverable requirement.  

**Reservations**:  
- This sequence assumes the necessity of calibrating both fragments and assembling the plan. Other workflows might bypass this if fragments are pre-aligned.  
- The reliance on `trace_rooms` implies a plan with distinct enclosed rooms; this approach may not apply to open-plan designs.
</trajectory_skill>

<trajectory_skill id="R02">


### Skill: **Floor Slabs Construction is Required for Complete Model**

**Supported Rules:**  
- **Rule 1:** The `build_floor_slabs` tool must be executed before `publish` to produce the `floor_slabs` output, which is a mandatory component of the `complete_model` deliverable.  
- **Rule 2:** The sequence `weld_endpoints → trace_rooms → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is valid for generating walls with openings but does not inherently include floor slabs.  

**Applicability:**  
- **Rule 1 applies** in cases where the `complete_model` requires both `floor_slabs` and `walls_with_openings`.  
- **Rule 2 applies** when walls and door openings are prioritized, but floor slabs are omitted unless explicitly constructed.  

**Unresolved Cases:**  
- **Alternative Explanation:** If `floor_slabs` could be derived from existing outputs (e.g., `source_sheets` or `assembled_plan`), the trajectory might succeed without `build_floor_slabs`. However, the evidence (trajectory R02) explicitly rules this out, as `floor_slabs` was never generated.  

**Citations:**  
- **Trajectory R02** failed at `publish` due to missing `floor_slabs` (step 7).  
- **Observation after step 6** confirms `walls_with_openings` exists but no `floor_slabs`.  

**Conclusion:**  
The failure in R02 demonstrates that `build_floor_slabs` is a required step for the `complete_model`, even if other steps are correctly ordered. This does not establish a universal "always" rule but confirms its necessity in this instance.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Resolving Door Positions Requires Sequential Calibration and Wall Network Construction

**Supported Rules:**  
1. **Calibration of Fragments:** To resolve door positions, calibrating the east fragment (`calibrate_east_sheet`) is necessary, as evidenced by the successful trajectory (trajectory R03). This step ensures alignment of the east fragment with the assembled plan.  
2. **Sheet Assembly:** Stitching fragments into an assembled plan (`stitch_sheets`) is a prerequisite for subsequent wall analysis, as the trajectory required this step before extracting wall axes.  
3. **Wall Network Formation:** The sequence `extract_wall_axes → split_intersections → weld_endpoints` is critical for creating a coherent wall network (`wall_network`), which is required for room tracing and door position resolution.  
4. **Room Boundaries:** Tracing rooms (`trace_rooms`) is a mandatory step to identify boundaries that inform door placement.  

**Observations Establishing Conditions:**  
- The trajectory R03 successfully produced `door_positions` only after completing all preceding steps, confirming their necessity in this context.  
- The starting stock included `west_metric`, but calibrating the east fragment (`east_metric`) was explicitly performed, ruling out the possibility of omitting this step in this case.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Alternative paths (e.g., skipping `split_intersections` or using a different calibration order) may exist but were not explored in this trajectory.  
- **Ruled Out:** Omitting `calibrate_east_sheet` or `stitch_sheets` would fail to produce the assembled plan, which is foundational for wall analysis.  

**Alternative Explanations:**  
- The reliance on `west_metric` from starting stock might suggest that calibrating the west fragment is optional, but this is not universally applicable.  
- The sequence `extract_wall_axes → split_intersections → weld_endpoints` could vary in order, but the trajectory’s success validates this specific flow.  

**Applicability:**  
This skill applies to instances where door positions are derived from fragmented plans requiring calibration, assembly, and wall network construction. It does not establish universal rules but reflects the observed workflow in trajectory R03.
</trajectory_skill>

<trajectory_skill id="R04">


### Skill: Cutting Openings Requires Resolved Door Positions  
**Supported Rules**:  
1. **Prerequisite Order**: `resolve_door_positions` must precede `cut_openings` to generate `walls_with_openings`.  
   - Observed in trajectory R04: `resolve_door_positions` (step 5) was executed, but `cut_openings` was omitted, leaving `walls_with_openings` unproduced.  
   - **Outcome**: Publication failed due to missing `walls_with_openings` (step 6).  

2. **Tool-Specific Dependency**: `cut_openings` requires `door_positions` as input.  
   - `resolve_door_positions` produces `door_positions`, which is a prerequisite for `cut_openings`.  

**Unresolved Cases**:  
- **Alternative Explanation**: Could `door_positions` from step 5 have been reused without explicitly calling `cut_openings`?  
  - **Evidence Rules Out**: The trajectory’s final inventory lacked `walls_with_openings`, confirming `cut_openings` was not executed.  

**Applicability**: This rule applies when the target output is `walls_with_openings` and `door_positions` exists. If `cut_openings` is skipped, the deliverable remains incomplete.  

**Trajectory ID**: R04  
**Observation**: Publication rejection confirmed missing `walls_with_openings`, validating the necessity of `cut_openings` after `resolve_door_positions`.
</trajectory_skill>

<trajectory_skill id="R05">


### Skill: Constructing Walls with Openings  
**Supported Rule**: To produce `walls_with_openings`, the sequence `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required. This sequence ensures wall solids are generated from footprints, door positions are resolved relative to walls, and openings are cut accordingly.  

**Applicability**:  
- **Confirmed**: The trajectory `R05` validates this sequence, as each step’s output (e.g., `wall_solids`, `door_positions`) is explicitly used in subsequent steps.  
- **Untested Possibility**: Could `resolve_door_positions` be bypassed if door placements are pre-defined? The evidence does not rule this out, as the trajectory assumes door positions are derived from wall networks or other data.  

**Observations**:  
- The starting stock included `wall_network`, but `split_intersections` and `weld_endpoints` were not used, suggesting these steps are optional if prerequisites are already met.  
- `cut_openings` depends on both `wall_solids` and `door_positions`, confirming the necessity of prior steps.  

**Unresolved Cases**:  
- Alternative workflows might exist if door positions are determined without resolving them (e.g., via direct coordinate input).  
- The role of `assembled_plan` and `room_boundaries` in this sequence remains unexplored, though they were present in the starting stock.  

**Citation**: Trajectory `R05` (steps 1–4) demonstrates the validated sequence, while the absence of failures in this case does not establish an "always" rule.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill: Resolving Door Positions Requires Prior Wall Axes Extraction

**Supported Rules:**  
1. **Mandatory Step:** `resolve_door_positions` must be executed **after** `extract_wall_axes` to locate openings in model coordinates.  
   - *Applicability:* Valid when `wall_axes` exists in the inventory and `door_positions` is required as the final output.  
   - *Evidence:* Trajectory R06 failed to call `resolve_door_positions`, leaving `door_positions` ungenerated. The `publish` step rejected the deliverable due to missing output.  

2. **Tool Dependency:** `resolve_door_positions` is the **only tool** producing `door_positions`.  
   - *Applicability:* Confirmed by tool definitions. No alternative pathways exist to generate `door_positions` in this instance.  

**Unresolved Cases:**  
- **Alternative Workflow:** Could `cut_openings` or `weld_endpoints` indirectly enable door positioning?  
  - *Evidence Rules Out:* These tools produce `walls_with_openings` or `wall_network`, not directly linked to `door_positions` without `resolve_door_positions`.  
- **Early Publication:** Is `publish` valid before `resolve_door_positions`?  
  - *Evidence Rules Out:* The terminal `publish` in R06 failed due to missing `door_positions`, confirming the necessity of prior processing.  

**Caveats:**  
- This instance does not establish a universal rule; other workflows might require additional steps (e.g., `extrude_walls` or `split_intersections`).  
- Trajectory R06’s failure does not invalidate tools like `calibrate_mosaic` or `stitch_sheets`, which are valid in other contexts.  

**Provisional Guidance:**  
Always verify `door_positions` availability via `resolve_door_positions` **after** wall axes are extracted. Avoid premature publication without all required outputs.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Floor Slab Construction Dependency  
**Supported Rule**: To deliver floor slabs (`floor_slabs`), the workflow must first calibrate both fragments (`east_metric`, `west_metric`), stitch sheets into an assembled plan (`assembled_plan`), and extract wall axes (`wall_axes`). These steps establish the spatial framework required for floor slab generation.  

**Applicability**: This rule applies when the target deliverable is `floor_slabs` and the starting stock includes `source_sheets` and one calibrated fragment (`west_metric`). The trajectory demonstrates that missing `floor_slabs` directly caused publication rejection, confirming the dependency.  

**Unresolved Case**: The trajectory does not include `build_floor_slabs` or related steps (e.g., `trace_rooms`, `extrude_walls`). While the evidence rules out publishing without `floor_slabs`, it does not confirm whether additional steps (e.g., resolving door positions or welding endpoints) are strictly required before slab construction.  

**Citation**: Trajectory `R07` (FP11) shows `publish` failed due to absence of `floor_slabs`, establishing that this output is mandatory for submission. The sequence of calibrated sheets and wall axes extraction suggests a partial workflow, but the missing slab-building step invalidates completion.  

**Alternative Explanation**: The failure could also stem from insufficient resources (e.g., work units) or unaccounted processing steps, but the explicit absence of `floor_slabs` in the inventory directly links to the rejection.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: Avoid Unnecessary Wall Footprint Construction in Assembled Plans  
**Supported Rules:**  
1. **Extrude Walls Before Openings:** If an assembled plan (`assembled_plan`) and wall network (`wall_network`) are available, extrude walls to generate `wall_solids` before cutting openings. This bypasses the need for `build_wall_footprints` when wall footprints are already implied by the network.  
2. **Door Position Resolution Dependency:** Cutting openings (`cut_openings`) requires `door_positions`, which must be resolved after calibrating fragments and stitching sheets.  

**Applicability:**  
- **Valid in this instance (R08):** The trajectory failed due to an invalid attempt to use `build_wall_footprints` when `wall_network` (from `weld_endpoints`) already exists. This suggests wall footprints are redundant here.  
- **Untested in general:** The rule assumes `wall_network` suffices for extrusion; if wall footprints were explicitly required in other cases, this could fail.  

**Unresolved Cases:**  
- **Alternative Path:** If wall footprints were necessary for alignment in other instances, this rule would not apply. The evidence from R08 rules out `build_wall_footprints` for this specific workflow but does not generalize to all scenarios.  

**Observations:**  
- Step 7’s failure (`candidate_void`) directly links to the invalid use of `build_wall_footprints` when `wall_network` was already available.  
- The required output `walls_with_openings` depends on `cut_openings`, which requires `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  

**Conclusion:**  
In this instance, `build_wall_footprints` is unnecessary. The correct sequence is: `extrude_walls` → `resolve_door_positions` → `cut_openings`. This avoids the voided operation and aligns with the required output.
</trajectory_skill>

<trajectory_skill id="R09">


### Skill: **Wall Extrusion and Opening Cut Required for Complete Model**  
**Applicability**: When the target deliverable requires walls with scheduled door openings, the sequence must include `extrude_walls` followed by `cut_openings` after resolving door positions.  

**Observations**:  
- The trajectory failed at `publish` because `walls_with_openings` was missing from the inventory.  
- `resolve_door_positions` was executed, producing `door_positions`, but `cut_openings` was never called.  
- `extrude_walls` (required to generate `wall_solids`) was also omitted, leaving no wall solids to modify.  

**Untested Possibility**:  
- The workflow might require `extrude_walls` and `cut_openings` to create walls_with_openings, which are prerequisites for the `complete_model`.  

**Evidence Rules Out**:  
- The absence of `walls_with_openings` in the final inventory directly invalidates the possibility of completing the model without these steps.  

**Alternative Explanations**:  
- If `wall_solids` were already present in starting_stock, `extrude_walls` might be redundant. However, the starting_stock explicitly lists `wall_axes` and `assembled_plan`, not `wall_solids`, making extrusion necessary.  

**Trajectory Reference**:  
- **R09** (FP11): Missing `extrude_walls` and `cut_openings` steps caused the publication rejection.
</trajectory_skill>

<trajectory_skill id="R10">


### Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Wall Preparation Sequence**: To achieve a complete model, wall footprints must be built (`build_wall_footprints`) before extruding walls into solids (`extrude_walls`). This is evidenced by the trajectory where `build_wall_footprints` (step 1) precedes `extrude_walls` (step 2), and both are required for subsequent steps.  
2. **Door Integration**: Resolving door positions (`resolve_door_positions`) and cutting openings (`cut_openings`) must occur after walls are extruded. Trajectory R10 shows `resolve_door_positions` (step 3) and `cut_openings` (step 4) depend on `wall_solids` from `extrude_walls`.  
3. **Final Publication**: Publishing (`publish`) requires all artifacts (e.g., `walls_with_openings`, `floor_slabs`, `room_boundaries`) to be present. In R10, `publish` succeeds only after `cut_openings` completes.  

**Applicability**:  
- This sequence applies when starting stock includes `assembled_plan`, `wall_network`, and `split_axes` (as in R10).  
- It assumes door positions are derived from `room_boundaries` and `wall_axes` (implicit in `resolve_door_positions`).  

**Unresolved Cases**:  
- **Alternative Order**: Could `resolve_door_positions` precede `extrude_walls`? The evidence rules this out in R10, as `cut_openings` fails without `wall_solids`.  
- **Missing Steps**: If `calibrate_mosaic` or `stitch_sheets` were required, they are not used here, but the trajectory’s success does not confirm or deny their necessity.  

**Citation**: Trajectory R10 (steps 1–5) demonstrates this sequence works under the given starting stock.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Resolving Door Positions is Critical for Floor Slab Construction

**Supported Rules:**  
1. **Dependency Chain:** Resolving door positions (`resolve_door_positions`) is a prerequisite for constructing floor slabs (`build_floor_slabs`). This is inferred from the trajectory's failure at step 5, where the candidate was voided, preventing the completion of the task. Without resolved door positions, the workflow cannot proceed to generate floor slabs.  
2. **Tool Reuse:** The `wall_network` (produced by `weld_endpoints`) is a required input for `resolve_door_positions`, as evidenced by the available outputs after step 4. However, the failure suggests that additional dependencies (e.g., `door_positions` or `walls_with_openings`) might be missing, or the tool requires further calibration (e.g., `metric_mosaic` or `assembled_plan`).  

**Unresolved Cases:**  
- **Alternative Input Requirements:** The failure of `resolve_door_positions` could stem from untested dependencies, such as the absence of `walls_with_openings` (produced by `cut_openings`) or calibration of the assembled plan (`metric_mosaic`). The trajectory does not include these steps, leaving ambiguity about whether they are mandatory.  
- **Tool Failure Conditions:** The irreversible failure at step 5 does not specify whether the issue is due to missing inputs, invalid parameters, or an untested tool limitation. This rules out a general "always" rule but preserves the possibility of tool-specific constraints.  

**Observations:**  
- Trajectory **R11** successfully completes steps 1–4 (stitching sheets, extracting axes, splitting intersections, welding endpoints) but fails at step 5.  
- The required output `floor_slabs` is never produced, as the workflow terminates prematurely.  
- The failure of `resolve_door_positions` directly correlates with the inability to meet the task's objective, establishing its critical role.  

**Caveats:**  
- A single failure does not confirm that `resolve_door_positions` is universally required. Other trajectories might bypass this step if alternative workflows (e.g., direct slab construction without door alignment) are valid.  
- The absence of `cut_openings` or `calibrate_mosaic` in the trajectory leaves open whether these tools are optional or mandatory for the task.
</trajectory_skill>

<trajectory_skill id="R12">


### Skill: Resolving Door Positions Requires Wall Network Construction  
**Supported Rules**:  
- **Sequence Dependency**: `resolve_door_positions` (delivering `door_positions`) is only valid after `split_intersections` and `weld_endpoints` produce `split_axes` and `wall_network`.  
- **Inventory Prerequisite**: The `wall_network` must exist in the inventory to enable `resolve_door_positions`.  
- **Observation**: Trajectory `R12` confirms that `door_positions` became available after `split_intersections` (Step 2) and `weld_endpoints` (Step 3) completed, with no prior `door_positions` in the starting stock.  

**Unresolved Cases**:  
- **Alternative Path**: Could `resolve_door_positions` succeed without `trace_rooms` (Step 4)? The trajectory includes `trace_rooms` but does not test its necessity.  
- **Tool Redundancy**: The absence of `extrude_walls` or `cut_openings` in the sequence suggests door positions might be resolved from 2D axes alone, but this remains untested.  

**Caveat**: This sequence works for the recorded conditions, but cannot be generalized as an "always" rule. Other workflows might require additional steps (e.g., room boundaries) for door position accuracy.  

**Cited Evidence**:  
- Trajectory `R12` (Steps 2–5): `split_intersections` → `weld_endpoints` → `trace_rooms` → `resolve_door_positions` produced `door_positions` successfully.  
- No prior `door_positions` in `starting_stock` ("source_sheets", "assembled_plan", etc., were available but not the target output).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Building Floor Slabs Requires Sequential Wall Network and Room Boundary Generation  
**Supported Rules**:  
1. **Wall Network Formation**: `weld_endpoints` must precede `trace_rooms` to establish a coherent wall network (`wall_network`) for room boundary detection.  
2. **Room Boundary Extraction**: `trace_rooms` depends on the existence of `wall_network` and `assembled_plan` to identify enclosed rooms (`room_boundaries`).  
3. **Floor Slab Construction**: `build_floor_slabs` requires `room_boundaries` as input to generate floor slabs (`floor_slabs`).  

**Applicability**:  
This sequence is valid when starting stock includes `assembled_plan`, `split_axes`, `wall_axes`, and calibration outputs (`east_metric`, `west_metric`). It assumes no alternative pathways (e.g., direct use of `wall_solids` or `door_positions`).  

**Unresolved Cases**:  
- **Alternative Input Sources**: If `room_boundaries` were available independently (e.g., from `extract_wall_axes` or `split_intersections`), could `build_floor_slabs` bypass `trace_rooms`? The evidence does not test this.  
- **Tool Redundancy**: Could `split_intersections` or `resolve_door_positions` influence wall network integrity? The trajectory does not explore this.  

**Citations**:  
- Trajectory `R13` confirms success via `weld_endpoints → trace_rooms → build_floor_slabs`.  
- Observations rule out omitting `weld_endpoints` (no `wall_network` in starting stock).  
- No failures or alternative paths are documented in this instance.  

**Note**: This skill is provisional and applies only to the recorded conditions. Generalization requires further testing.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Completing a Floor-Plan Model  
**Supported Rules:**  
1. **Sequence of Operations:**  
   - `trace_rooms` must precede `build_floor_slabs` and `build_wall_footprints` to establish room boundaries and wall footprints.  
   - `extrude_walls` requires `build_wall_footprints` to generate full-height wall solids.  
   - `resolve_door_positions` and `cut_openings` depend on `wall_solids` (produced by `extrude_walls`) to locate and cut openings.  
   - `publish` is valid only when `walls_with_openings` and `floor_slabs` are present in the inventory.  

2. **Inventory Dependencies:**  
   - Starting stock includes `assembled_plan`, `split_axes`, and `wall_network`, which are prerequisites for calibrating fragments (e.g., `calibrate_east_sheet`/`calibrate_west_sheet`). However, these are not used in this trajectory, suggesting alternative workflows may exist.  

**Applicability:**  
This sequence applies to work orders requiring room boundaries, floor slabs, and walls with door openings. It assumes starting stock includes `assembled_plan`, `split_axes`, `wall_network`, and calibration metrics (`east_metric`, `west_metric`).  

**Unresolved Cases:**  
- **Alternative Order:** Could `resolve_door_positions` be executed before `extrude_walls`? The evidence rules this out here, as `wall_solids` is required for door positioning.  
- **Calibration Role:** The `calibrate_east_sheet`/`calibrate_west_sheet` tools are listed in starting stock but unused in this trajectory. Their necessity depends on whether the `assembled_plan` requires alignment of fragments.  
- **Tool Redundancy:** The `stitch_sheets` tool (to register fragments) is absent from the trajectory. Its absence may indicate that `assembled_plan` was already provided in starting stock.  

**Citations:**  
- Trajectory `R14` confirms the validity of the sequence: `trace_rooms → build_floor_slabs → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → publish`.  
- Observations show `walls_with_openings` is the final prerequisite for `publish`, establishing a dependency chain.  

**Note:** This skill is provisional and applies only to the instance `FP11`. Other instances may require different tool orders or starting stock.
</trajectory_skill>

<trajectory_skill id="R15">


### Skill: Resolving Door Positions Requires Explicit Calibration and Axis Processing  
**Supported Rules:**  
1. **Dependency Chain:** `resolve_door_positions` must be executed **after** `split_intersections` and `weld_endpoints` to ensure accurate model coordinates for openings.  
   - *Observation:* Trajectory R15 failed to generate `door_positions` despite completing `split_intersections` (step 1) and `weld_endpoints` (step 2). The missing `resolve_door_positions` step directly correlates with the publication rejection (step 4).  
   - *Applicability:* This sequence is critical for aligning openings with calibrated axes.  

2. **Calibration Prerequisite:** `resolve_door_positions` requires `assembled_plan` and calibrated fragments (`east_metric`, `west_metric`) to establish a common frame.  
   - *Observation:* The starting stock included `assembled_plan`, `east_metric`, and `west_metric`, which are prerequisites for `resolve_door_positions`.  
   - *Applicability:* These inputs are necessary for coordinate alignment but were not used in the failed trajectory.  

**Unresolved Cases:**  
- **Alternative Path:** Could `trace_rooms` (step 3) indirectly infer door positions?  
  - *Ruled Out:* `trace_rooms` produces `room_boundaries`, not door positions. The trajectory’s failure confirms this tool alone cannot fulfill the target.  
  - *Untested Possibility:* If `wall_solids` or `cut_openings` were used earlier, might they implicitly define door positions?  
    - *Evidence:* The starting stock lacks `wall_solids` or `cut_openings`, and the trajectory did not include these steps.  

**Conclusion:**  
The trajectory’s failure establishes that `resolve_door_positions` is mandatory for the target output. However, its placement in the workflow (e.g., after `split_intersections`/`weld_endpoints`) remains untested. Other tools cannot substitute for this step under the given constraints.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Wall Openings Workflow  
**Supported Rule**: To deliver *walls_with_openings*, the sequence **build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings** must precede publication.  
**Applicability**: Valid when starting stock includes *assembled_plan*, *wall_axes*, *split_axes*, and *source_sheets* (as in FP11-R16). Requires *door_positions* to guide *cut_openings*.  
**Unresolved Cases**:  
- **Alternative Order**: Could *resolve_door_positions* be deferred if door placements are inferred from *wall_network*? (Evidence does not test this.)  
- **Missing Input**: If *wall_solids* is absent, *cut_openings* fails (as seen in FP11-R16, where *wall_solids* was present).  
**Observations**:  
- Trajectory R16 successfully achieved *walls_with_openings* by chaining these steps, confirming the workflow’s validity under the recorded conditions.  
- The *publish* tool requires all artifacts (including *walls_with_openings*) to be in inventory, as enforced in FP11-R16.  

**Note**: This sequence is provisional; variations (e.g., using *wall_network* instead of *wall_solids*) remain untested.
</trajectory_skill>

<trajectory_skill id="R17">


### Skill: **Wall Openings Require Explicit Cutting**
**Supported Rule:** To deliver "walls_with_openings," the tool `cut_openings` must be applied after constructing wall solids and resolving door positions.  
**Applicability:** This rule applies when the target output is "walls_with_openings" and the inventory lacks this artifact.  
**Observations:**  
- Trajectory R17 failed to produce `walls_with_openings`, despite completing steps like `weld_endpoints` and `trace_rooms`.  
- The final inventory included `floor_slabs`, `room_boundaries`, and `assembled_plan` but no `walls_with_openings`, confirming the missing step.  
- The tool `cut_openings` (which produces `walls_with_openings`) was not executed in the trajectory.  

**Unresolved Case:**  
- The absence of `door_positions` in the inventory (required for `cut_openings`) suggests a potential dependency gap. However, the evidence does not confirm whether `resolve_door_positions` was skipped or if `cut_openings` could operate without it.  
- **Alternative Explanation:** If `resolve_door_positions` was omitted, `cut_openings` might still proceed using default parameters, but this is untested.  

**Actionable Insight:**  
Ensure `cut_openings` is included in the workflow after `extrude_walls` and `resolve_door_positions` to guarantee the required output.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: Constructing a Complete Floor-Plan Model  
**Supported Rules:**  
1. **Sequential Processing:** To achieve the `complete_model` deliverable, the following steps must be executed in this order:  
   - `build_floor_slabs` (to create floor slabs).  
   - `build_wall_footprints` (to establish wall footprints).  
   - `extrude_walls` (to generate full-height wall solids).  
   - `resolve_door_positions` (to locate openings in model coordinates).  
   - `cut_openings` (to apply scheduled openings to wall solids).  
   - `publish` (to finalize the deliverable when all artifacts are available).  

2. **Dependency Chain:** The `complete_model` requires intermediate outputs like `wall_solids`, `door_positions`, and `walls_with_openings`, which are produced by prior steps. These outputs must be present in the inventory before `publish` can succeed.  

**Applicability:**  
This sequence applies to instances where the starting stock includes `assembled_plan`, `room_boundaries`, `split_axes`, `wall_axes`, `wall_network`, and calibrated fragments (`east_metric`, `west_metric`). The order ensures walls and floors are constructed before openings are applied.  

**Unresolved Cases:**  
- **Alternative Sequencing:** Could `resolve_door_positions` or `cut_openings` be performed earlier if door data were available in starting stock? The evidence here rules out this possibility because the trajectory assumes door positions are derived from scheduled openings, not pre-existing data.  
- **Tool Redundancy:** The `stitch_sheets` or `calibrate_mosaic` tools are not used, suggesting that the `assembled_plan` and calibration outputs (`east_metric`, `west_metric`) were already sufficient for alignment.  

**Citations:**  
- Trajectory `R18` confirms that executing these steps in this order produces a valid `complete_model` (terminal `publication_accepted`).  
- The absence of failed steps or irreversible failures in the trajectory supports the irreversibility of the processing chain.  

**Note:** This skill is provisional and applies only to instances with identical starting stock and deliverable requirements. Alternative workflows may exist for different configurations.
</trajectory_skill>

<trajectory_skill id="R19">


### Skill: Completing the Floor-Plan Model  
**Supported Rules**:  
1. **Mandatory Steps**: To deliver a `complete_model`, the following must be executed in sequence:  
   - `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings`.  
   - `publish` requires all artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`, etc.) to be in the inventory.  

2. **Dependency Chain**:  
   - `resolve_door_positions` (produces `door_positions`) is prerequisite for `cut_openings` (produces `walls_with_openings`).  
   - `build_floor_slabs` (produces `floor_slabs`) must precede `publish` to fulfill the "room floors" requirement.  

**Observations from Trajectory R19**:  
- The trajectory failed because `floor_slabs` and `walls_with_openings` were missing at submission.  
- Steps up to `trace_rooms` were completed, but `build_floor_slabs` and `resolve_door_positions` were omitted.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `walls_with_openings` be generated without `resolve_door_positions` (e.g., via alternative tools or pre-existing data)?  
- **Evidence Rules Out**: The absence of `floor_slabs` and `walls_with_openings` directly invalidated the `publish` step, confirming these outputs are required.  

**Alternative Explanations**:  
- If `door_positions` were already available from an external source (not via `resolve_door_positions`), `cut_openings` might bypass that tool. However, the trajectory’s starting stock did not include such data.  
- The `calibrate_mosaic` tool (which produces `metric_mosaic`) was unused, but its necessity depends on whether calibration of the assembled plan (`assembled_plan`) was sufficient.  

**Applicability**: This skill applies to instances where the target deliverable explicitly requires both floor slabs and walls with openings. It does not establish an "always" rule but identifies critical missing steps in this case.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Floor Slabs Require Room Boundaries**

**Supported Rules:**  
To produce `floor_slabs`, the intermediate output `room_boundaries` must first be generated via `trace_rooms`. This step is necessary in this instance because the starting stock lacked `room_boundaries`, and the trajectory explicitly uses `trace_rooms` before `build_floor_slabs`.  

**Applicability:**  
This rule applies when the starting inventory does not include `room_boundaries` and the target output `floor_slabs` depends on room enclosures. The sequence `split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` is validated here.  

**Unresolved Cases:**  
- **Alternative Path:** If `room_boundaries` were already present in the starting stock (e.g., from prior operations like `extract_wall_axes`), `trace_rooms` might be unnecessary. This scenario is untested in the provided trajectory.  
- **Excluded Possibility:** The evidence rules out using `wall_network` or `wall_solids` alone to derive `room_boundaries` for `floor_slabs` in this case.  

**Citation:**  
Trajectory `R20` (FP11) demonstrates that `trace_rooms` is critical here, as `room_boundaries` were not in the starting stock. The successful delivery of `floor_slabs` depends on this step.  

**Note:** This skill is context-specific and does not establish a universal rule. Other workflows might bypass `trace_rooms` if `room_boundaries` are pre-existing.
</trajectory_skill>