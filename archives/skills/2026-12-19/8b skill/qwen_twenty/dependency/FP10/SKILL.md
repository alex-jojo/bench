<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution via Wall Network Integration  
**Supported Rules**:  
1. **Sequence Dependency**: To resolve door positions (`door_positions`), the workflow requires prior calibration of the assembled plan (`metric_mosaic`), extraction of wall axes (`wall_axes`), splitting of axes at intersections (`split_axes`), and welding of endpoints into a wall network (`wall_network`). This sequence ensures geometric consistency for accurate door placement.  
2. **Prerequisite Inventory**: The starting stock must include `assembled_plan` and `source_sheets` to enable calibration and subsequent operations.  

**Applicability**:  
Valid when the target deliverable is `door_positions` and the initial inventory contains `assembled_plan` and `source_sheets`. The trajectory (R01) confirms this sequence works under these conditions.  

**Unresolved Cases**:  
- **Alternative Pathways**: The evidence does not rule out scenarios where `door_positions` might be derived without explicit axis splitting (`split_intersections`) or endpoint welding (`weld_endpoints`), though such paths are not tested here.  
- **Generalization**: This example does not establish a universal rule; other configurations (e.g., missing `metric_mosaic`) might invalidate the sequence.  

**Citations**:  
- Trajectory R01 observes `door_positions` is produced after `wall_network` (step 5), confirming the dependency.  
- No irreversible failures or voided candidates suggest the sequence is valid for this instance.  

**Note**: This skill is provisional and applies only to the recorded conditions. Alternative explanations remain possible without further testing.
</trajectory_skill>

<trajectory_skill id="R02">


### Skill: **Cut Openings After Extruding Walls**
**Supported Rule**: To produce `walls_with_openings`, the `cut_openings` tool must be applied after `extrude_walls` (which generates `wall_solids`). This sequence ensures wall solids are prepared for openings.  
**Applicability**: Required when the deliverable explicitly demands walls with scheduled openings.  
**Unresolved Case**: The trajectory failed to include `cut_openings`, leading to publication rejection. This confirms the necessity of the step but does not rule out alternative paths (e.g., if `walls_with_openings` could be derived from other tools not listed here).  
**Evidence**:  
- Trajectory `R02` lacked `cut_openings`, and `walls_with_openings` was absent from `available_outputs` at submission.  
- `cut_openings` is the sole tool producing `walls_with_openings` (per tool definitions).  
**Alternative Explanation**: If `walls_with_openings` could be generated via an unlisted tool or from `wall_solids` directly (without `cut_openings`), the failure might not definitively prove the rule. However, the tool definitions explicitly assign `cut_openings` as the producer.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill:  
**Sequence Rule for Floor Slab Construction**  
To produce `floor_slabs`, the following steps must be executed in order:  
1. **Split intersections** (`split_intersections`) to prepare wall axes for network formation.  
2. **Weld endpoints** (`weld_endpoints`) to create a coherent wall network (`wall_network`).  
3. **Trace rooms** (`trace_rooms`) to identify room boundaries (`room_boundaries`).  
4. **Build floor slabs** (`build_floor_slabs`) using the traced room boundaries.  

**Applicability**:  
This sequence is valid when the starting inventory includes `assembled_plan`, `metric_mosaic`, `source_sheets`, and `wall_axes`, but requires splitting axes and welding endpoints to derive `wall_network` before room tracing.  

**Unresolved Cases**:  
- If `wall_network` is already present (e.g., from prior processing), steps 1–3 may be skipped.  
- Alternative paths (e.g., using `wall_solids` directly) are not tested here.  

**Citation**:  
Trajectory `R03` demonstrates success with this sequence, but a single example does not confirm it as a universal rule. Other workflows might exist depending on inventory or task constraints.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: **Floor Slabs Construction as a Required Precondition for Complete Model Submission**

#### **Supported Rules**
1. **Necessity of Floor Slabs**: If the deliverable requires "room floors" (as stated in the work order), the `build_floor_slabs` tool must be executed to produce `floor_slabs` before submission.  
   - **Observation**: In trajectory R04, the publication was rejected despite completing all other steps (e.g., `walls_with_openings`, `room_boundaries`). The absence of `floor_slabs` in the final inventory (`available_outputs` after step 7 does not include `floor_slabs`) correlates with the rejection. This rules out the possibility that floor slabs are optional in this context.  

2. **Order Dependency**: The `build_floor_slabs` tool must be executed **before** `publish`, as it is a prerequisite for the "complete_model" deliverable.  
   - **Observation**: The trajectory omitted `build_floor_slabs`, and the rejection suggests that `floor_slabs` are explicitly required for acceptance.  

#### **Unresolved Cases**
- **Alternative Explanation**: The rejection might stem from other missing outputs (e.g., `wall_solids` or `door_positions`), but the trajectory confirms these were present. Thus, the absence of `floor_slabs` remains the most plausible cause.  
- **Generalization Limitation**: This rule applies only to instances where "room floors" are explicitly required (as in this case). A single example cannot confirm whether `build_floor_slabs` is universally mandatory or context-dependent.  

#### **Citations**
- **Trajectory**: R04 (instance FP10)  
- **Observation**: Publication rejection occurred despite all steps except `build_floor_slabs` being completed. The final `available_outputs` list excludes `floor_slabs`, aligning with the rejection.  

#### **Untested Possibility**
- **Floor Slabs as Optional**: The evidence rules out this possibility for the recorded conditions. The rejection explicitly ties to missing `floor_slabs`, not other factors.  

This skill emphasizes the critical role of `build_floor_slabs` in achieving the deliverable, while acknowledging the need for further validation in other contexts.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill:  
**Sequence for Creating Walls with Openings**  
To produce `walls_with_openings`, the following steps are required in this order:  
1. **Build wall footprints** (`build_wall_footprints`) to generate `wall_footprints`.  
2. **Extrude walls** (`extrude_walls`) using `wall_footprints` to create `wall_solids`.  
3. **Cut openings** (`cut_openings`) with `door_positions` (from starting stock) and `wall_solids` to yield `walls_with_openings`.  

---

### Observations Established:  
- **Necessity of Order**: The trajectory confirms that `extrude_walls` must precede `cut_openings` because `wall_solids` (a prerequisite for `cut_openings`) is only generated after extrusion.  
- **Dependency on Starting Stock**: The availability of `door_positions` in the starting stock allows `cut_openings` to proceed without additional steps.  
- **Success via Valid Path**: The sequence completes the task successfully, validating the workflow for this instance.  

---

### Distinguished Cases:  
- **Ruled Out**: Alternative paths (e.g., cutting openings before extrusion) are invalid because `wall_solids` is not available initially.  
- **Untested Possibility**: If `wall_solids` were pre-existing in the inventory, skipping `extrude_walls` might be viable. However, this instance’s starting stock does not include `wall_solids`, making such a path inapplicable here.  

---

### Alternative Explanations Preserved:  
- **Tool Variability**: Other tools (e.g., `weld_endpoints` or `split_intersections`) are not required here, as the trajectory does not involve them.  
- **Resource Constraints**: The limited work units (12) and calls (14) suggest the workflow prioritizes minimal steps, aligning with the observed sequence.  

This skill applies specifically to instances where `wall_solids` must be generated from `wall_footprints` and `door_positions` are pre-existing.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill: **Build Floor Slabs After Wall Network Completion**

#### **Supported Rules**
1. **Mandatory Step**: To fulfill the target of delivering floor slabs for every enclosed room, the `build_floor_slabs` tool must be executed **after** the `weld_endpoints` operation completes. This is inferred from the trajectory's failure to produce `floor_slabs` despite completing wall-related operations (`wall_network`).  
   - **Applicability**: Valid only when `wall_network` is present in the inventory and `floor_slabs` is required as the deliverable.  
   - **Evidence**: The trajectory (R06) completed `weld_endpoints` but skipped `build_floor_slabs`, leading to a publication rejection. This rules out the possibility of deriving `floor_slabs` from earlier outputs like `assembled_plan` or `metric_mosaic`.  

2. **Single-Use Constraint**: Repeating `build_floor_slabs` or using it with missing inputs (e.g., no `wall_network`) would void the candidate, as per the public instructions.  

#### **Unresolved Cases**
- **Alternative Path**: Could `floor_slabs` be generated indirectly via `calibrate_mosaic` or `stitch_sheets`? The evidence does not support this, as these tools produce calibration outputs, not structural elements.  
- **Tool Dependency**: The trajectory’s failure does not confirm whether `build_floor_slabs` requires additional inputs (e.g., room boundaries or door positions).  

#### **Citations**
- **Trajectory R06**: Steps 1–3 completed wall network operations but omitted `build_floor_slabs`, resulting in a rejected publication.  
- **Tool Constraints**: The `build_floor_slabs` tool is explicitly listed as producing `floor_slabs`, which is the required output for the work order.  

This skill is provisional and applies only to instances where the workflow includes wall network creation but lacks explicit floor slab generation.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: Resolving Door Positions Requires Explicit Tool Invocation  
**Supported Rules**:  
1. **Necessity of `resolve_door_positions`**: The deliverable "door_positions" is explicitly required by the work order, but none of the steps in trajectory R07 invoke the `resolve_door_positions` tool, which is the sole tool producing this output. This establishes that the tool must be called explicitly to fulfill the task.  
2. **Inventory Dependency**: The trajectory’s failure to include `resolve_door_positions` (despite having `assembled_plan`, `metric_mosaic`, and `wall_axes` in the inventory) confirms that the tool’s input dependencies are not sufficient on their own; the tool itself must be applied.  

**Untested Possibility**:  
- Could alternative tools (not listed in the public context) generate `door_positions`? **Rule Out**: The public toolset explicitly defines `resolve_door_positions` as the only producer of this output.  

**Alternative Explanations**:  
- The trajectory might have omitted `resolve_door_positions` due to a script error or misordered steps, but the evidence confirms the tool’s absence directly caused the publication rejection.  

**Applicability**: This rule applies to any work order requiring `door_positions` as a deliverable. It does not preclude scenarios where `resolve_door_positions` is redundant (e.g., if door positions are inferred from other outputs not listed here).  

**Citation**: Trajectory R07 (outcome: publication_rejected) rules out omitting `resolve_door_positions` when `door_positions` is required.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Wall Openings Require Extrusion Before Cutting  
**Supported Rules**:  
1. **Extrude Walls First**: To achieve `walls_with_openings`, wall solids (`wall_solids`) must be generated via `extrude_walls` before cutting openings.  
2. **Avoid Unnecessary Wall Footprints**: Building wall footprints (`build_wall_footprints`) is redundant if wall solids are already derived from other steps (e.g., `stitch_sheets`/`calibrate_mosaic`).  

**Observations from Trajectory R08**:  
- The failed attempt to call `build_wall_footprints` (step 6) resulted in a `candidate_void`, confirming it is incompatible with the target output `walls_with_openings` in this context.  
- Earlier steps produced `wall_network`, `split_axes`, and `metric_mosaic`, which are prerequisites for `extrude_walls` but not `build_wall_footprints`.  

**Unresolved Cases**:  
- **Alternative Path**: If wall footprints were required, `build_wall_footprints` might be valid in scenarios where `wall_solids` are not directly extruded. However, this instance rules out that possibility.  
- **Tool Dependency**: The failure does not confirm `build_wall_footprints` is universally invalid, only that it is unsuitable here due to missing dependencies (e.g., unprocessed wall axes).  

**Applicability**:  
This skill applies when the target is `walls_with_openings` and `wall_solids` are not already present. It explicitly excludes cases where `build_wall_footprints` is a valid intermediate step (e.g., for foundation planning).  

**Citation**: Trajectory R08 (step 6) demonstrates that `build_wall_footprints` voids the candidate, establishing its inapplicability for this instance.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Wall Extrusion and Opening Cuts for Complete Model  
**Supported Rules**:  
1. **Extrude Walls Before Openings**: To generate wall solids (`wall_solids`), the `extrude_walls` tool must be used prior to `cut_openings`. This ensures walls exist as solid geometry before openings are scheduled.  
2. **Door Position Resolution Dependency**: The `resolve_door_positions` output (`door_positions`) is a prerequisite for `cut_openings`, but it does not replace the need for `extrude_walls`.  

**Applicability**:  
- Valid in cases where `wall_solids` and `walls_with_openings` are required for `complete_model`.  
- Resolves the rejection in trajectory R09 by addressing missing steps: `extrude_walls` → `cut_openings`.  

**Unresolved Cases**:  
- **Alternative Path**: If `wall_solids` are already available externally, `cut_openings` could be applied directly. However, the evidence (trajectory R09) shows `wall_solids` was not produced, ruling out this possibility.  
- **Tool Order Ambiguity**: The sequence `extrude_walls` → `cut_openings` is inferred from the failure, but the rules do not explicitly mandate this order.  

**Citation**:  
- Trajectory R09’s publication rejection (step 7) confirms `complete_model` was missing `walls_with_openings`, which requires both `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`). The absence of `extrude_walls` in the steps invalidates the model.  

**Note**: This skill does not establish an absolute rule but identifies a critical dependency based on the observed failure.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Model Assembly Sequence  
**Supported Rules:**  
1. **Door Position Resolution First:** `resolve_door_positions` must precede `cut_openings` to locate openings in model coordinates.  
2. **Room Boundaries Define Scope:** `trace_rooms` generates `room_boundaries`, which is a prerequisite for `build_floor_slabs` to create floor slabs aligned with enclosed spaces.  
3. **Wall Network to Solids:** `weld_endpoints` (implicit via `wall_network`) and `extrude_walls` (from `wall_footprints`) are required to produce `wall_solids`, which are then modified by `cut_openings` to include door openings.  
4. **Calibration Dependency:** `metric_mosaic` (from `assembled_plan` and `source_sheets`) is a foundational output for subsequent steps, ensuring geometric consistency.  

**Applicability:**  
This sequence applies when starting stock includes `assembled_plan`, `split_axes`, `wall_axes`, `wall_network`, and `metric_mosaic`. The workflow assumes wall footprints and room boundaries are already derived from the plan.  

**Unresolved Cases:**  
- **Alternative Order for Walls:** Could `build_wall_footprints` be deferred if wall axes are derived from `split_axes`? The evidence does not rule this out, as `wall_footprints` is explicitly used in `extrude_walls`.  
- **Floor Slabs Dependency:** `build_floor_slabs` requires `room_boundaries`, but the trajectory assumes this is already available from `trace_rooms`. If `room_boundaries` were missing, `build_floor_slabs` would fail.  

**Cited Trajectory:**  
- **R10** demonstrates the sequence from `resolve_door_positions` to `publish`, with all intermediate outputs validated in `available_outputs`. The terminal `publication_accepted` confirms the workflow’s efficacy under these conditions.  

**Note:** This skill is context-specific to the instance’s starting stock and cannot generalize to scenarios lacking `assembled_plan` or `metric_mosaic`.
</trajectory_skill>

<trajectory_skill id="R11">


### Skill: Floor Slab Construction Sequence  
**Supported Rule**: To produce `floor_slabs`, the sequence `weld_endpoints → trace_rooms → build_floor_slabs` is required.  
- **Applicability**: Valid in this instance where `starting_stock` included `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`. The trajectory successfully generated `room_boundaries` via `trace_rooms` after `weld_endpoints` created `wall_network`, enabling `build_floor_slabs` to complete.  
- **Unresolved Cases**: Alternative methods (e.g., using `extract_wall_axes` or `resolve_door_positions` to derive room boundaries) remain untested in this context. The evidence does not rule out other workflows, but the observed success of this sequence establishes it as a valid path.  
- **Citation**: Trajectory `R11` (steps 1–3) demonstrates this sequence achieving the target output `floor_slabs` without conflicts.
</trajectory_skill>

<trajectory_skill id="R12">


### Skill: Wall Assembly with Openings  
**Supported Rule**: To produce `walls_with_openings`, the sequence `trace_rooms → build_wall_footprints → extrude_walls → cut_openings` is required.  
**Applicability**: This sequence is valid when starting stock includes `assembled_plan`, `door_positions`, `split_axes`, `wall_axes`, and `wall_network`. The `cut_openings` tool depends on `wall_solids` (from `extrude_walls`), which requires `wall_footprints` (from `build_wall_footprints`).  
**Unresolved Case**: The trajectory does not test whether `trace_rooms` or `split_intersections` could be omitted. While `room_boundaries` is generated by `trace_rooms`, the starting stock already includes `split_axes`, which might suggest alternative paths. However, the observed success rules out skipping `build_wall_footprints` or `extrude_walls` in this context.  
**Citation**: Trajectory `R12` confirms the sequence works with the given starting stock.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: Door Position Resolution Dependency  
**Supported Rule**: To deliver `door_positions`, the `resolve_door_positions` tool must be applied after `extrude_walls` to leverage `wall_solids` as input.  
**Applicability**: Valid when `wall_solids` exists in the inventory and `door_positions` is the required output.  
**Unresolved Case**: If `resolve_door_positions` is omitted, `door_positions` cannot be generated, leading to publication rejection (as observed in trajectory R13).  
**Evidence**: Trajectory R13 failed to produce `door_positions` because `resolve_door_positions` was never called, despite `wall_solids` being available post-step 5. This rules out alternative pathways for generating `door_positions` in this instance.  
**Alternative Explanation**: If `wall_solids` were absent, other tools (e.g., `cut_openings`) might hypothetically contribute, but the inventory confirms `wall_solids` was present.  
**Citation**: Trajectory R13 (steps 1–6), observation of missing `door_positions` at publication.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Room Boundaries First:** `trace_rooms` must precede `build_floor_slabs` to establish room boundaries for slab creation.  
2. **Wall Network Integration:** `wall_network` (from `weld_endpoints`) is a prerequisite for `extrude_walls` and `cut_openings`, ensuring consistent wall geometry.  
3. **Door Positioning Dependency:** `cut_openings` requires `door_positions` (from `resolve_door_positions`) and `wall_solids` (from `extrude_walls`).  
4. **Final Publication Condition:** `publish` is valid only when `floor_slabs`, `wall_solids`, and `walls_with_openings` are in the inventory.  

**Applicability:**  
This sequence applies to instances where the starting_stock includes `assembled_plan`, `door_positions`, `metric_mosaic`, `split_axes`, `wall_axes`, and `wall_network`.  

**Unresolved Cases:**  
- **Alternative Order:** Could `build_wall_footprints` be delayed until after `extrude_walls`? The evidence does not test this, but the current trajectory assumes wall footprints are foundational.  
- **Tool Redundancy:** Is `stitch_sheets` (which produces `assembled_plan`) redundant if `metric_mosaic` is already present? The trajectory includes `assembled_plan` in starting_stock, so its role is untested.  

**Cited Trajectory:**  
- **R14:** Observes successful completion via `trace_rooms → build_floor_slabs → build_wall_footprints → extrude_walls → cut_openings → publish`.  
- **Excluded Possibility:** Missing steps like `calibrate_east_sheet` or `calibrate_west_sheet` do not interfere, indicating they are not required for this specific deliverable.  

**Note:** This skill is context-specific to the given instance and cannot generalize to all workflows.
</trajectory_skill>

<trajectory_skill id="R15">


### Skill: **Floor Slab Construction Dependency**  
**Supported Rule**: To fulfill the work order requiring `floor_slabs`, the `build_floor_slabs` tool must be executed **after** `trace_rooms` and `extrude_walls` to ensure room boundaries and wall solids are available as prerequisites.  

**Applicability**:  
- **Required**: `trace_rooms` (to generate `room_boundaries`) and `extrude_walls` (to produce `wall_solids`) must complete before `build_floor_slabs`.  
- **Excluded**: The trajectory in **R15** failed because `floor_slabs` was never generated, proving that omitting `build_floor_slabs` invalidates the deliverable.  

**Unresolved Cases**:  
- **Alternative**: Could `floor_slabs` be derived from other tools (e.g., `calibrate_mosaic`)? No, as `metric_mosaic` does not produce floor slabs.  
- **Untested Possibility**: If `wall_network` or `split_axes` were used instead of `build_floor_slabs`, would that suffice? The evidence rules this out, as `floor_slabs` is explicitly required.  

**Citation**: Trajectory **R15** demonstrates that missing `build_floor_slabs` leads to publication rejection, confirming its necessity.
</trajectory_skill>

<trajectory_skill id="R16">


### Skill: **Cut Openings After Door Position Resolution**  
**Supported Rule**: To produce `walls_with_openings`, the step `cut_openings` must be executed **after** `resolve_door_positions` to ensure door positions are mapped to wall solids.  
**Applicability**: This rule applies when the target deliverable requires openings (e.g., doors) to be cut into walls, and `door_positions` is available as an intermediate output.  
**Unresolved Case**: The trajectory failed to include `cut_openings`, leading to a publication rejection. This confirms that omitting this step voids the deliverable, but it does not rule out alternative workflows (e.g., using different inputs) for future instances.  
**Evidence**:  
- Trajectory R16’s `available_outputs` after Step 8 lacked `walls_with_openings`, which is the required output.  
- `cut_openings` (the only tool producing `walls_with_openings`) was never executed.  
- `resolve_door_positions` (Step 4) was completed, but its output (`door_positions`) was not used to trigger `cut_openings`.  
**Alternative Explanation**: If `walls_with_openings` could be generated via another tool (not listed in the provided tools), this rule might not hold. However, the tools explicitly state `cut_openings` as the sole producer of this output.  
**Citation**: Trajectory R16 (Steps 1–8), observation of missing `walls_with_openings` at publication.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Cutting Openings Requires Resolving Door Positions First**  
**Supported Rules**:  
1. **Door Position Resolution Precedes Opening Cuts**: The `resolve_door_positions` tool must complete successfully before `cut_openings` can be applied. This is inferred from the trajectory's failure to produce `walls_with_openings`, a required component for `complete_model`.  
2. **Missing Intermediate Step**: The trajectory omitted `cut_openings`, which generates `walls_with_openings` (a prerequisite for final assembly). This explains the publication rejection despite having `wall_solids` and `door_positions`.  

**Observations**:  
- Trajectory R17 completed `resolve_door_positions` (Step 3) but skipped `cut_openings`, leaving `walls_with_openings` unproduced.  
- The `complete_model` deliverable requires `walls_with_openings` (per tool dependencies), which was absent at submission.  

**Untested Possibility**:  
- Could `cut_openings` be applied without `door_positions`? The evidence rules this out, as `door_positions` is a direct input to `cut_openings` (per tool descriptions).  

**Alternative Explanations**:  
- The failure might stem from an unlisted dependency (e.g., missing `wall_solids`), but the trajectory confirmed `wall_solids` was present.  
- The `publish` tool might reject incomplete artifacts, but the absence of `walls_with_openings` is the most direct cause.  

**Applicability**: This rule applies to workflows requiring door openings in walls, where `resolve_door_positions` and `cut_openings` must be sequential.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `extrude_walls` → `resolve_door_positions` → `cut_openings` is required. This is validated by trajectory **R18**, where these steps were executed in order, leading to the successful creation of `walls_with_openings` and publication.  

**Applicability**: This rule applies when the target output is `walls_with_openings` and the starting inventory includes `wall_network`, `wall_axes`, and `assembled_plan` (as in R18). The steps ensure wall solids are generated (`extrude_walls`), door positions are resolved (`resolve_door_positions`), and openings are cut (`cut_openings`).  

**Unresolved Case**: If `resolve_door_positions` is skipped, `cut_openings` cannot proceed, as evidenced by R18’s dependency chain. However, this does not rule out alternative workflows in different contexts (e.g., pre-defined openings).  

**Cited Evidence**: Trajectory R18’s steps 2–4 demonstrate the necessity of `extrude_walls` and `resolve_door_positions` as prerequisites for `cut_openings`. The terminal success confirms this sequence is valid for the recorded conditions.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Sequential Construction of Floor and Wall Elements with Door Openings

**Supported Rules:**  
1. **Order Dependency:**  
   - `build_floor_slabs` must precede `build_wall_footprints` and `extrude_walls` to ensure floor slabs are available for subsequent wall construction.  
   - `extrude_walls` (generating `wall_solids`) must occur before `resolve_door_positions` and `cut_openings` to provide the solid walls required for door openings.  
   - `resolve_door_positions` and `cut_openings` must be executed in sequence to translate door placements into physical openings.  

2. **Publishing Condition:**  
   - `publish` requires all artifacts (`floor_slabs`, `wall_solids`, `walls_with_openings`, `assembled_plan`, etc.) to be present in the inventory.  

**Applicability:**  
This sequence applies to work orders with starting_stock including `assembled_plan`, `metric_mosaic`, `room_boundaries`, `split_axes`, `wall_axes`, and `wall_network`. It assumes the target deliverable (`complete_model`) necessitates fully constructed floors, walls, and door openings.  

**Unresolved Cases:**  
- **Alternative Order:** Could `build_wall_footprints` be performed after `extrude_walls`? The evidence does not rule this out, but the observed trajectory prioritizes wall footprints before extrusion.  
- **Swapped Door Workflow:** If door positions are resolved without extruding walls first, would `cut_openings` still succeed? The trajectory’s success implies dependency on `wall_solids` for this step.  

**Cited Trajectory:**  
- **R19 (FP10):** The sequence of steps (build_floor_slabs → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → publish) was validated as functional.  

**Note:** This skill is provisional and applies only to instances with identical starting_stock and deliverable requirements. Variations in inputs or outputs may necessitate adjustments.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Wall Extrusion Precedes Opening Cuts  
**Supported Rule**: To produce walls_with_openings, **extrude_walls** must precede **cut_openings**. This ensures wall solids exist before openings are cut.  
**Applicability**: Valid when door_positions and wall_footprints are available, and the target requires walls_with_openings.  
**Observations**:  
- Trajectory R20 shows `extrude_walls` (step 3) generates `wall_solids`, which is a prerequisite for `cut_openings` (step 4) to produce `walls_with_openings`.  
- The sequence aligns with logical dependencies: walls must be extruded into solids before openings can be cut.  
**Unresolved Cases**:  
- If door_positions are incomplete or misaligned, `cut_openings` might fail, but this is not tested here.  
- Alternative workflows (e.g., using `wall_network` directly) are untested and not ruled out by this example.  
**Citation**: Trajectory ID `R20` confirms the order of `extrude_walls` → `cut_openings` for successful output.
</trajectory_skill>