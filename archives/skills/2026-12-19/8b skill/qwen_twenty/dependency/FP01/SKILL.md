<trajectory_skill id="R01">


### Skill: Resolving Door Positions Requires a Valid Wall Network  
**Supported Rule**:  
To produce `door_positions`, the `resolve_door_positions` tool requires the intermediate output `wall_network`. This dependency is confirmed by trajectory **R01**, where `wall_network` was generated via `weld_endpoints` (step 5) after prior steps (stitching sheets, extracting axes, splitting intersections). The successful publication of `door_positions` (step 6) directly depends on `wall_network` being available in the inventory.  

**Applicability**:  
This rule applies to work orders where `door_positions` is the target output and the `resolve_door_positions` tool is used. It assumes the presence of calibrated sheets (`east_metric`, `west_metric`) and an assembled plan (`assembled_plan`).  

**Unresolved Cases**:  
- **Alternative Path**: Could `door_positions` be generated without `wall_network` in other contexts? The evidence from R01 does not rule this out, as the trajectory only demonstrates one valid sequence.  
- **Missing Inputs**: If `wall_network` is absent, `resolve_door_positions` fails (as seen in R01’s step 6, where `wall_network` was critical).  

**Caveat**:  
This rule is provisional and derived from R01’s success. It does not establish a universal dependency but reflects the observed workflow for this instance.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill:  
**Sequence of Operations for Floor Slab Generation**  
- **Calibrate fragments** (`calibrate_east_sheet`, `calibrate_west_sheet`) to align drawings.  
- **Assemble the plan** (`stitch_sheets`) to merge fragments into a unified coordinate system.  
- **Extract and refine wall axes** (`extract_wall_axes`, `split_intersections`, `weld_endpoints`) to form a coherent wall network.  
- **Trace rooms** (`trace_rooms`) to identify room boundaries.  
- **Build floor slabs** (`build_floor_slabs`) using room boundaries and wall networks.  

---

### Observations Established:  
1. **Calibration and assembly** (`calibrate_east_sheet`, `stitch_sheets`) are prerequisites for aligning fragments into a unified plan.  
2. **Wall processing** (`extract_wall_axes`, `split_intersections`, `weld_endpoints`) is required to create a valid wall network (`wall_network`) before tracing rooms.  
3. **Room boundaries** (`room_boundaries`) are necessary for `build_floor_slabs` to generate floor slabs.  
4. The sequence ensures all intermediate outputs are available for subsequent steps, validating the workflow.  

---

### Distinguished Possibilities:  
- **Untested possibility**: Could `split_intersections` be performed before `extract_wall_axes`? The evidence does not address this, as the trajectory assumes `extract_wall_axes` first.  
- **Ruled out**: Skipping `trace_rooms` would prevent `build_floor_slabs` from executing, as `room_boundaries` is a required input.  

---

### Caveats:  
- A single successful trajectory does not confirm this sequence is the only valid path. Alternative orders (e.g., reordering wall processing steps) may also work if outputs remain available.  
- The skill applies to cases with two fragments (east/west) and requires calibration, but may not generalize to multi-fragment or non-calibratable scenarios.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: **Floor Slabs are a Required Component of the Complete Model**

#### **Supported Rules**  
1. **Necessity of Floor Slabs**: The `build_floor_slabs` tool must be executed before publication to satisfy the `complete_model` deliverable.  
   - **Observation**: In trajectory R03, the `floor_slabs` output was absent from the final inventory when `publish` was attempted. The `complete_model` requirement explicitly includes "room floors," which implies `floor_slabs` is a mandatory artifact.  
   - **Applicability**: This rule applies to all instances where the deliverable requires floor slabs (as indicated by the task description).  

2. **Order of Operations**: Building floor slabs must precede wall-related operations (e.g., `extrude_walls`, `cut_openings`) to ensure structural coherence.  
   - **Observation**: The trajectory omitted `build_floor_slabs`, yet proceeded to `extrude_walls` and `cut_openings`. This sequence may create a disconnected model, as walls without floors would lack foundational integration.  

#### **Unresolved Cases**  
- **Alternative Explanation**: Could `floor_slabs` be derived implicitly from other outputs (e.g., `assembled_plan`)?  
  - **Ruled Out**: The `assembled_plan` and other listed starting_stock items do not inherently include floor geometry. The absence of `floor_slabs` in the final inventory confirms it was not generated.  
- **Untested Possibility**: Might the `complete_model` accept partial components (e.g., walls with openings) without floors?  
  - **Evidence**: The publication rejection in R03 suggests the system enforces strict completeness. However, this cannot be generalized as an "always" rule without further validation.  

#### **Key Takeaway**  
The trajectory demonstrates that omitting `build_floor_slabs` directly caused the publication failure. Future tasks must explicitly include this step to ensure all required outputs are present.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill:  
**Rule**: To deliver walls with scheduled openings, the workflow must include `cut_openings` after resolving door positions (`resolve_door_positions`) and extruding walls (`extrude_walls`).  
**Applicability**: This rule applies when the required output is `walls_with_openings` and the inventory includes `door_positions` and `wall_solids`.  
**Unresolved Cases**: The trajectory does not test whether `cut_openings` is strictly necessary (e.g., could openings be inferred via alternative tools like `split_intersections`?).  

### Observations:  
1. **Established**: The trajectory failed to produce `walls_with_openings`, which is the required deliverable. The `publish` step was rejected due to missing artifacts.  
2. **Ruled Out**: The absence of `cut_openings` in the workflow directly correlates with the failure to generate `walls_with_openings`. This instance demonstrates that omitting this step voids the candidate deliverable.  
3. **Untested Possibility**: Could `walls_with_openings` be achieved without `cut_openings` (e.g., via `split_intersections` or `resolve_door_positions` alone)? The evidence does not address this.  

### Alternative Explanations:  
- The workflow might require `extrude_walls` before `cut_openings` (not tested here).  
- Missing intermediate outputs (e.g., `wall_solids`) could also prevent success, but the trajectory’s starting stock includes `wall_solids`.  

This single example does not establish a universal rule but highlights the critical role of `cut_openings` in this context.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence **extrude_walls → resolve_door_positions → cut_openings** is required.  
**Applicability**: This order ensures wall solids exist before determining openings and that door positions are resolved relative to the extruded walls.  
**Observations**:  
- Trajectory R05 successfully completes the task by following this sequence, producing `walls_with_openings` (Step 4).  
- `cut_openings` depends on `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
- The trajectory rules out alternative orders (e.g., resolving door positions before extruding walls) as they would leave dependencies unmet.  

**Unresolved Cases**:  
- If `door_positions` were pre-existing, could `resolve_door_positions` be skipped? The evidence does not address this.  
- Could `cut_openings` operate on non-extruded walls? The successful trajectory and tool dependencies rule this out.  

**Citation**: Trajectory R05 (Steps 2–4) validates the sequence as necessary for the deliverable.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill: Floor Slab Construction Dependency  
**Supported Rule**: The deliverable `floor_slabs` requires the `build_floor_slabs` tool to be executed **after** wall-related operations (e.g., `extrude_walls`, `cut_openings`, or `resolve_door_positions`) that establish spatial boundaries.  
**Applicability**: This rule applies when the inventory lacks `floor_slabs` and the target deliverable explicitly requires it.  
**Unresolved Cases**:  
- The trajectory does not confirm whether `build_floor_slabs` depends on `wall_network` or `room_boundaries` (steps like `trace_rooms` or `weld_endpoints` were not executed).  
- The failure to call `build_floor_slabs` directly rules out its completion in this instance, but does not preclude its necessity in other workflows.  
**Evidence**:  
- Trajectory `R06` failed publication because `floor_slabs` was absent from `available_outputs` (step 4).  
- All prior steps (calibration, sheet stitching, wall axes extraction) did not produce the required deliverable, confirming `build_floor_slabs` was omitted.  
**Alternative Explanations**:  
- Missing intermediate outputs (e.g., `wall_solids`, `door_positions`) might prevent `build_floor_slabs` from succeeding, but this is not tested here.  
- The `publish` tool’s rejection could also stem from incomplete calibration (`metric_mosaic` not present), though the target explicitly requires `floor_slabs`.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: Door Position Resolution Dependency  
**Supported Rule**: To produce `door_positions`, the tool `resolve_door_positions` must be applied **after** `cut_openings` generates `walls_with_openings`.  
**Applicability**: This rule applies when the target deliverable is `door_positions` and the inventory lacks `walls_with_openings` or `door_positions`.  
**Unresolved Case**: The trajectory in **R07** skipped `cut_openings` and `resolve_door_positions`, leading to a failed publication. This does not confirm a universal "always" rule but highlights a necessary sequence in this instance.  
**Alternative Explanation**: If `walls_with_openings` were already present (e.g., from prior steps not recorded), `resolve_door_positions` could be applied directly. However, the observed inventory in **R07** lacked `walls_with_openings`, ruling out this possibility.  
**Citation**: Trajectory **R07** (steps 1–5) shows `door_positions` was never generated, while `walls_with_openings` was absent from available outputs.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: Wall Extrusion and Opening Cuts are Required for Complete Model  
**Supported Rules**:  
1. **Extrude Walls Before Door Resolution**: To generate `walls_with_openings`, `extrude_walls` (producing `wall_solids`) must precede `cut_openings` and `resolve_door_positions`. The trajectory omitted `extrude_walls`, leaving `wall_solids` missing, which invalidated `walls_with_openings` and `door_positions` (as observed in the rejected publication).  
2. **Sequential Dependency**: `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `extrude_walls` → `cut_openings` → `resolve_door_positions` → `trace_rooms` → `build_floor_slabs` → `publish` is the required order. Deviating from this (e.g., skipping `extrude_walls`) breaks the chain.  

**Unresolved Cases**:  
- **Alternative Path**: Could `resolve_door_positions` or `trace_rooms` be executed without `walls_with_openings`? The evidence rules this out, as `door_positions` depends on `walls_with_openings` (missing in the trajectory).  
- **Tool Reuse**: Could `wall_solids` be reused from a prior instance? No, as the problem states "each processing operation that produced a listed output has already run and cannot be repeated."  

**Observations**:  
- Trajectory R08 failed at `publish` due to missing `walls_with_openings` (required for `door_positions` and `complete_model`).  
- `extrude_walls` and `cut_openings` were omitted, violating the dependency chain.  

**Applicability**: This rule applies to all instances requiring wall solids with openings. Untested cases include scenarios where wall footprints (`wall_footprints`) are pre-existing, but the evidence here rules out skipping extrusion.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Completion Workflow  
**Supported Rule**: To deliver a complete floor-plan model, the following sequence is required:  
1. **Build wall footprints** (`build_wall_footprints`) → 2. **Extrude walls** (`extrude_walls`) → 3. **Resolve door positions** (`resolve_door_positions`) → 4. **Cut openings** (`cut_openings`) → 5. **Trace rooms** (`trace_rooms`) → 6. **Build floor slabs** (`build_floor_slabs`) → 7. **Publish** (`publish`).  

**Applicability**: This order ensures walls are solidified before openings are cut, rooms are defined post-openings, and floors are finalized last. The trajectory (R09) confirms this sequence as critical for the deliverable.  

**Unresolved Cases**:  
- **Calibration steps** (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`) are absent here, though their absence does not invalidate their potential use in other instances.  
- **Alternative tool use**: The trajectory skips `split_intersections` and `weld_endpoints`, which are not required for this workflow, but their omission does not rule out their necessity in different configurations.  

**Observations**:  
- The trajectory (R09) successfully completes the task by strictly following the above sequence, with all intermediate outputs (e.g., `wall_solids`, `walls_with_openings`, `room_boundaries`) generated in order.  
- The final `publish` step is valid only after all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are in the inventory.  

**Caveat**: This rule applies to the recorded conditions (e.g., starting_stock with `assembled_plan`, `wall_network`, and `source_sheets`). Variations in starting inventory or deliverable requirements may necessitate adjustments.
</trajectory_skill>

<trajectory_skill id="R10">


### Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Extrude Walls First**: `extrude_walls` must precede `cut_openings` to generate `wall_solids`, which are required for creating `walls_with_openings`.  
2. **Door Position Resolution**: `resolve_door_positions` must follow `extrude_walls` to ensure door openings are mapped to existing wall solids.  
3. **Room Boundaries After Walls**: `trace_rooms` depends on `wall_solids` and `walls_with_openings` to define room boundaries.  
4. **Floor Slabs Final Step**: `build_floor_slabs` is executed after all structural elements (walls, openings, rooms) are resolved to finalize the model.  
5. **Publication Dependency**: `publish` requires all outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`) from the starting_stock and intermediate steps.  

**Observations**:  
- Trajectory R10 (FP01) validates this sequence, with each step producing required inputs for subsequent tools.  
- The starting_stock includes `assembled_plan`, `wall_network`, and `split_axes`, which are prerequisites for wall extrusion and room tracing.  

**Untested Possibilities**:  
- Could `trace_rooms` be reordered before `cut_openings`? The evidence does not rule this out, but the observed success relies on walls being fully defined before room boundaries.  
- Could `calibrate_mosaic` or `stitch_sheets` be used instead of `assembled_plan`? The starting_stock explicitly includes `assembled_plan`, making this irrelevant here.  

**Ruled Out Cases**:  
- Repeating `extrude_walls` after `wall_solids` is created would void the candidate (per tool rules).  
- Skipping `resolve_door_positions` would prevent `cut_openings` from executing, as door positions are a required input.  

**Applicability**: This sequence applies to instances with starting_stock containing `assembled_plan`, `wall_network`, and `split_axes`, and requiring a complete model with structural and spatial elements. Alternative workflows may exist but are not validated here.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: **Wall Openings Require Extruded Wall Solids**

**Supported Rules:**  
1. **Extrusion Precedes Openings:** To produce `walls_with_openings`, the intermediate output `wall_solids` (from `extrude_walls`) must exist. This is evidenced by the trajectory's failure to include `extrude_walls` or `cut_openings` in the workflow, resulting in the absence of `walls_with_openings` at submission.  
2. **Calibration and Stitching Alone Insufficient:** Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching them (`stitch_sheets`) generate `assembled_plan` but do not address wall geometry. This aligns with the rejection of the final `publish` step, as the required output `walls_with_openings` was never created.  

**Unresolved Cases:**  
- **Alternative Pathways:** It remains untested whether `walls_with_openings` could be generated without `wall_solids` (e.g., via direct modeling). However, the tool `cut_openings` explicitly requires `wall_solids` as input, ruling out this possibility in this instance.  
- **Dependency Order:** The trajectory does not confirm whether `extract_wall_axes` or `resolve_door_positions` are prerequisites for `cut_openings`, but their absence here does not invalidate the core rule about `wall_solids`.  

**Citation:**  
- **Trajectory R11** (FP01): The missing `extrude_walls` and `cut_openings` steps directly caused the publication rejection, confirming the necessity of `wall_solids` for `walls_with_openings`.  
- **Tool Constraints:** The `cut_openings` tool’s dependency on `wall_solids` (as per its description) invalidates alternative explanations for the failure.  

**Applicability:**  
This rule applies to workflows requiring `walls_with_openings` as a deliverable. It does not preclude other scenarios where `wall_solids` might be bypassed, but in this instance, the evidence definitively rules out such alternatives.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill:  
**"To generate floor slabs, trace rooms to establish room boundaries as a prerequisite."**  

#### Observations:  
1. **Established Rule**: The trajectory successfully built `floor_slabs` after tracing rooms via `trace_rooms`, producing `room_boundaries`. This sequence is critical for the deliverable, as `floor_slabs` requires room boundaries to define enclosed spaces.  
2. **Applicability**: The workflow assumes that `trace_rooms` is necessary to derive room boundaries, which are then used by `build_floor_slabs`. This aligns with the observed success in trajectory R12.  
3. **Untested Possibility**: Alternative methods to derive room boundaries (e.g., using `split_axes` or `wall_network` directly) might exist but are not explored here. The evidence does not confirm or refute their validity.  
4. **Ruled Out**: The trajectory explicitly uses `trace_rooms` and does not attempt other pathways (e.g., bypassing room boundaries). Repeating `trace_rooms` or skipping it would violate single-use constraints, invalidating the workflow.  

#### Reservations:  
- **Alternative Explanations**: While `trace_rooms` is the only method tested, other tools like `split_intersections` or `weld_endpoints` could theoretically contribute to room boundaries. However, the observed success in R12 does not validate these alternatives.  
- **Generalization Caution**: This skill applies to the recorded conditions (e.g., the specific drawing fragments and tools available in R12). It cannot be assumed to work universally without further testing.  

#### Citation:  
- Trajectory R12 demonstrates that `trace_rooms` → `build_floor_slabs` is a valid sequence. Observations from steps 5–7 confirm this dependency.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: Resolve Door Positions After Wall Network Formation  
**Supported Rule**: To deliver door positions, the `resolve_door_positions` tool must be used after `weld_endpoints` and `split_intersections` to ensure wall axes and network are fully resolved.  
**Applicability**: This rule applies when the target output is `door_positions` and the inventory includes `split_axes`, `wall_network`, or `wall_axes`.  
**Unresolved Case**: If `resolve_door_positions` is missing from the inventory, the task cannot complete, as no other tool produces `door_positions`.  
**Evidence**: Trajectory R13 failed to call `resolve_door_positions`, leaving `door_positions` absent when `publish` was invoked. The available outputs after step 4 included `wall_network` but not `door_positions`, confirming the necessity of the missing tool.  
**Alternative**: The `stitch_sheets` or `calibrate_mosaic` tools could theoretically align fragments, but they do not generate door positions.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Sequential Processing for Wall Openings

**Supported Rules:**  
1. **Axis Preparation:** `extract_wall_axes` → `split_intersections` → `weld_endpoints` are prerequisites for constructing wall footprints and solids. This sequence ensures wall axes are resolved before extrusion.  
2. **Door Position Integration:** `resolve_door_positions` must precede `cut_openings` to align openings with model coordinates.  
3. **Mandatory Order:** The trajectory confirms that `assembled_plan` (from `stitch_sheets`) and `source_sheets` are foundational inputs, while `walls_with_openings` requires all prior steps (e.g., `wall_solids`, `door_positions`).  

**Applicability:**  
This sequence applies to instances where walls must be extruded, openings resolved, and calibrated fragments (e.g., `east_metric`, `west_metric`) integrated.  

**Unresolved Cases:**  
- **Alternative Order:** Could `build_wall_footprints` be performed before `extrude_walls`? The evidence does not rule this out, but the trajectory assumes `extrude_walls` is required first.  
- **Redundancy:** Is `split_intersections` always necessary? The trajectory’s success depends on it, but other workflows might bypass it if axes are already unambiguous.  

**Citation:**  
Trajectory R14 (FP01) demonstrates the sequence’s validity, but no single step establishes universal rules. The workflow assumes `assembled_plan` and calibrated sheets (`east_metric`, `west_metric`) are always available as starting stock.
</trajectory_skill>

<trajectory_skill id="R15">


### Skill: **Floor Slabs Require Wall Solids as a Prerequisite**  
**Supported Rules:**  
- **`build_floor_slabs` must be executed after `wall_solids` is produced** to generate the required `floor_slabs` output.  
- **`floor_slabs` is a mandatory deliverable** for the task, and its absence in the final inventory directly caused the publication rejection.  

**Applicability:**  
This rule applies when the target deliverable is `floor_slabs` and the inventory includes `wall_solids` but not `floor_slabs`. The trajectory (R15) demonstrates that omitting `build_floor_slabs` leads to task failure.  

**Unresolved Cases:**  
- **Alternative pathway:** Could `floor_slabs` be generated without `wall_solids` in other contexts? The evidence does not rule this out, as this instance only tests one workflow.  
- **Dependency ambiguity:** If `wall_solids` is not present, is `build_floor_slabs` still required? The trajectory does not address this scenario.  

**Observations:**  
- Step 4 produces `wall_solids`, but `build_floor_slabs` is never invoked.  
- The final inventory lacks `floor_slabs`, confirming it as a required output.  
- The publication rejection explicitly ties to missing `floor_slabs`.  

**Caveat:**  
A single trajectory cannot confirm an "always" rule. Other workflows might bypass `build_floor_slabs` if alternative tools (e.g., `calibrate_mosaic`) indirectly enable floor slab generation.
</trajectory_skill>

<trajectory_skill id="R16">


### Skill: **Door Position Resolution Depends on Wall Network Formation**

**Supported Rules:**  
In the context of resolving door positions (`resolve_door_positions`), the trajectory demonstrates that **splitting intersections** (`split_intersections`) and **welding endpoints** (`weld_endpoints`) must precede this step. These actions generate `split_axes` and `wall_network`, respectively, which are inferred as prerequisites for locating door positions in model coordinates. The successful completion of the work order (R16) confirms that this sequence is valid for the recorded conditions.

**Applicability:**  
This rule applies when the target deliverable is `door_positions` and the starting inventory includes `wall_axes` (from `split_intersections`) and other foundational outputs like `assembled_plan` or `wall_solids`. It is specific to the instance where `resolve_door_positions` was executed after `split_intersections` and `weld_endpoints`.

**Unresolved Cases:**  
- **Alternative Explanation:** The `resolve_door_positions` tool might not strictly require `wall_network` in all scenarios. This trajectory’s success does not rule out the possibility of resolving door positions independently in other contexts.  
- **Untested Possibility:** If `wall_network` is absent, could `resolve_door_positions` still succeed via alternative dependencies (e.g., `wall_axes` alone)? The evidence here does not address this, as the trajectory assumes `wall_network` was necessary.  

**Citation:**  
Trajectory R16 (FP01) shows `resolve_door_positions` was executed after `split_intersections` and `weld_endpoints`, producing `door_positions` as the final deliverable. This sequence is critical for the instance’s success.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill:  
**Rule**: To produce `walls_with_openings`, the steps `extrude_walls` (to generate `wall_solids`) and `cut_openings` (to create openings) must be executed in sequence.  

**Applicability**: This rule applies when the target deliverable is `walls_with_openings`, and the inventory lacks this output. The trajectory demonstrates that omitting these steps leads to a failed publication.  

**Observations**:  
- The trajectory failed to produce `walls_with_openings` because the required steps (`extrude_walls` → `cut_openings`) were skipped.  
- The available outputs at publication included `split_axes`, `wall_axes`, and calibrated sheets, but not `wall_solids` or `walls_with_openings`.  
- The `cut_openings` tool requires `wall_solids` as input, which was never generated in this instance.  

**Untested Possibility**:  
- Could `walls_with_openings` be generated without `extrude_walls` (e.g., via an alternative tool not listed in the inventory)?  
- **Ruled Out**: The provided tools only include `extrude_walls` as the source for `wall_solids`, which is a prerequisite for `cut_openings`.  

**Alternative Explanations**:  
- The failure might stem from missing steps (e.g., `trace_rooms` or `build_wall_footprints`) that indirectly affect wall modeling, but the evidence does not confirm this.  
- The `stitch_sheets` and `split_intersections` steps, while necessary for plan alignment, do not contribute to the wall-opening process.  

**Note**: This single instance does not establish an "always" or "never" rule. Other trajectories might involve different dependencies or workflows.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Wall Openings Workflow  
**Supported Rules:**  
1. **Sequence Dependency:** To achieve `walls_with_openings`, the following steps must be executed in order:  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
   - This sequence ensures wall solids (`wall_solids`) are prepared with resolved door positions (`door_positions`) before cutting openings.  

2. **Intermediate Outputs Required:**  
   - `split_axes` (from `split_intersections`) and `wall_network` (from `weld_endpoints`) are prerequisites for `build_wall_footprints`.  
   - `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) are mandatory inputs for `cut_openings`.  

**Applicability:**  
Valid for trajectories where starting_stock includes `assembled_plan`, `wall_axes`, and calibration outputs (`east_metric`, `west_metric`).  

**Unresolved Cases:**  
- **Alternative Path:** Could `resolve_door_positions` be executed before `extrude_walls`? The evidence does not test this permutation.  
- **Missing Inputs:** If `wall_solids` were absent, `cut_openings` would fail, but this scenario is not observed in the trajectory.  

**Citation:**  
Trajectory R18 (FP01) confirms this workflow succeeds with the given starting_stock. No irreversible failures occurred, and the final `walls_with_openings` was accepted via `publish`.  

**Note:** This skill is provisional; other sequences or starting conditions may yield different outcomes.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Completing a Floor-Plan Model  
**Supported Rules:**  
1. **Calibration and Assembly:** Calibrate both east and west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`), then stitch them into an assembled plan (`stitch_sheets`). This establishes a unified coordinate system for subsequent operations.  
2. **Wall Network Construction:** Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to form a coherent wall network (`wall_network`). This ensures walls are connected and geometrically consistent.  
3. **Missing Components for Completion:** The `complete_model` deliverable requires additional steps not executed in the trajectory:  
   - **Build floor slabs** (`build_floor_slabs`) to create room floors.  
   - **Extrude walls** (`extrude_walls`) into full-height solids.  
   - **Cut openings** (`cut_openings`) for door positions, which depend on resolved door positions (`resolve_door_positions`).  
   - **Trace rooms** (`trace_rooms`) to define room boundaries and ensure all spatial elements are accounted for.  

**Observations:**  
- The trajectory successfully generated `assembled_plan`, `wall_network`, and related outputs but omitted critical steps for finalizing the model.  
- The `publish` step failed because the required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, `room_boundaries`) were absent.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `metric_mosaic` (from `calibrate_mosaic`) have replaced some calibration steps? The evidence rules this out, as the trajectory used `stitch_sheets` instead.  
- **Alternative Explanation:** The failure might stem from missing `resolve_door_positions` before `cut_openings`, but the trajectory did not attempt this sequence.  

**Applicability:** This skill applies to instances where the starting stock includes source sheets and metric calibrations but lacks steps for floor construction, wall extrusion, and room tracing.
</trajectory_skill>

<trajectory_skill id="R20">


### Skill: Floor Slab Construction Sequence  
**Supported Rule**: To deliver `floor_slabs`, the sequence `weld_endpoints → trace_rooms → build_floor_slabs` is required.  
- **Applicability**: Valid when `wall_network` (from `weld_endpoints`) and `room_boundaries` (from `trace_rooms`) are prerequisites for `build_floor_slabs`.  
- **Observations**:  
  - Trajectory `R20` confirms this sequence works: `weld_endpoints` produces `wall_network`, enabling `trace_rooms` to generate `room_boundaries`, which then allows `build_floor_slabs` to create `floor_slabs` (step 3).  
  - The starting stock included `wall_axes` and `split_axes`, but `wall_network` was explicitly generated via `weld_endpoints`, indicating it is a necessary intermediate step.  
- **Unresolved Case**: If `wall_network` is already present (e.g., from prior steps), could `trace_rooms` be skipped? The evidence does not test this, so it remains an alternative explanation.  
- **Excluded Possibility**: Skipping `weld_endpoints` would fail, as `trace_rooms` requires `wall_network` (observed in `R20`).  

**Citation**: Trajectory `R20` (steps 1–3) validates the sequence, while the final `publish` confirms `floor_slabs` meets the target.
</trajectory_skill>