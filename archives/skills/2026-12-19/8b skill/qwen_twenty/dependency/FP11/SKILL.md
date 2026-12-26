<trajectory_skill id="R01">


### Provisional Skill: **Floor Slabs Require Room Boundaries**

**Supported Rules:**  
- **floor_slabs** can only be produced if **room_boundaries** are present in the inventory.  
- The sequence of operations to generate **room_boundaries** (e.g., `trace_rooms` after `weld_endpoints`, `split_intersections`, and `extract_wall_axes`) is necessary for completing the work order.  

**Observations from Trajectory R01:**  
1. **room_boundaries** were generated in step 6 via `trace_rooms`, and **floor_slabs** were built in step 7 using `build_floor_slabs`.  
2. The inventory before step 7 included **room_boundaries**, confirming it as a prerequisite for **floor_slabs**.  
3. Earlier steps (e.g., `stitch_sheets`, `extract_wall_axes`, `split_intersections`, `weld_endpoints`) established the wall network and plan alignment required for room tracing.  

**Untested Possibilities:**  
- Could **floor_slabs** be generated without **room_boundaries** in other contexts? (Not ruled out here.)  
- Might alternative workflows (e.g., direct slab placement) bypass **room_boundaries**? (Evidence does not address this.)  

**Evidence Rules Out:**  
- **floor_slabs** cannot be produced without **room_boundaries** in this instance.  
- The workflow depends on sequential processing of wall data (axes → intersections → network → rooms) to enable slab creation.  

**Applicability:**  
This rule applies to work orders requiring **floor_slabs** as a deliverable, provided the starting inventory includes **east_metric** and **source_sheets** (as in R01).  

**Caveats:**  
A single trajectory cannot confirm universal rules. Other instances might involve different dependencies (e.g., direct slab extrusion without room tracing).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: **Floor Slabs Construction as a Required Precondition for Model Completion**

#### **Supported Rules**  
1. **Necessity of `build_floor_slabs`**:  
   The trajectory's failed publication (`publish` step 7) indicates that the `complete_model` deliverable was incomplete. The `floor_slabs` output, required for the final model, was never generated. This establishes that `build_floor_slabs` must be executed before `publish` to satisfy the work order's target.  

2. **Dependency Chain**:  
   The sequence of steps (welding endpoints, tracing rooms, extruding walls, resolving door positions, cutting openings) completes wall-related components but omits floor slabs. This implies a missing dependency: `build_floor_slabs` must precede `publish` to ensure all structural elements (floors and walls) are present.  

#### **Unresolved Cases**  
- **Alternative Explanation**: The `complete_model` might theoretically be achievable without `floor_slabs`, but the rejection of `publish` in this instance rules out this possibility under the recorded conditions.  
- **Untested Possibility**: If `floor_slabs` were already present in `starting_stock`, the trajectory might have succeeded. However, the evidence confirms `floor_slabs` was not available, making this scenario invalid.  

#### **Applicability**  
This rule applies to instances where the `complete_model` deliverable requires both wall solids (`wall_solids`) and floor slabs (`floor_slabs`). It does **not** apply to cases where floor slabs are explicitly excluded or replaced by alternative floor representations.  

#### **Citation**  
Trajectory `R02` (FP11) observes that `floor_slabs` were absent from `available_outputs` at publication, directly correlating with the failed `publish` step. This confirms the necessity of `build_floor_slabs` as a missing precondition.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Resolving Door Positions Requires Sequential Wall and Room Processing

**Supported Rules:**  
1. **Calibration of Fragments:** To resolve door positions, both east and west fragments must be calibrated (`calibrate_east_sheet`, `calibrate_west_sheet`) to produce `east_metric` and `west_metric`.  
   - *Applicability:* Confirmed in trajectory R03, where `calibrate_east_sheet` was executed despite `west_metric` being in starting_stock.  
   - *Evidence:* The `assembled_plan` (step 2) depends on both calibrated fragments.  

2. **Stitching and Wall Network Formation:**  
   - `stitch_sheets` (step 2) and subsequent wall processing (`extract_wall_axes`, `split_intersections`, `weld_endpoints`, `trace_rooms`) are prerequisites for `resolve_door_positions`.  
   - *Applicability:* Trajectory R03 explicitly follows this sequence, producing `wall_network` and `room_boundaries` before resolving door positions.  

3. **Door Position Resolution Dependency:**  
   - `resolve_door_positions` (step 7) requires `room_boundaries` and `wall_network` as inputs.  
   - *Evidence:* The `door_positions` output is only available after these steps in the trajectory.  

**Unresolved Cases:**  
- **Alternative Path:** Could `resolve_door_positions` bypass wall/room processing if door locations are directly derivable from `assembled_plan`?  
  - *Evidence Rules Out:* Trajectory R03’s success depends on prior wall/room steps, implying these are necessary. However, this does not preclude alternative workflows in different contexts.  

**Caveats:**  
- This sequence is validated in R03 but may not generalize to all instances (e.g., if `assembled_plan` already contains door data).  
- Reordering steps (e.g., skipping `trace_rooms`) would void the workflow, as seen in the irreversible failure rule.  

**Skill Summary:**  
To deliver `door_positions`, calibrate both fragments, stitch sheets, extract and process walls/rooms, then resolve door positions. This sequence is validated in R03 but remains context-dependent.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Wall Openings Require Extrusion and Cutting  
**Supported Rules**:  
1. **Extrude walls** to generate `wall_solids` before cutting openings.  
   - **Applicability**: Missing in trajectory R04; `wall_solids` is not produced, preventing `cut_openings` (required for `walls_with_openings`).  
   - **Observation**: Trajectory R04 skips `extrude_walls` and `cut_openings`, leading to publication rejection.  

2. **Door positions** (`door_positions`) are resolved independently of wall openings.  
   - **Applicability**: `resolve_door_positions` is executed but does not depend on `walls_with_openings`.  
   - **Observation**: `door_positions` is available in the inventory before publication, indicating no direct link to the missing output.  

**Unresolved Cases**:  
- **Alternative pathway**: Could `walls_with_openings` be generated without `wall_solids`?  
  - **Ruled out**: No tool in the inventory produces `walls_with_openings` directly. `cut_openings` explicitly requires `wall_solids` as input.  
- **Untested possibility**: Could `assembled_plan` or `source_sheets` implicitly encode openings?  
  - **Evidence**: Trajectory R04’s `assembled_plan` is present but not used to derive openings, and `source_sheets` are not processed further.  

**Conclusion**: The failure in R04 confirms that `extrude_walls` → `cut_openings` is mandatory. Other steps (e.g., `trace_rooms`, `resolve_door_positions`) are orthogonal. Future tasks must ensure `wall_solids` is generated before attempting openings.
</trajectory_skill>

<trajectory_skill id="R05">


### Skill: Dependency Chain for Wall Openings  
**Supported Rule**: To produce `walls_with_openings`, the intermediate outputs `wall_solids` and `door_positions` must be available. This requires prior execution of `extrude_walls` and `resolve_door_positions`, respectively.  
**Applicability**: Valid in this instance (trajectory R05) where starting_stock lacked `wall_solids` and `door_positions`.  
**Unresolved Cases**: If `door_positions` were already present in starting_stock, `resolve_door_positions` could be omitted.  
**Observations**:  
- Trajectory R05 confirms that `cut_openings` succeeded only after `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) were available.  
- The sequence `extrude_walls → resolve_door_positions → cut_openings` is critical here, as skipping any step would leave a required input missing.  
**Tested Possibility**: The dependency chain is necessary in this case.  
**Rule Exclusion**: The evidence rules out alternative paths (e.g., using `build_wall_footprints` directly for openings).  
**Caveat**: This rule applies to this instance; other workflows might vary based on starting_stock.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Resolving Door Positions Requires Wall Axes and Assembled Plan**

#### **Established Observations**  
The trajectory (R06) demonstrates that calibrating fragments (`calibrate_west_sheet`), stitching sheets (`stitch_sheets`), and extracting wall axes (`extract_wall_axes`) are prerequisites for publication. However, the **`door_positions`** output—required for the deliverable—was absent when `publish` was invoked. The available outputs at failure included `assembled_plan` and `wall_axes`, but not `door_positions`. This confirms that **`resolve_door_positions`** must be executed after `extract_wall_axes` and `stitch_sheets` to produce the required output.  

#### **Untested Possibility vs. Ruled-Out Cases**  
- **Untested possibility**: Could `door_positions` be derived from `assembled_plan` alone without explicitly resolving them?  
  - **Uncertain**: The trajectory does not test this. The failure to publish may stem from missing `door_positions`, but alternative workflows (e.g., deriving positions from `assembled_plan` via another tool) remain unexplored.  
- **Ruled out**: The absence of `door_positions` in the inventory at publication time definitively invalidates the possibility of completing the deliverable without this output.  

#### **Applicability and Limitations**  
This skill applies when the target deliverable requires `door_positions`, and the workflow includes `assembled_plan` and `wall_axes`. However, it does **not** establish that `resolve_door_positions` is always mandatory (e.g., in cases with no doors). A single failure does not confirm an "always" rule.  

#### **Citation**  
Trajectory R06 (step 4) shows publication rejection due to missing `door_positions`, confirming the necessity of `resolve_door_positions` in this context.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill:  
**Sequence of Calibration and Assembly Precedes Floor Slab Construction**  
- **Supported Rule**: Calibration of fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching sheets (`stitch_sheets`) are prerequisites for extracting wall axes (`extract_wall_axes`), which is a prerequisite for generating floor slabs (`build_floor_slabs`).  
- **Observations**:  
  - In trajectory R07, `calibrate_east_sheet` and `stitch_sheets` were executed, producing `east_metric`, `assembled_plan`, and `wall_axes`. However, `build_floor_slabs` was never invoked, leading to the rejection of the final `publish` step.  
  - The absence of `floor_slabs` in the final inventory confirms that the required output was not generated, despite completing earlier steps.  
- **Untested Possibility**:  
  - Whether `extrude_walls` or `resolve_door_positions` must precede `build_floor_slabs` remains unverified. The trajectory does not include these steps, so their necessity cannot be confirmed.  
- **Ruled Out Case**:  
  - The `publish` step cannot succeed without `floor_slabs`, as demonstrated by the rejection in R07. This establishes that `floor_slabs` is a mandatory output for the deliverable.  
- **Alternative Explanations**:  
  - The failure could stem from missing steps (e.g., `extrude_walls`), resource constraints, or incorrect ordering of operations. However, the trajectory’s incomplete sequence does not confirm or deny these possibilities.  

**Applicability**: This skill applies to workflows requiring calibration, assembly, and wall-axis extraction before floor slab generation. It does not generalize to cases where additional steps (e.g., door positioning) are required.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `extrude_walls` → `cut_openings` is required.  
**Applicability**: This rule applies when the target deliverable is `walls_with_openings` and the inventory lacks `walls_with_openings` but contains `wall_solids` (via `extrude_walls`) or `wall_network` (via `weld_endpoints`).  
**Unresolved Case**: The trajectory failed at `build_wall_footprints`, suggesting that this tool is either unnecessary or incompatible with the workflow. The evidence rules out using `build_wall_footprints` as a prerequisite for `walls_with_openings`, but alternative paths (e.g., using `wall_network` directly) remain untested.  
**Observations**:  
- Trajectory R08 failed at `build_wall_footprints` (step 7), indicating that this tool cannot be used to generate `walls_with_openings` under the recorded conditions.  
- Prior steps (e.g., `stitch_sheets`, `split_intersections`, `weld_endpoints`) produced `wall_network`, which may not suffice for extruding walls.  
- The absence of `extrude_walls` in the trajectory implies that the correct path requires this step to generate `wall_solids` before `cut_openings`.  
**Alternative Explanation**: If `wall_network` could directly inform `cut_openings`, the workflow might bypass `extrude_walls`, but this remains unverified.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Wall Extrusion and Opening Cuts Are Dependent Steps

**Supported Rules:**  
1. **Extrude Walls Before Cutting Openings:** The trajectory failed to produce `walls_with_openings` (required for `complete_model`), indicating that `extrude_walls` (producing `wall_solids`) must precede `cut_openings`. This dependency is inferred from the absence of `wall_solids` in the final inventory, which are prerequisites for openings.  
2. **Inventory Completeness for Submission:** The `publish` tool failed because `complete_model` was not fully realized, likely due to missing `walls_with_openings`. This establishes that all structural components (floors, walls, openings) must be explicitly generated before submission.  

**Unresolved Cases:**  
- **Alternative Pathways:** It is untested whether `cut_openings` could operate without `wall_solids`, but the evidence rules out this possibility in this instance.  
- **Tool Order Flexibility:** The trajectory reordered steps (e.g., `trace_rooms` before `extrude_walls`), but the failure suggests that critical dependencies (like wall extrusion) cannot be omitted.  

**Observations Cited:**  
- Trajectory R09’s `publish` step failed due to missing `walls_with_openings` (step 6).  
- Starting stock lacked `wall_solids`, and no tool in the sequence generated them (e.g., `extrude_walls` was not executed).  
- Final inventory included `door_positions` and `floor_slabs` but not `wall_solids` or `walls_with_openings`, confirming the dependency gap.  

**Applicability:** This skill applies to workflows requiring structural elements (walls, floors, openings) where missing intermediate outputs (e.g., `wall_solids`) prevent final assembly. Reorderings or omissions of critical steps (like `extrude_walls`) will invalidate the model.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Wall Footprints → Wall Solids → Openings:** Building wall footprints (`build_wall_footprints`) must precede extruding walls (`extrude_walls`) to generate wall solids, which are required for cutting openings (`cut_openings`).  
   - *Observation:* Trajectory R10 successfully uses `build_wall_footprints` (Step 1) → `extrude_walls` (Step 2) → `cut_openings` (Step 4), confirming this dependency.  
2. **Door Position Resolution:** Resolving door positions (`resolve_door_positions`) must occur before cutting openings to define opening locations.  
   - *Observation:* Step 3 (`resolve_door_positions`) precedes Step 4 (`cut_openings`), aligning with the observed workflow.  
3. **Final Publication:** The `publish` tool requires all artifacts (e.g., `walls_with_openings`, `floor_slabs`, `assembled_plan`) to be present in the inventory.  
   - *Observation:* Step 5 (`publish`) is executed only after all required outputs (e.g., `walls_with_openings`, `floor_slabs`) are confirmed in `available_outputs`.  

**Unresolved Cases:**  
- **Alternative Orderings:** While the sequence in R10 works, other valid orders (e.g., `split_intersections` before `extrude_walls`) might exist but are untested.  
- **Tool Redundancy:** Tools like `trace_rooms` or `calibrate_mosaic` are in the starting stock but not used in R10. Their necessity depends on unobserved conditions.  

**Citations:**  
- Trajectory R10 (successful publication) validates the sequence: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
- No failures or irreversibles in steps rule out this path, but other paths remain plausible.  

**Applicability:** This skill applies to instances where wall solids and door openings are critical, but not to cases requiring room boundary tracing or mosaic calibration.
</trajectory_skill>

<trajectory_skill id="R11">


### Skill: **Cut Openings Before Resolving Door Positions**

**Supported Rule:**  
To resolve door positions successfully, the `cut_openings` tool must be executed prior to `resolve_door_positions`. This ensures the `walls_with_openings` output is available as a prerequisite for locating openings in model coordinates.

**Applicability:**  
This rule applies when the target deliverable requires door positioning (e.g., floor slabs for rooms) and the workflow includes wall solids. The failure in trajectory **R11** (step 5) confirms that omitting `cut_openings` leads to a voided candidate, as `resolve_door_positions` depends on `walls_with_openings` (not present in the inventory at step 5).

**Unresolved Cases:**  
- **Alternative Input Sources:** Could other tools (e.g., `calibrate_mosaic`) indirectly provide opening data? The evidence rules this out, as `walls_with_openings` is explicitly required by `resolve_door_positions` (per tool descriptions).  
- **Parallel Processing:** Could `resolve_door_positions` be executed concurrently with `cut_openings`? The trajectory’s linear execution order and the irreversible failure of step 5 suggest dependencies must be sequential.  

**Citation:**  
Trajectory **R11** (step 5) failed due to missing `walls_with_openings`, confirming that `cut_openings` is a required predecessor to `resolve_door_positions`. This aligns with the tool’s documented dependencies.
</trajectory_skill>

<trajectory_skill id="R12">


### Skill: Door Position Resolution Dependency  
**Supported Rule**: To deliver `door_positions`, the sequence `extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → resolve_door_positions` is required.  
**Applicability**: This chain ensures wall networks are fully formed (`wall_network`) and rooms are defined (`room_boundaries`) before locating openings.  
**Unresolved Case**: The role of `assembled_plan` in resolving door positions is untested; it may or may not be critical in other instances.  
**Evidence**: Trajectory R12 confirms this sequence works, with `resolve_door_positions` succeeding only after `trace_rooms` and `wall_network`. Reordering steps (e.g., skipping `trace_rooms`) would void the candidate, as seen in failed episodes.  
**Alternative**: If `assembled_plan` were missing, `resolve_door_positions` might fail, but this case’s success does not confirm or deny this.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: Floor Slab Construction Sequence  
**Supported Rule**: To produce `floor_slabs`, the sequence `weld_endpoints → trace_rooms → build_floor_slabs` is required.  
**Applicability**: Valid when `wall_network`, `room_boundaries`, and `floor_slabs` are the target outputs, and the starting inventory includes `assembled_plan`, `split_axes`, `wall_axes`, and calibration metrics (`east_metric`, `west_metric`).  
**Unresolved Cases**:  
- Alternative orderings (e.g., `trace_rooms` before `weld_endpoints`) may fail if `wall_network` is missing.  
- If `room_boundaries` are already available externally, `trace_rooms` might be skipped, but this is untested.  
**Cited Evidence**: Trajectory `R13` confirms success with the stated sequence, but does not rule out other valid workflows.  

**Observations**:  
- `weld_endpoints` (step 1) generates `wall_network`, enabling `trace_rooms` (step 2) to produce `room_boundaries`.  
- `build_floor_slabs` (step 3) requires `room_boundaries` as input, validated by the final `floor_slabs` output.  
- The sequence avoids redundant steps (e.g., no need to re-calibrate fragments or extrude walls).  

**Excluded Possibility**:  
- The trajectory rules out building `floor_slabs` without `room_boundaries` or `wall_network`, as those outputs are prerequisites.  
- Reusing unprocessed outputs (e.g., `assembled_plan` directly) is invalid, as shown by the step-by-step dependency chain.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Completing a Floor-Plan Model  
**Supported Rules:**  
1. **Sequential Processing:**  
   - `trace_rooms` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish` is a validated sequence for constructing a complete model.  
   - *Applicability:* Requires starting_stock with `assembled_plan`, `split_axes`, `wall_axes`, `wall_network`, and calibrated fragments (`east_metric`, `west_metric`).  

2. **Dependency Chain:**  
   - `cut_openings` depends on both `resolve_door_positions` (to locate openings) and `extrude_walls` (to create wall solids).  
   - *Applicability:* Confirmed by trajectory R14, where `cut_openings` succeeded after these prerequisites.  

**Unresolved Cases:**  
- **Alternative Order:** Could `resolve_door_positions` be executed before `extrude_walls`? The evidence does not rule this out, as door positions might theoretically be resolved from footprints. However, the trajectory explicitly uses `extrude_walls` first, so this remains untested.  

**Evidence Rules Out:**  
- Reusing incomplete outputs (e.g., `wall_footprints` without `extrude_walls`). Trajectory R14’s success depends on `wall_solids` being generated before `cut_openings`.  

**Caveats:**  
- This sequence assumes starting_stock includes `assembled_plan` and calibrated sheets. Variations in initial inventory may require adjustments (e.g., `stitch_sheets` if fragments are misaligned).  
- The skill does not address cases where door positions conflict with wall geometries, which could invalidate `cut_openings`.  

**Cited Trajectory:** R14 demonstrates the validity of the sequence under the given conditions.
</trajectory_skill>

<trajectory_skill id="R15">


### Skill: **Resolve Door Positions Before Publication**  
**Supported Rule**: The `resolve_door_positions` tool must be executed prior to `publish` to ensure the required output `door_positions` is available.  
**Applicability**: This rule applies when the target deliverable explicitly requires `door_positions` (e.g., a "Door-position table" task) and the inventory lacks this output before submission.  
**Unresolved Cases**: If `door_positions` is not required, or if alternative methods (e.g., deriving positions from `wall_solids` or `assembled_plan`) are feasible, the rule may not apply.  

**Observations from Trajectory R15**:  
- The trajectory failed because `door_positions` was absent from `available_outputs` at submission.  
- Steps included `split_intersections`, `weld_endpoints`, `trace_rooms`, and `publish`, but omitted `resolve_door_positions`, which is the sole tool producing `door_positions`.  
- The evidence rules out skipping `resolve_door_positions` for this task, as the required output was missing.  

**Alternative Explanations**:  
- If `door_positions` could be inferred from other outputs (e.g., `wall_solids` or `assembled_plan`), this step might be unnecessary. However, the tool `resolve_door_positions` is explicitly designed for this purpose, making it the canonical solution.  
- The failure in R15 does not establish a universal "always" rule but confirms that omitting `resolve_door_positions` leads to rejection in this context.  

**Citation**: Trajectory R15 (instance FP11) demonstrates that `resolve_door_positions` is critical for meeting the "door-position table" deliverable.
</trajectory_skill>

<trajectory_skill id="R16">


### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required. This is validated by trajectory **R16**, where these steps generated the required output without conflicts.  

**Observations**:  
- `build_wall_footprints` and `extrude_walls` create `wall_solids`, which are prerequisites for `cut_openings`.  
- `resolve_door_positions` provides the necessary coordinates for openings, ensuring `cut_openings` can execute.  
- The starting stock included `wall_network` and `wall_axes`, but the trajectory explicitly used `build_wall_footprints` and `extrude_walls`, indicating these steps are critical in this instance.  

**Untested Possibilities**:  
- Could `resolve_door_positions` be bypassed if door placements are pre-defined? The evidence does not rule this out, but the trajectory’s success relies on this step.  
- Could `walls_with_openings` be generated without `build_wall_footprints` if `wall_solids` exist? The starting stock lacked `wall_solids`, so this remains untested.  

**Reservations**:  
- The sequence assumes `wall_footprints` and `wall_solids` are necessary. Alternative workflows using `wall_network` or `assembled_plan` might exist but are not validated here.  
- The success of R16 does not confirm this sequence is universally applicable, as starting stock and task requirements vary.  

**Citation**: Trajectory R16’s successful completion confirms the sequence’s validity under its specific conditions.
</trajectory_skill>

<trajectory_skill id="R17">


### Skill: Wall Openings Require Extrusion and Positioning  
**Supported Rules:**  
1. **Extrusion Precedes Openings:** To produce `walls_with_openings`, walls must first be extruded into solids (`wall_solids`). The trajectory omitted `extrude_walls`, which is a prerequisite for `cut_openings`.  
2. **Door Positioning is Mandatory:** The `resolve_door_positions` tool must be used to determine opening locations. The trajectory skipped this step, leaving no positional data for openings.  
3. **Cutting Requires Valid Inputs:** The `cut_openings` tool depends on both `wall_solids` and `door_positions`. Without these, the output `walls_with_openings` cannot be generated.  

**Applicability:**  
This sequence applies to workflows requiring scheduled openings in walls. The trajectory (R17) failed because it omitted critical steps, proving that `extrude_walls` and `resolve_door_positions` are necessary.  

**Unresolved Cases:**  
- **Alternative Path:** Could `cut_openings` be applied to unextruded walls? The evidence rules this out, as `wall_solids` is a required input.  
- **Tool Order Ambiguity:** Could `resolve_door_positions` be executed earlier? The trajectory’s order suggests it was not needed, but this does not invalidate the necessity of the step.  

**Citation:**  
Trajectory R17’s failure to produce `walls_with_openings` confirms the dependency chain. The absence of `wall_solids` and `door_positions` in the final inventory validates the rules.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Floor Slabs → Wall Footprints → Wall Solids:** Building floor slabs (`build_floor_slabs`) and wall footprints (`build_wall_footprints`) must precede extruding walls (`extrude_walls`) to generate wall solids. This ensures foundational elements are in place before creating full-height walls.  
2. **Door Position Resolution → Openings Cut:** Resolving door positions (`resolve_door_positions`) is a prerequisite for cutting openings (`cut_openings`), as door placements must be determined before modifying wall solids.  
3. **Final Publication:** The `publish` tool requires all artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`, etc.) to be present in the inventory.  

**Applicability:**  
These rules apply when the target deliverable is a complete model requiring floors, walls with openings, and calibrated assemblies. The sequence ensures dependencies are met (e.g., wall solids must exist before openings are cut).  

**Unresolved Cases:**  
- **Alternative Pathways:** Could wall footprints or axis splitting (`split_intersections`) be optional in other contexts? The evidence here does not rule this out, as the trajectory skips these steps.  
- **Calibration Role:** The starting stock includes `east_metric` and `west_metric`, but their use in this trajectory is untested. They may or may not be required for other workflows.  

**Trajectory ID:** R18 (FP11) confirms the validity of the sequence: `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  

**Note:** This sequence is provisional and applies only to the observed conditions. Other instances may require variations (e.g., calibrating fragments or splitting axes).
</trajectory_skill>

<trajectory_skill id="R19">


### Skill: **Mandatory Wall and Floor Construction Before Publication**

**Supported Rules:**  
1. **Floor and Wall Solids are prerequisites for complete_model:**  
   - The `build_floor_slabs` and `extrude_walls` tools must be used to generate `floor_slabs` and `wall_solids` before any openings or final assembly.  
   - The trajectory (R19) failed to include these steps, leaving critical components missing when `publish` was called.  

2. **Door Openings Require Explicit Processing:**  
   - `cut_openings` and `resolve_door_positions` must be executed to create `walls_with_openings` and `door_positions`.  
   - The absence of these outputs in the final inventory (`available_outputs`) directly caused the publication rejection.  

**Applicability:**  
This rule applies to all instances where the target deliverable includes "room floors and walls with scheduled door openings." It ensures that structural elements (floors, walls) and their modifications (openings) are explicitly constructed.  

**Unresolved Cases:**  
- **Alternative Path:** Could `wall_network` or `room_boundaries` implicitly represent sufficient wall/floor data?  
  - **Evidence Rules Out:** The publication rejection (step 7) confirms missing `walls_with_openings` and `floor_slabs`, which are explicitly required by the work order.  
- **Untested Possibility:** Could `stitch_sheets` or `calibrate_mosaic` substitute for wall/floor construction?  
  - **Evidence Rules Out:** These tools handle plan registration and calibration, not structural element creation.  

**Citation:**  
Trajectory R19’s failure (step 7) validates that omitting `build_floor_slabs`, `extrude_walls`, and `cut_openings` results in an incomplete model.
</trajectory_skill>

<trajectory_skill id="R20">


### Skill: Room Boundary Tracing and Floor Slab Construction  
**Supported Rule**: To generate `floor_slabs`, the intermediate output `room_boundaries` must be produced via `trace_rooms` when not already present in the starting stock. This is inferred from the trajectory where `trace_rooms` (step 3) directly precedes `build_floor_slabs` (step 4), and `room_boundaries` appears in `available_outputs` only after `trace_rooms` completes.  

**Applicability**: This sequence applies when the starting inventory lacks `room_boundaries` and the target requires `floor_slabs`. The tools `trace_rooms` and `build_floor_slabs` must be used in this order under these conditions.  

**Unresolved Case**: If `room_boundaries` were already present in the starting stock (e.g., from a prior operation), `trace_rooms` might be unnecessary. However, this trajectory does not test such a scenario.  

**Cited Evidence**:  
- Trajectory R20: `trace_rooms` (step 3) produces `room_boundaries`, which is then consumed by `build_floor_slabs` (step 4).  
- `room_boundaries` is not listed in the starting_stock, confirming its necessity to trace.  

**Alternative Explanation**: While `trace_rooms` is the method used here, other tools (e.g., `split_intersections` or `weld_endpoints`) could hypothetically contribute to defining room boundaries in different contexts. However, this instance does not explore such alternatives.
</trajectory_skill>