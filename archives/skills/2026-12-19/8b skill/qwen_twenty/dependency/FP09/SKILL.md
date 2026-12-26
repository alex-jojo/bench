<trajectory_skill id="R01">


### Provisional Skill: **Resolving Door Positions Requires a Valid Wall Network**

#### **Supported Rules**  
1. **Sequence Dependency**:  
   - `resolve_door_positions` must be executed **after** `weld_endpoints` (to ensure `wall_network` is available).  
   - This is inferred from the trajectory where `wall_network` is produced in step 5, and `resolve_door_positions` (step 6) directly uses it as input.  

2. **Inventory Requirement**:  
   - The `wall_network` is a **necessary prerequisite** for `resolve_door_positions`.  
   - The trajectory’s success confirms this dependency, as the tool fails if `wall_network` is missing (evidence rules out alternative paths without it).  

#### **Unresolved Cases**  
- **Alternative Input Sources**:  
  - Could `resolve_door_positions` accept other outputs (e.g., `wall_solids` or `split_axes`) instead of `wall_network`?  
  - This remains untested; the trajectory only validates the `wall_network` pathway.  

#### **Observations**  
- **Trajectory R01** (success):  
  - `wall_network` was generated via `weld_endpoints` (step 5), enabling `resolve_door_positions` (step 6) to complete without failure.  
  - The absence of errors in this sequence supports the rule that `wall_network` is critical.  
- **Ruled Out**:  
  - Attempting `resolve_door_positions` before `wall_network` would fail (as per tool constraints).  

#### **Applicability**  
This rule applies to workflows requiring door position resolution in model coordinates, such as architectural drafting tasks. It does **not** establish a universal "always" rule but provides a validated pathway for this instance.  

---  
**Note**: Other sequences (e.g., using `wall_solids` directly) may exist but are untested and not supported by this trajectory.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Floor Slab Construction Workflow  
**Supported Rules:**  
1. **Calibration and Assembly**: To generate `floor_slabs`, the east and west fragments must first be calibrated (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitched into an `assembled_plan`. This ensures alignment of coordinate systems.  
2. **Wall Network Formation**: Extracting wall axes (`extract_wall_axes`), splitting intersections (`split_intersections`), and welding endpoints (`weld_endpoints`) are required to create a coherent `wall_network`, which is a prerequisite for tracing rooms.  
3. **Room Boundaries and Floor Slabs**: Tracing rooms (`trace_rooms`) produces `room_boundaries`, which directly feeds into building floor slabs (`build_floor_slabs`).  

**Observations Establish:**  
- The trajectory confirms that calibrating both fragments (`east_metric`, `west_metric`) and stitching them (`assembled_plan`) is critical for subsequent steps.  
- The sequence `extract_wall_axes → split_intersections → weld_endpoints` is necessary to form a valid `wall_network` before tracing rooms.  
- `trace_rooms` and `build_floor_slabs` are consecutive steps, with no alternative tools listed in the tools list for room boundary detection or slab construction.  

**Unresolved Cases:**  
- **Alternative Calibration**: If starting stock included pre-calibrated fragments (e.g., `east_metric` and `west_metric`), the `calibrate_east_sheet`/`calibrate_west_sheet` steps could be omitted. However, this trajectory explicitly requires calibration.  
- **Direct Floor Slab Construction**: The `build_floor_slabs` tool depends on `room_boundaries`, which may theoretically be derived from other methods (e.g., `wall_solids` + `cut_openings`), but the evidence here only validates the `trace_rooms` pathway.  

**Tested vs. Untested Possibilities:**  
- **Tested**: The workflow in this trajectory succeeds, confirming the necessity of the ordered steps.  
- **Untested**: Using `wall_solids` with `cut_openings` to infer room boundaries (instead of `trace_rooms`) remains unvalidated in this instance.  

**Applicability**: This skill applies to work orders requiring `floor_slabs` as the deliverable, provided the starting stock includes source sheets and at least one calibrated fragment.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill:  
**Rule**: To successfully publish a complete model, the `build_floor_slabs` tool must be executed prior to the `publish` step.  

### Observations:  
- The trajectory **R03** failed at the `publish` step, indicating the required output `floor_slabs` was absent from the inventory.  
- The starting_stock included outputs like `assembled_plan`, `wall_network`, and `walls_with_openings`, but **no floor_slabs** were generated.  
- The sequence of steps (resolve_door_positions → trace_rooms → build_wall_footprints → extrude_walls → cut_openings → publish) omitted `build_floor_slabs`, which is necessary for the `complete_model` deliverable.  

### Distinguished Cases:  
- **Ruled Out**: The absence of `floor_slabs` directly caused the publication rejection, confirming that this output is critical for the deliverable in this instance.  
- **Untested Possibility**: It remains unproven whether `floor_slabs` are always required for all models (e.g., some designs might omit floors). However, in this case, the evidence rules out their absence as acceptable.  

### Alternative Explanations:  
- The failure could also stem from missing intermediate steps (e.g., `calibrate_mosaic` or `stitch_sheets`), but the trajectory’s available_outputs after step 5 explicitly listed `walls_with_openings` and excluded `floor_slabs`, isolating the missing component.  
- A single instance (R03) cannot establish a universal "always" rule, but it identifies a **necessary condition** for this specific scenario.  

### Applicability:  
This rule applies to workflows requiring the `complete_model` deliverable **only if** `floor_slabs` are part of the target output. Other instances may vary based on design requirements.
</trajectory_skill>

<trajectory_skill id="R04">


### Skill:  
**Provisional Rule:** To produce `walls_with_openings`, the operations `extrude_walls` and `cut_openings` must be executed in sequence, preceded by `stitch_sheets` and `resolve_door_positions`.  

**Applicability:**  
- **Established by Observations (Trajectory R04):**  
  - The trajectory failed to generate `walls_with_openings` before attempting publication.  
  - The inventory at step 3 included `wall_footprints`, `wall_network`, and `door_positions` but lacked `wall_solids` (required for `cut_openings`).  
  - The missing `wall_solids` (produced by `extrude_walls`) and absence of `cut_openings` directly invalidated the deliverable.  

**Untested Possibility:**  
- Could `cut_openings` operate on unextruded walls (e.g., `wall_footprints`)?  
  - **Evidence Rules Out:** The `cut_openings` tool explicitly requires wall solids (`wall_solids`), which were not present in the inventory.  

**Alternative Explanations:**  
- If `stitch_sheets` or `resolve_door_positions` were omitted, `cut_openings` might fail, but this is already accounted for in the required sequence.  
- The trajectory’s failure does not confirm or deny the necessity of `trace_rooms` or `build_floor_slabs` for the deliverable, as they are unrelated to wall openings.  

**Caveat:**  
A single trajectory cannot confirm that `extrude_walls` and `cut_openings` are *always* required. However, the absence of `wall_solids` and `walls_with_openings` in the inventory directly links the failure to unexecuted steps.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Model Construction Sequence  
**Supported Rules**:  
1. **Wall Construction Pipeline**: To deliver `walls_with_openings`, the sequence `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required. This chain ensures wall solids are generated, door positions are resolved, and openings are cut.  
2. **Preprocessing Dependencies**: The starting stock (`assembled_plan`, `wall_network`, `split_axes`, etc.) enables wall axis extraction and footprint construction, which are prerequisites for extrusion and opening cuts.  
3. **Final Publication**: `publish` must be called **only** after `walls_with_openings` is in the inventory, as confirmed by the terminal observation.  

**Unresolved Cases**:  
- **Alternative Sequences**: The evidence does not rule out scenarios where `resolve_door_positions` is performed before `extrude_walls`, though this trajectory validates the current order.  
- **Tool Redundancy**: Tools like `trace_rooms` or `calibrate_mosaic` are unused here; their necessity depends on variant task requirements.  

**Citations**:  
- Trajectory `R05` confirms the pipeline’s validity via successful output accumulation (`walls_with_openings` achieved in Step 4).  
- Observations in Steps 1–5 validate irreversibility of operations and correct inventory progression.  

**Applicability**: This skill applies to instances with similar starting stocks and deliverables, but may require adjustments for missing intermediate outputs (e.g., no `wall_axes` in this case).
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Floor Slabs Require Explicit Construction**

**Supported Rules:**  
1. **floor_slabs are a mandatory deliverable** for task completion, as the `publish` tool failed due to their absence in the inventory.  
2. **Building floor slabs** (`build_floor_slabs`) must occur **after** wall-related operations (e.g., `extract_wall_axes`, `extrude_walls`) to align with spatial dependencies.  

**Observations:**  
- Trajectory R06 failed to produce `floor_slabs`, despite completing steps like `stitch_sheets` and `extract_wall_axes`.  
- The `publish` tool rejected the deliverable because `floor_slabs` were not in the inventory, confirming their necessity.  

**Unresolved Cases:**  
- **Order of operations**: While `build_floor_slabs` is implied to be required, the exact dependencies (e.g., whether wall solids or axes must precede it) are untested.  
- **Alternative paths**: Could `floor_slabs` be derived from other outputs (e.g., `assembled_plan`)? The evidence rules this out, as `floor_slabs` is explicitly listed as the required output.  

**Caveats:**  
- A single failure (R06) does not establish an "always" rule; other trajectories might succeed without `build_floor_slabs` if conditions differ.  
- The absence of `wall_solids` or `room_boundaries` in the trajectory complicates determining if wall-related steps are prerequisites for floor slab construction.  

**Applicability:**  
This skill applies to instances where `floor_slabs` are explicitly required, and the inventory lacks them despite completing calibration and wall-processing steps.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: Resolving Door Positions Requires Wall Solids or Openings Data  
**Supported Rules**:  
1. **Dependency Rule**: `resolve_door_positions` requires prior processing to generate `walls_with_openings` (via `cut_openings` after `extrude_walls`) or equivalent wall data.  
   - **Observation**: In trajectory R07, `resolve_door_positions` was never executed, and `walls_with_openings`/`wall_solids` were absent from the inventory at publish time. The rejection of `publish` confirms the missing `door_positions` artifact.  
   - **Applicability**: This rule applies when the target output is `door_positions` and the inventory lacks `walls_with_openings` or `wall_solids`.  

2. **Ordering Rule**: `resolve_door_positions` must precede `publish` if `door_positions` is the required output.  
   - **Observation**: The trajectory failed to call `resolve_door_positions`, leaving `door_positions` ungenerated.  

**Unresolved Cases**:  
- **Alternative Path**: Could `door_positions` be derived without `walls_with_openings` (e.g., via `wall_network` or `room_boundaries`)? The evidence does not rule this out, as `wall_network` and `room_boundaries` were not analyzed in this trajectory.  
- **Tool Availability**: If `extrude_walls` or `cut_openings` were skipped (e.g., due to resource constraints), could `resolve_door_positions` still succeed? The instance rules do not address this scenario.  

**Citations**:  
- Trajectory R07: `publish` failed due to absence of `door_positions` (step 5).  
- Starting stock lacked `wall_solids`/`walls_with_openings`, and `resolve_door_positions` was never invoked.  

**Note**: This skill does not establish an "always" rule. For example, if `door_positions` were generated via a different method (e.g., direct measurement), the dependency chain might differ.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Completing the Floor-Plan Model  
**Supported Rules:**  
1. **Extrusion and Opening Cuts are Required:** To achieve the `complete_model` deliverable, the workflow must include both `extrude_walls` (to generate `wall_solids`) and `cut_openings` (to produce `walls_with_openings`). These steps were omitted in the trajectory, leading to the publication rejection.  
2. **Dependency Order:** `resolve_door_positions` must precede `cut_openings` to ensure door openings are correctly located in model coordinates.  

**Observations Establish:**  
- The trajectory successfully generated `door_positions`, `room_boundaries`, `floor_slabs`, and other components but lacked `wall_solids` and `walls_with_openings`.  
- The `publish` step failed because the `complete_model` required artifacts not produced (e.g., `wall_solids` and `walls_with_openings`).  

**Untested Possibility:**  
- Could alternative steps (e.g., using `build_wall_footprints` or `calibrate_mosaic`) substitute for `extrude_walls` and `cut_openings`? The evidence does not rule this out, but the trajectory’s failure suggests these steps are critical.  

**Unresolved Cases:**  
- The absence of `wall_solids` and `walls_with_openings` in the inventory directly correlates with the publication rejection, but the exact dependency chain for `complete_model` remains partially unverified.  

**Citation:** Trajectory `R08` (FP09) demonstrates that omitting `extrude_walls` and `cut_openings` results in an incomplete model, confirming their necessity.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Constructing a Complete Floor-Plan Model  
**Supported Rules:**  
1. **Sequential Dependency Chain:**  
   - `trace_rooms` → `room_boundaries` (required for floor slab construction).  
   - `build_floor_slabs` (requires `room_boundaries`).  
   - `build_wall_footprints` → `extrude_walls` → `wall_solids` (required for `cut_openings`).  
   - `cut_openings` (requires `wall_solids` and `door_positions`).  
   - Final assembly via `publish` depends on all components: `floor_slabs`, `walls_with_openings`, and `assembled_plan`.  

2. **Calibration Prerequisites:**  
   - `calibrate_east_sheet` and `calibrate_west_sheet` (not explicitly used in this trajectory) are inferred as prerequisites for `stitch_sheets` (not called here), but their absence does not invalidate the workflow since `assembled_plan` is already in starting_stock.  

**Unresolved Cases:**  
- **Alternative Path:** Could `cut_openings` be performed before `extrude_walls`? The evidence rules this out, as `wall_solids` is a prerequisite for `cut_openings` (observed in step 5).  
- **Untested Possibility:** If `split_intersections` or `weld_endpoints` were required, their absence might delay wall network completion, but the trajectory assumes `wall_network` is already available in starting_stock.  

**Observations:**  
- Trajectory **R09** confirms the workflow succeeds by sequentially generating required outputs without conflicts.  
- The `publish` tool is valid only when all artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are present, as enforced by the final step.  

**Applicability:** This skill applies to instances where starting_stock includes `assembled_plan`, `door_positions`, and wall/room structural outputs, and where the target deliverable requires integrated floor slabs, walls with openings, and calibrated plans.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Wall Openings Require Extrusion Before Cutting  

**Supported Rules:**  
1. **Extrusion is prerequisite for openings:** To produce `walls_with_openings`, the wall solids (`wall_solids`) must first be generated via `extrude_walls`. This step is necessary because openings are cut into existing wall solids, not directly from footprints or networks.  
   - *Evidence:* The trajectory failed at `build_wall_footprints` (step 7), suggesting that wall footprints are not a direct path to openings. The missing `wall_solids` (required for `cut_openings`) indicates that extrusion was skipped.  

2. **Door positions must align with wall solids:** The `resolve_door_positions` tool depends on `wall_solids` to locate openings. Without extrusion, door positions cannot be resolved, blocking `cut_openings`.  
   - *Evidence:* The trajectory omitted `extrude_walls`, leaving no `wall_solids` for `resolve_door_positions` or `cut_openings`.  

**Unresolved Cases:**  
- **Alternative path via wall footprints:** The failed `build_wall_footprints` step might suggest a competing pathway, but the evidence rules this out. The tool’s failure (voided candidate) confirms that wall footprints are incompatible with the target output `walls_with_openings` in this context.  
- **Role of wall_network:** While `wall_network` was produced (step 6), it does not substitute for `wall_solids` in this workflow. The absence of `extrude_walls` highlights a dependency gap.  

**Applicability:**  
This skill applies when the target is `walls_with_openings` and the inventory includes `wall_network` but lacks `wall_solids`. It rules out using `build_wall_footprints` or skipping extrusion.  

**Citations:**  
- Trajectory `R10` (step 7): `build_wall_footprints` failed, voiding the candidate.  
- Missing `wall_solids` in available outputs (steps 1–6) confirms extrusion was unexecuted.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: **Floor Slab Construction Sequence**  
**Supported Rules**:  
1. **Dependence Chain**: Building floor slabs (`floor_slabs`) requires prior completion of `trace_rooms` to generate `room_boundaries`.  
   - Observed in trajectory R11: `trace_rooms` (step 5) produces `room_boundaries`, which is a direct input for `build_floor_slabs` (step 6).  
   - **Applicability**: Valid when `room_boundaries` is not pre-existing in starting_stock.  

2. **Preprocessing Hierarchy**:  
   - `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` is a required sequence to derive `room_boundaries`.  
   - **Applicability**: Mandatory when starting_stock lacks `room_boundaries` or `wall_network`.  

**Unresolved Cases**:  
- **Alternative Path**: Could `wall_network` (from step 4) alone suffice for `trace_rooms` without `split_axes`?  
  - **Evidence**: Trajectory R11 uses `split_intersections` (step 3) before `weld_endpoints` (step 4), suggesting splitting axes is a prerequisite for welding.  
  - **Rule**: Splitting intersections is necessary to form a valid `wall_network` for room tracing.  

**Tested Exclusion**:  
- **Invalid Shortcut**: Directly using `assembled_plan` (from step 1) without axis processing (steps 2–4) fails to produce `room_boundaries`.  
  - **Evidence**: Trajectory R11’s success depends on the full chain, not skipping axis splitting or welding.  

**Caveat**: This sequence assumes starting_stock lacks `room_boundaries` or `wall_network`. If these outputs are pre-existing, steps 2–5 may be optional.  

**Citation**: Trajectory R11 (steps 1–7) confirms the chain’s validity but does not rule out alternative workflows in different contexts.
</trajectory_skill>

<trajectory_skill id="R12">


### Skill: Resolving Door Positions Requires a Wall Network  
**Supported Rule**:  
To produce `door_positions`, the `wall_network` must be present in the inventory. This is achieved by first extracting wall axes (`extract_wall_axes`), splitting intersections (`split_intersections`), and welding endpoints (`weld_endpoints`).  

**Applicability**:  
This sequence is valid in the context of trajectory `R12`, where these steps were executed in order to satisfy the `resolve_door_positions` tool's prerequisite. The success of the task confirms that the wall network is necessary for locating door positions in model coordinates.  

**Unresolved Cases**:  
- **Alternative Path**: Could `resolve_door_positions` operate without a wall network (e.g., using `assembled_plan` directly)? The evidence from `R12` does not test this possibility, as the workflow explicitly relies on the wall network.  
- **Tool Dependencies**: The requirement for `wall_network` may depend on specific calibration steps (e.g., `calibrate_east_sheet`/`calibrate_west_sheet`), which are not explored in this trajectory.  

**Caveat**:  
This rule is provisional and derived from a single successful instance. It does not preclude other workflows or edge cases not tested here.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: **Provisional Rule for Floor Slab Construction**

**Supported Rules:**  
- **`build_floor_slabs` is required** to produce the deliverable `floor_slabs`, which is explicitly stated in the work order.  
- **`floor_slabs` must be generated** before `publish` can succeed, as evidenced by the rejection of the final submission in trajectory R13.  

**Applicability:**  
- This rule applies when the target output `floor_slabs` is required and the inventory lacks it.  
- The tool `build_floor_slabs` must be called **after** prerequisite steps that establish room boundaries or wall networks (e.g., `trace_rooms`, `weld_endpoints`, or `split_intersections`), though the exact dependencies are untested in this instance.  

**Unresolved Cases:**  
- **Untested Possibility:** Whether `trace_rooms` (which produces `room_boundaries`) is a prerequisite for `build_floor_slabs`. The trajectory R13 did not include `trace_rooms`, but its absence does not definitively rule it out.  
- **Alternative Explanation:** The failure could stem from missing intermediate steps (e.g., `extrude_walls` or `cut_openings`) that indirectly affect slab construction, though the evidence does not confirm this.  

**Citation:**  
- Trajectory R13’s publication rejection confirms `floor_slabs` was absent.  
- The tool `build_floor_slabs` is the sole producer of `floor_slabs`, making its invocation mandatory.  

**Note:** A single instance cannot establish an "always" rule, but the evidence here rules out the possibility that `floor_slabs` could be generated without explicitly invoking `build_floor_slabs`.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill:  
**"To produce `walls_with_openings`, resolve door positions (`resolve_door_positions`), extrude walls (`extrude_walls`), and cut openings (`cut_openings`) in that sequence."**  

### Observations & Applicability:  
- **Established via trajectory R14 (FP09):**  
  - `resolve_door_positions` (step 3) provided `door_positions`, a prerequisite for `cut_openings`.  
  - `extrude_walls` (step 6) generated `wall_solids`, which were then modified by `cut_openings` (step 7) to produce `walls_with_openings`.  
  - The order of these steps is critical: door positions must be resolved before extruding walls (to align openings with the wall geometry), and walls must be extruded before cutting openings.  

- **Untested Possibilities:**  
  - Alternative workflows (e.g., resolving door positions after cutting openings) may exist but are not validated here.  
  - The role of `split_intersections` or `weld_endpoints` in this specific task remains unexplored.  

- **Evidence Rules Out:**  
  - Repeating `cut_openings` after `walls_with_openings` is invalid (single-use constraint).  
  - Missing inputs (e.g., `door_positions` before `cut_openings`) would void the process.  

### Notes:  
This skill is provisional and applies to cases where `walls_with_openings` is the target, but it does not preclude other valid sequences in different contexts.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: **Door Position Resolution is Mandatory for Deliverable Success**

**Supported Rules:**  
- **Rule 1:** The `resolve_door_positions` tool is required to generate the `door_positions` output, which is the target deliverable.  
- **Rule 2:** The absence of `door_positions` in the inventory at submission time directly causes publication rejection.  

**Applicability:**  
- **Tested:** The trajectory failed to include `resolve_door_positions`, resulting in missing `door_positions` and a rejected publication. This confirms the necessity of the tool for the deliverable.  
- **Untested:** Other workflows might theoretically achieve the deliverable via unobserved steps (e.g., deriving positions from `wall_openings` or `room_boundaries`), but no such tool exists in the provided toolkit.  

**Unresolved Cases:**  
- **Alternative Explanation:** Could `door_positions` be inferred from `walls_with_openings` (produced by `cut_openings`)? The trajectory did not attempt this, and the tool `cut_openings` is unrelated to coordinate resolution.  
- **Tool Dependency:** The `resolve_door_positions` tool is explicitly tied to model coordinates, which may require prior steps like `stitch_sheets` or `calibrate_mosaic` (not used here).  

**Observations Cited:**  
- Trajectory R15’s publication rejection occurred despite completing 5 steps, as `door_positions` was absent from `available_outputs` (Step 6).  
- No prior steps in the trajectory produced `door_positions`, and the tool `resolve_door_positions` was never invoked.  

**Conclusion:**  
The failure in R15 establishes that `resolve_door_positions` is critical for the deliverable. However, this does not preclude scenarios where alternative tools or workflows might achieve the same result, as this instance only demonstrates one possible path.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Floor-Plan Completion Workflow  
**Supported Rules**:  
1. **Sequential Dependency**:  
   - `weld_endpoints` → `resolve_door_positions` → `trace_rooms` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `cut_openings` → `publish`.  
   - This order ensures wall networks are resolved before door positions, rooms are traced for slab boundaries, and wall solids are extruded before openings are cut.  
   - **Applicability**: Required for the recorded conditions (e.g., `assembled_plan`, `split_axes`, `wall_axes` in starting stock).  

2. **Final Publication Condition**:  
   - `publish` is valid **only when** `walls_with_openings`, `floor_slabs`, and `room_boundaries` are present.  
   - **Evidence**: Trajectory R16’s successful publication relied on these outputs (step 8).  

**Unresolved Cases**:  
- **Alternative Paths**: Could `build_wall_footprints` be deferred? The evidence does not rule this out, but the recorded trajectory prioritizes it after `trace_rooms`.  
- **Tool Reusability**: Tools like `split_intersections` or `calibrate_mosaic` are unused here; their absence may not invalidate the workflow but could introduce variability.  

**Caveats**:  
- This sequence is provisional and derived from a single successful trajectory (R16). Other orders might succeed or fail under different starting stocks or tool availability.  
- **Irreversible Failures**: If any step fails (e.g., missing inputs), the workflow cannot resume (per public instructions).  

**Cited Observations**:  
- Trajectory R16’s step 1–8 confirms the sequential dependencies and final publication.  
- All intermediate outputs (e.g., `wall_network`, `door_positions`, `wall_solids`) are explicitly generated in the recorded order.
</trajectory_skill>

<trajectory_skill id="R17">


### Skill: **Provisional Rule for Walls with Openings**  
**Supported Rule**: To produce `walls_with_openings`, the sequence **extrude_walls → resolve_door_positions → cut_openings** is required.  
**Applicability**: This rule applies when the target deliverable is `walls_with_openings` and the inventory lacks this output.  
**Unresolved Cases**:  
- **Untested Possibility**: Could `cut_openings` operate on non-solid walls (e.g., footprints)? The evidence rules this out, as `cut_openings` requires `wall_solids` (produced by `extrude_walls`).  
- **Alternative Explanation**: If `door_positions` are derived from `room_boundaries` (via `trace_rooms`), could that bypass `resolve_door_positions`? The trajectory does not include `trace_rooms`, so this remains untested.  

**Observations**:  
- Trajectory R17 failed to produce `walls_with_openings` because it skipped `extrude_walls` and `resolve_door_positions`, relying on `wall_axes` alone.  
- The `publish` step was invalid due to missing prerequisites, confirming that `walls_with_openings` is a mandatory artifact for submission.  

**Citation**: Trajectory R17 (step 4) rejected publication due to absence of `walls_with_openings`, validating the necessity of the full sequence.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
1. **Floor and Wall Construction Sequence:**  
   - `build_floor_slabs` must precede `build_wall_footprints` and `extrude_walls` to ensure floor slabs are available for subsequent wall operations.  
   - `extrude_walls` (generating `wall_solids`) must occur before `resolve_door_positions` and `cut_openings` to provide the necessary wall geometry for door placement and openings.  

2. **Door Integration Requirement:**  
   - `resolve_door_positions` (producing `door_positions`) is a prerequisite for `cut_openings` (producing `walls_with_openings`), as door positions define where openings are created.  

3. **Final Publication Dependency:**  
   - `publish` requires all intermediate outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, and `assembled_plan`) to be present in the inventory.  

**Applicability:**  
This sequence is valid for work orders with starting_stock including `assembled_plan`, `east_metric`, `room_boundaries`, `split_axes`, `wall_axes`, `wall_network`, and `west_metric`. It assumes the target deliverable (`complete_model`) requires fully constructed floors, walls with openings, and calibrated fragments.  

**Unresolved Cases:**  
- **Alternative Order of Wall Operations:**  
  - Could `split_intersections` or `weld_endpoints` be applied earlier to modify wall networks before extrusion? The trajectory does not test this, so it remains unverified.  
- **Exclusion of Wall Footprints:**  
  - The trajectory skips `build_wall_footprints` in favor of `wall_network` and `wall_axes`. Whether `wall_footprints` is redundant or optional depends on untested configurations.  

**Evidence-Based Exclusions:**  
- **No Reuse of Completed Tools:**  
  - Tools like `build_floor_slabs` and `extrude_walls` are single-use. Repeating them (e.g., rebuilding floors after walls) would void the candidate, as observed in the trajectory’s success.  
- **Calibration Independence:**  
  - `calibrate_east_sheet` and `calibrate_west_sheet` are not used in this workflow, indicating they are irrelevant for this instance’s target deliverable.  

**Caveats:**  
This skill applies to the specific instance (FP09, trajectory R18) and does not generalize to all scenarios. For example, workflows requiring `calibrate_mosaic` or `stitch_sheets` would differ.
</trajectory_skill>

<trajectory_skill id="R19">


### Skill: Completing the Floor-Plan Model  
**Supported Rule:** To deliver a complete model (`complete_model`), the workflow requires **extruding walls into solids** (`extrude_walls → wall_solids`), **cutting openings** (`cut_openings → walls_with_openings`), and **building floor slabs** (`build_floor_slabs → floor_slabs`) after assembling the plan and splitting axes. These steps are necessary to satisfy the target deliverable.  

**Observations:**  
- Trajectory `R19` failed at `publish` because the inventory lacked `wall_solids`, `walls_with_openings`, and `floor_slabs`.  
- The trajectory included `assembled_plan` and `split_axes` but omitted critical steps for walls and floors.  
- The `calibrate_mosaic` tool was unused, suggesting the assembled plan alone is insufficient for calibration.  

**Unresolved Cases:**  
- **Alternative Explanation:** The absence of `door_positions` (required for `cut_openings`) might imply unresolved door scheduling, but the trajectory did not attempt `resolve_door_positions`. This could be a missing step or an untested possibility.  
- **Rule Applicability:** The failure rules out skipping `extrude_walls` and `build_floor_slabs` for the target deliverable. However, the exact interplay between `split_axes`, `wall_network`, and `wall_solids` remains untested.  

**Applicability:** This skill applies when the inventory includes `assembled_plan` and `split_axes` but lacks wall solids, openings, or floors. It does not establish an "always" rule, as other workflows might differ.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill:  
**Sequence for Floor Slab Construction**  
To deliver floor slabs for enclosed rooms, the following steps are required in this instance:  
1. **Weld endpoints** to form a wall network (`wall_network`).  
2. **Trace rooms** to identify room boundaries (`room_boundaries`).  
3. **Build floor slabs** using the room boundaries.  

**Observations Establish:**  
- The trajectory successfully completes the task by executing `weld_endpoints`, `trace_rooms`, and `build_floor_slabs` in sequence.  
- The availability of `wall_network` (from `weld_endpoints`) and `room_boundaries` (from `trace_rooms`) is critical for `build_floor_slabs` to produce `floor_slabs`.  
- The starting_stock included `wall_axes` and `split_axes`, but these were not used, suggesting alternative workflows (e.g., using `split_intersections` or `extract_wall_axes`) are untested in this context.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Using `split_intersections` or `extract_wall_axes` to derive wall data instead of `weld_endpoints`.  
- **Ruled Out:** Skipping `trace_rooms` would leave no room boundaries, making `build_floor_slabs` impossible.  

**Alternative Explanations:**  
- The success of this sequence does not confirm it is the only valid method. Other workflows (e.g., using `room_boundaries` from a different source) might exist but were not explored in this instance.  
- The reliance on `wall_network` implies that endpoint welding is necessary for this particular configuration of wall data.  

**Applicability:**  
This skill applies to cases where `wall_network` and `room_boundaries` are required inputs for `build_floor_slabs`, as observed in this trajectory.
</trajectory_skill>