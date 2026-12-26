<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution Dependency  
**Supported Rule**: To generate `door_positions`, the workflow requires prior completion of `calibrate_mosaic`, `extract_wall_axes`, `split_intersections`, and `weld_endpoints` in sequence.  
**Applicability**: Validated in trajectory R01 (FP02), where these steps produced `wall_network` as a prerequisite for `resolve_door_positions`. The successful publication of `door_positions` confirms this dependency chain.  
**Unresolved Cases**:  
- **Alternative Path**: Could `resolve_door_positions` be applied earlier without `split_intersections` or `weld_endpoints`? The evidence does not rule this out, but the observed success depends on the networked wall structure.  
- **Tool Reordering**: Might `calibrate_mosaic` be optional if `assembled_plan` is already present? Trajectory R01’s starting stock includes `assembled_plan`, yet `calibrate_mosaic` was executed, suggesting it may be a required step even with preexisting data.  
**Citation**: Trajectory R01 (steps 1–5) demonstrates the irreversibility of this sequence; omitting any step would void the candidate (per tool rules).
</trajectory_skill>

<trajectory_skill id="R02">


### Skill: Floor Slab Construction Dependency  
**Supported Rule**: Building floor slabs (`build_floor_slabs`) requires prior completion of room boundary tracing (`trace_rooms`) to ensure enclosed room definitions are available.  
**Applicability**: Valid in this instance (trajectory R02) where `trace_rooms` was executed (step 7) but `build_floor_slabs` was omitted, leading to publication rejection.  
**Unresolved Cases**:  
- **Untested Possibility**: Could `build_floor_slabs` be executed before `trace_rooms` in alternative workflows? The evidence does not rule this out, as the current trajectory only demonstrates one sequence.  
- **Alternative Explanation**: The absence of `floor_slabs` in the final inventory (step 8) directly rules out incomplete processing, but does not confirm whether `build_floor_slabs` is always required or if other outputs (e.g., `room_boundaries`) could suffice in different contexts.  
**Observation Cite**: Trajectory R02’s publication rejection (step 8) confirms `floor_slabs` was missing, while `trace_rooms` (step 7) was completed. This establishes a dependency but does not generalize to all cases.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Wall Openings Require Prior Door Positioning and Cutting

**Supported Rules:**  
1. **Cut Openings Dependency:** The output `walls_with_openings` requires prior execution of `resolve_door_positions` to determine opening locations.  
2. **Missing Critical Step:** The trajectory failed because `cut_openings` was omitted, even though `door_positions` (produced in step 4) was available.  
3. **Publication Condition:** The `publish` tool can only succeed if `walls_with_openings` is in the inventory.  

**Applicability:**  
- This rule applies when the target deliverable explicitly requires `walls_with_openings`.  
- It is valid for work orders where `resolve_door_positions` and `cut_openings` are distinct steps.  

**Unresolved Cases:**  
- **Alternative Path:** Could `walls_with_openings` be generated without `resolve_door_positions` (e.g., via direct geometric inference)? The evidence does not rule this out, as the trajectory did not test this possibility.  
- **Order of Operations:** While `cut_openings` is missing, the sequence of other steps (e.g., `trace_rooms`, `build_floor_slabs`) may or may not be relevant to the target.  

**Citations:**  
- Trajectory `R03` shows `door_positions` was produced (step 4) but `cut_openings` was never executed.  
- The final `publish` step failed due to absence of `walls_with_openings` (observed in step 7).  

**Note:** A single trajectory cannot confirm that `cut_openings` is always required. However, the absence of this step in a trajectory where `door_positions` exists strongly suggests it is a necessary precursor.
</trajectory_skill>

<trajectory_skill id="R04">


### Skill: Completing the Floor-Plan Model  
**Supported Rules:**  
1. **Extrude Walls Before Openings:** To create walls_with_openings, the wall_solids (produced by `extrude_walls`) must exist. This step is missing in the trajectory.  
2. **Cut Openings After Extrusion:** The `cut_openings` tool requires wall_solids as input, which were not generated in the recorded steps.  
3. **Dependency on Wall Network:** The `weld_endpoints` output (`wall_network`) is used but does not replace the need for `extrude_walls` to form solid walls.  

**Applicability:**  
- The trajectory fails to produce `wall_solids` or `walls_with_openings`, which are critical for the `complete_model` deliverable.  
- The `resolve_door_positions` step generates `door_positions`, but without `walls_with_openings`, the openings cannot be applied to the walls.  

**Unresolved Cases:**  
- **Untested Possibility:** The `extrude_walls` and `cut_openings` steps might be required to satisfy the `complete_model` requirement.  
- **Evidence Rules Out:** The existing steps (e.g., `weld_endpoints`, `trace_rooms`, `build_floor_slabs`) are insufficient alone, as the publication was rejected.  

**Trajectory Reference:**  
- **R04 (FP02):** The missing `extrude_walls` and `cut_openings` steps are inferred as critical for the deliverable, despite the trajectory’s failure.  

**Preserved Alternatives:**  
- The `assembled_plan` and `metric_mosaic` might not require additional steps, but their integration with walls and openings remains unverified.  
- The `source_sheets` and `split_axes` are already present, but their role in the final model is not explicitly tied to the rejection.
</trajectory_skill>

<trajectory_skill id="R05">


### Skill: Building Floor Slabs Requires Wall Network and Room Boundaries  
**Supported Rules**:  
- **Sequence Rule**: `build_floor_slabs` requires prior execution of `weld_endpoints` (to create `wall_network`) and `trace_rooms` (to generate `room_boundaries`).  
- **Dependency Rule**: `floor_slabs` can only be produced if `wall_network` and `room_boundaries` are present in the inventory.  

**Applicability**:  
Valid when starting_stock includes `split_axes`, `wall_axes`, and `assembled_plan` (as in trajectory R05). The observed success of R05 confirms this sequence works under these conditions.  

**Unresolved Cases**:  
- **Alternative Path**: Could `room_boundaries` be derived without `weld_endpoints`? The evidence does not rule this out, but the trajectory’s success depends on the tested sequence.  
- **Missing Inputs**: If `wall_network` or `room_boundaries` are absent, `build_floor_slabs` fails, as seen in invalidated attempts (per public instructions).  

**Citation**: Trajectory R05 (steps 1–3) demonstrates the valid sequence, while the public task context enforces single-use processing.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Wall Openings Preparation Sequence

**Supported Rule:**  
To produce `walls_with_openings`, the following steps must be executed in order:  
1. **Build wall footprints** (`build_wall_footprints`) to generate `wall_footprints`.  
2. **Extrude walls** (`extrude_walls`) using `wall_footprints` to create `wall_solids`.  
3. **Resolve door positions** (`resolve_door_positions`) to determine `door_positions` (requires a valid `wall_network`).  
4. **Cut openings** (`cut_openings`) using `wall_solids` and `door_positions` to produce `walls_with_openings`.  

**Applicability:**  
This sequence is validated by trajectory **R06**, where these steps were executed without failure. The `wall_network` (generated via `split_intersections` and `weld_endpoints`) is a prerequisite for `resolve_door_positions`, as observed in the inventory progression.  

**Untested Possibility:**  
Alternative workflows might bypass `split_intersections` or `weld_endpoints` if a pre-existing `wall_network` is available. However, this trajectory rules out such shortcuts, as the `wall_network` was explicitly created.  

**Preserved Alternative:**  
If `wall_network` is already present (e.g., from prior operations), `split_intersections` and `weld_endpoints` may be omitted. This remains an unresolved case, as the current evidence only demonstrates the necessity of these steps in this instance.  

**Observation Cite:**  
Trajectory R06 confirms that `walls_with_openings` is only achievable after `wall_solids` and `door_positions` are available, which depends on the full sequence of steps listed above.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: Resolving Door Positions Requires Explicit Tool Use  
**Supported Rule**: To deliver `door_positions`, the `resolve_door_positions` tool must be applied after wall structures are defined (e.g., `wall_network` or `wall_solids`) and before publication.  
**Applicability**: This rule applies when the target output is `door_positions` and the inventory lacks this artifact.  
**Unresolved Case**: If `wall_solids` or `wall_network` are absent, alternative paths (e.g., deriving positions from `assembled_plan`) might exist, but the evidence here rules out such shortcuts.  
**Cited Evidence**:  
- Trajectory R07 failed publication because `door_positions` was missing from `available_outputs` (step 4).  
- No step in the trajectory used `resolve_door_positions`, which is the sole tool producing this output.  
- The inventory after step 3 included `wall_network` but not `door_positions`, confirming the tool’s necessity.  

**Alternative Explanation**: If `wall_solids` were present instead of `wall_network`, could `cut_openings` indirectly infer door positions? However, `cut_openings` produces `walls_with_openings`, not positional data, so this is ruled out.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: **Build Floor Slabs After Extruding Walls**

#### **Supported Rules**
1. **Mandatory Step**: `build_floor_slabs` must be executed **after** `extrude_walls` and **before** `publish` to ensure the complete model includes both walls and floors.  
   - **Applicability**: Required when the target deliverable (`complete_model`) explicitly includes "room floors and walls" with scheduled openings.  
   - **Observation**: Trajectory `R08` failed publication due to missing `floor_slabs` in the inventory. The `publish` step was attempted without this output, indicating a dependency gap.  

2. **Order Dependency**: The sequence `extrude_walls → build_floor_slabs → cut_openings → publish` is critical.  
   - **Evidence**: The trajectory successfully generated `wall_solids` (via `extrude_walls`) and `walls_with_openings` (via `cut_openings`), but the absence of `floor_slabs` invalidated the final output.  

#### **Unresolved Cases**
- **Alternative Explanation**: Could `floor_slabs` be derived from existing outputs like `source_sheets` or `metric_mosaic`?  
  - **Rule Out**: The trajectory’s starting stock includes `source_sheets` and `metric_mosaic`, but these are fragments, not structural components. The `build_floor_slabs` tool explicitly produces `floor_slabs`, which are required for the `complete_model`.  
- **Untested Possibility**: Might `build_floor_slabs` be redundant if the model is 2D?  
  - **Rule Out**: The target deliverable explicitly mentions "room floors and walls," implying 3D structural elements.  

#### **Caveats**
- A single trajectory cannot confirm an "always" rule, but this case establishes that `build_floor_slabs` is **necessary** when `complete_model` includes floors.  
- The skill assumes the starting stock does not include `floor_slabs`, which aligns with the trajectory’s initial inventory.  

#### **Citation**
- **Trajectory**: `R08` (failed publication due to missing `floor_slabs`).  
- **Observation**: Step 8 (`publish`) was executed without `floor_slabs`, confirming its critical role.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Model Construction Sequence  
**Supported Rules:**  
1. **Extrude walls** (`extrude_walls`) must precede **cutting openings** (`cut_openings`) to generate `wall_solids`, which are required for openings.  
2. **Resolve door positions** (`resolve_door_positions`) must occur before `cut_openings` to provide `door_positions` as input.  
3. **Trace rooms** (`trace_rooms`) requires `walls_with_openings` (from `cut_openings`) to define `room_boundaries`.  
4. **Build floor slabs** (`build_floor_slabs`) depends on `room_boundaries` to align slabs with room boundaries.  
5. **Publish** (`publish`) is valid only when all outputs (`assembled_plan`, `door_positions`, `floor_slabs`, `room_boundaries`, `walls_with_openings`, `metric_mosaic`, etc.) are present.  

**Observations Establish:**  
- The trajectory confirms that the sequence above produces a valid `complete_model` (accepted via `publish`).  
- Missing steps (e.g., skipping `extrude_walls`) would void the candidate, as `wall_solids` are prerequisites for subsequent steps.  

**Untested Possibility:**  
- Could **trace_rooms** be performed before `cut_openings`? The evidence does not address this, so it remains untested.  

**Ruled Out:**  
- Skipping `resolve_door_positions` would prevent `cut_openings` from executing, as `door_positions` is a required input.  

**Alternative Explanations:**  
- The order of `split_intersections` or `weld_endpoints` (not used in this trajectory) might affect wall networks but are not tested here.  
- The reliance on `assembled_plan` and `metric_mosaic` from starting_stock suggests these are foundational but not explicitly validated in this case.  

**Applicability:**  
This sequence applies to instances where `starting_stock` includes `assembled_plan`, `metric_mosaic`, `wall_footprints`, and `wall_network`, and the target requires fully resolved walls, openings, and floors.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: **"walls_with_openings" requires resolving door positions and cutting openings after axis splitting**

#### **Supported Rules**  
1. **Axis Splitting Precedes Openings**: Splitting wall axes (`split_intersections`) is a prerequisite for locating openings. The trajectory confirms that `split_axes` is generated, but the subsequent step to resolve door positions (`resolve_door_positions`) is missing.  
2. **Door Position Resolution**: The `resolve_door_positions` tool is necessary to determine opening coordinates, which is a prerequisite for `cut_openings`.  
3. **Missing Critical Steps**: The trajectory fails to produce `walls_with_openings` because it skips `resolve_door_positions` and `cut_openings`, which are required to cut openings into wall solids.  

#### **Observations**  
- **Trajectory R10** (ID: FP02) completes steps up to `split_intersections` but does not execute `resolve_door_positions` or `cut_openings`.  
- **Publication Rejection**: The final `publish` step fails because `walls_with_openings` is absent from the inventory, confirming the necessity of the missing steps.  

#### **Unresolved Cases**  
- **Alternative Path**: Could `cut_openings` be applied directly to unsplit axes (e.g., `wall_axes`)? The trajectory does not test this, so it remains unverified.  
- **Tool Dependencies**: The order of `resolve_door_positions` relative to `split_intersections` is untested; the current workflow assumes splitting must precede door resolution.  

#### **Applicability**  
This skill applies to workflows requiring `walls_with_openings` as a deliverable. It is invalid if the target is to produce `assembled_plan` or `metric_mosaic` alone.  

#### **Citation**  
- **Trajectory R10** (FP02) demonstrates that omitting `resolve_door_positions` and `cut_openings` leads to publication rejection.  
- **Tool Dependencies**: `cut_openings` depends on `door_positions`, which depends on `split_axes`.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Room Boundary Tracing Precedes Floor Slab Construction  
**Supported Rule**:  
In the context of this instance, **`trace_rooms`** (producing `room_boundaries`) must be completed **before** **`build_floor_slabs`** can be executed. This is evidenced by the trajectory where `room_boundaries` appears in the `available_outputs` list **immediately prior** to the successful invocation of `build_floor_slabs` (Step 5). The sequence of operations (extracting axes → splitting intersections → welding endpoints → tracing rooms) establishes a dependency chain where room boundaries are required to generate floor slabs.  

**Observations**:  
- **Confirmed**: The trajectory validates that `trace_rooms` is a prerequisite for `build_floor_slabs` in this instance.  
- **Untested Possibility**: Alternative methods to derive room boundaries (e.g., using `wall_network` directly without `trace_rooms`) may exist but are not explored here.  
- **Ruled Out**: The evidence excludes the possibility of invoking `build_floor_slabs` without first producing `room_boundaries`, as the workflow explicitly requires it.  

**Applicability**:  
This rule applies **only** to instances where `room_boundaries` are derived via `trace_rooms` and `wall_network` is already established through prior steps (e.g., `extract_wall_axes`, `split_intersections`, `weld_endpoints`).  

**Caveat**:  
A single trajectory cannot confirm this as a universal rule. Other instances might involve different dependencies (e.g., using `wall_solids` or `door_positions` as inputs).  

**Cited Evidence**:  
- Trajectory `R11` (instance `FP02`): `room_boundaries` appears in `available_outputs` at Step 4, and `build_floor_slabs` succeeds in Step 5.  
- No prior invocation of `build_floor_slabs` occurs without `room_boundaries` in the inventory.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
1. **Wall Extrusion Precedes Door Resolution:**  
   - After `extrude_walls` produces `wall_solids`, `resolve_door_positions` must be executed to generate `door_positions`. This ensures door placements are modeled before cutting openings.  
   - *Evidence:* Trajectory R12 steps 2→3 show `extrude_walls` (step 2) directly precedes `resolve_door_positions` (step 3).  

2. **Opening Cuts Depend on Door Positions:**  
   - `cut_openings` requires `door_positions` (produced in step 3) as input. This step generates `walls_with_openings`, which is a prerequisite for subsequent room tracing.  
   - *Evidence:* Step 4 in R12 uses `door_positions` (from step 3) to produce `walls_with_openings`.  

3. **Room Boundaries Require Wall Networks:**  
   - `trace_rooms` depends on `wall_network` (from starting stock) and `walls_with_openings` (from step 4) to create `room_boundaries`.  
   - *Evidence:* Step 5 in R12 uses `wall_network` (initial inventory) and `walls_with_openings` (step 4 output) to produce `room_boundaries`.  

4. **Final Assembly Requires All Components:**  
   - `publish` is valid only when `floor_slabs` (from step 6) and `room_boundaries` (step 5) are present alongside existing outputs like `assembled_plan` and `metric_mosaic`.  
   - *Evidence:* Step 7 in R12 triggers `publish` after `floor_slabs` (step 6) and `room_boundaries` (step 5) are available.  

**Unresolved Cases:**  
- **Alternative Order for Room Tracing:**  
  Could `trace_rooms` be executed before `cut_openings`? The trajectory rules this out, as `walls_with_openings` (step 4) is a prerequisite for `room_boundaries` (step 5). Without openings, room boundaries cannot be accurately traced.  
- **Dependency on Starting Stock:**  
  The presence of `wall_network` in starting stock enables `trace_rooms` without needing prior steps like `weld_endpoints`. This may not apply to instances lacking `wall_network`.  

**Applicability:**  
This sequence applies when starting stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network`. It assumes wall footprints are already extruded and door positions resolved.  

**Caveats:**  
- A single successful trajectory (R12) does not validate this as a universal rule.  
- Missing intermediate outputs (e.g., no `wall_network`) would invalidate steps like `trace_rooms`.  

**Trajectory Reference:**  
- **R12** confirms the sequence `extrude_walls → resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs → publish` as valid under the given conditions.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: Door Position Resolution Dependency  
**Supported Rule**: To deliver `door_positions`, the tool `resolve_door_positions` must be executed after `extrude_walls` and before `publish`.  
**Applicability**: This rule applies when the target output is `door_positions` and the inventory includes `wall_solids` (produced by `extrude_walls`).  
**Observations**:  
- Trajectory R13 failed to generate `door_positions` because `resolve_door_positions` was omitted. The inventory after `extrude_walls` included `wall_solids` but not `door_positions`, leading to a rejected publication.  
- The sequence `weld_endpoints → build_wall_footprints → extrude_walls` alone does not suffice; `resolve_door_positions` is required to locate openings in model coordinates.  
**Unresolved Case**: If `wall_solids` are missing, `resolve_door_positions` cannot execute. However, this case confirms that `resolve_door_positions` is indispensable for the target output.  
**Alternative Explanation**: The failure might also stem from missing prerequisites (e.g., `cut_openings`), but the evidence explicitly rules out `resolve_door_positions` as the root cause.  
**Citation**: Trajectory R13 (instance FP02) demonstrates that omitting `resolve_door_positions` results in a missing required output.
</trajectory_skill>

<trajectory_skill id="R14">


### Skill: Wall Openings Workflow  
**Supported Rules:**  
1. **Sequential Dependency:** To produce `walls_with_openings`, the following steps must occur in order:  
   - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
   - This sequence ensures wall solids are created before openings are located and cut.  
2. **Inventory Completeness:** The `publish` tool requires all artifacts in the starting stock (`assembled_plan`, `metric_mosaic`, etc.) plus intermediate outputs (`wall_solids`, `door_positions`) to validate the deliverable.  

**Applicability:**  
This workflow applies when the starting stock includes `assembled_plan`, `metric_mosaic`, `room_boundaries`, `split_axes`, `wall_axes`, and `wall_network`. The sequence is validated by trajectory R14, where these steps produced `walls_with_openings` successfully.  

**Unresolved Cases:**  
- **Alternative Order:** Could `resolve_door_positions` be executed before `extrude_walls`? The evidence does not test this, but the current trajectory rules out this possibility due to the dependency on wall solids for door positioning.  
- **Missing Inputs:** If any step’s input (e.g., `wall_solids`) is absent, `cut_openings` would fail, as seen in the irreversible failure rule.  

**Citations:**  
- Trajectory R14 confirms the validity of the sequence.  
- The `cut_openings` step in step 4 of R14 directly produces the required output `walls_with_openings`.  

**Note:** This skill describes a working sequence but does not establish an absolute rule. Other workflows might exist under different conditions (e.g., pre-existing `wall_solids` from external sources).
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: **Necessity of `build_floor_slabs` for Deliverable Completion**

#### **Established Observations**  
The trajectory **R15** fails during publication because the required output `floor_slabs` is absent from the final inventory. The sequence of actions (extruding walls, resolving door positions, cutting openings) generates intermediate artifacts like `wall_solids`, `door_positions`, and `walls_with_openings`, but none of these tools or outputs directly produce `floor_slabs`. The `build_floor_slabs` tool, which explicitly creates `floor_slabs`, is never invoked in this trajectory.  

#### **Ruled Out Possibility**  
The evidence rules out the possibility that intermediate steps (e.g., `extrude_walls`, `cut_openings`) could indirectly satisfy the deliverable requirement for `floor_slabs`. The tool `build_floor_slabs` is the sole producer of `floor_slabs` in the available toolset, and its absence in the trajectory directly correlates with the publication rejection.  

#### **Untested Possibility**  
An untested possibility is whether alternative workflows (e.g., combining `stitch_sheets` or `calibrate_mosaic` with untried tools) might generate `floor_slabs` through indirect means. However, the tools listed do not support such derivations, and the trajectory’s failure confirms that `build_floor_slabs` is explicitly required.  

#### **Applicability and Constraints**  
This skill applies to instances where `floor_slabs` is a required output and the tool `build_floor_slabs` is available. It does **not** establish an "always" rule, as other instances might have different toolsets or workflows. Alternative explanations (e.g., missing starting_stock) are preserved but not tested in this case.  

#### **Citation**  
Trajectory **R15** (FP02) demonstrates that omitting `build_floor_slabs` leads to publication rejection, confirming its necessity.
</trajectory_skill>

<trajectory_skill id="R16">


### Skill: **Mandatory Floor Slab Construction Before Publication**  
**Supported Rule**:  
- **`build_floor_slabs` must be executed prior to `publish`** to ensure `floor_slabs` are included in the inventory.  
- **Applicability**: Required when the target deliverable explicitly includes "room floors" (e.g., `complete_model`).  

**Observations from Trajectory R16**:  
- The trajectory failed at `publish` despite having `walls_with_openings`, `room_boundaries`, and other wall-related outputs.  
- **`floor_slabs` were absent** from the final inventory, as `build_floor_slabs` was never called.  
- The `required_output` (`complete_model`) depends on both floors and walls, but the absence of `floor_slabs` invalidated the deliverable.  

**Unresolved Cases**:  
- **Alternative Explanation**: Could `floor_slabs` be derived implicitly from other outputs (e.g., `wall_solids` or `metric_mosaic`)?  
  - **Evidence Rules This Out**: No tool in the context produces `floor_slabs` without explicitly calling `build_floor_slabs`.  
- **Untested Possibility**: Could the order of operations (e.g., `trace_rooms` before `build_floor_slabs`) affect success?  
  - **Evidence Does Not Rule Out**: The trajectory’s step order may not be optimal, but the failure was definitive due to missing `floor_slabs`.  

**Caveat**: A single failure does not confirm a "never" rule. If `floor_slabs` were redundant in another context, this skill might not apply. However, in this instance, the absence of `floor_slabs` directly caused rejection.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
1. **Wall Foundation First:** `build_wall_footprints` must precede `extrude_walls` to generate `wall_solids`, which are required for `cut_openings`.  
2. **Openings Before Rooms:** `cut_openings` (using `door_positions`) must occur before `trace_rooms` to ensure room boundaries account for openings.  
3. **Floors Last:** `build_floor_slabs` depends on `room_boundaries` from `trace_rooms` and requires prior wall completion.  
4. **Final Publication:** `publish` is valid only after all components (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are in inventory.  

**Observations from Trajectory R17:**  
- The sequence `build_wall_footprints → extrude_walls → cut_openings → trace_rooms → build_floor_slabs → publish` successfully completes the model, confirming dependencies.  
- `wall_solids` (from `extrude_walls`) and `walls_with_openings` (from `cut_openings`) are critical intermediates.  
- `room_boundaries` (from `trace_rooms`) is necessary for `build_floor_slabs`, ruling out alternative orders where floors are built before rooms.  

**Untested Possibilities:**  
- Could `trace_rooms` be performed before `cut_openings` if openings were already accounted for in `wall_footprints`? The evidence does not address this.  
- Might `build_floor_slabs` be parallelized with other steps? The trajectory’s linear execution does not confirm or deny this.  

**Reservations:**  
This sequence is validated in R17 but may not generalize to all cases (e.g., models with pre-existing walls or different opening configurations). Alternative workflows could exist if starting_stock includes `wall_solids` or `room_boundaries` by default.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: Sequential Processing for Walls with Openings  
**Supported Rule**: To produce `walls_with_openings`, the sequence `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required. This order ensures wall solids are generated from footprints, door positions are resolved for openings, and openings are cut into the solids.  

**Observations**:  
- Trajectory **R18** confirms this sequence works:  
  - `build_wall_footprints` (step 1) produces `wall_footprints`, enabling subsequent extrusion.  
  - `extrude_walls` (step 2) generates `wall_solids` from footprints.  
  - `resolve_door_positions` (step 3) identifies openings via `door_positions`.  
  - `cut_openings` (step 4) uses `door_positions` and `wall_solids` to create `walls_with_openings`.  
- The required output `walls_with_openings` is achieved only after all prior steps, aligning with the work order’s success.  

**Untested Possibility**: Could `resolve_door_positions` be skipped if openings are pre-defined?  
**Evidence Rules Out**: No, because `door_positions` is a prerequisite for `cut_openings` (step 4), and the trajectory shows it is explicitly used.  

**Alternative Explanation**: If starting stock included `walls_with_openings` directly, this sequence would not be needed. However, the starting stock explicitly lists `wall_network` and `wall_axes` but not `walls_with_openings`, necessitating the full sequence.  

**Applicability**: Valid only when starting stock lacks `walls_with_openings` and includes `assembled_plan`, `wall_network`, and `wall_axes`.
</trajectory_skill>

<trajectory_skill id="R19">


### Skill: **Cut Openings After Resolving Door Positions**
- **Supported Rule**: To achieve the deliverable `walls_with_openings`, the sequence `extrude_walls` → `resolve_door_positions` → `cut_openings` is required.  
- **Applicability**: This rule applies when the target output is `walls_with_openings`, and the inventory includes `wall_solids`, `door_positions`, and the tool `cut_openings`.  
- **Unresolved Case**: The trajectory **R19** failed to call `cut_openings`, leading to a publication rejection. This rules out the possibility that `resolve_door_positions` alone suffices for openings. However, alternative paths (e.g., using pre-existing openings) are not tested here.  
- **Observation**: Step 4 in **R19** failed because `walls_with_openings` was absent, confirming that `cut_openings` is mandatory.  

**Citation**: Trajectory R19 (steps 1–4) demonstrates that omitting `cut_openings` invalidates the deliverable.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Constructing a Complete Floor-Plan Model  
**Supported Rules:**  
1. **Sequential Processing:** To achieve the target deliverable (`complete_model`), the following steps must be executed in this order:  
   - `build_floor_slabs` (produces `floor_slabs`)  
   - `build_wall_footprints` (produces `wall_footprints`)  
   - `extrude_walls` (produces `wall_solids`)  
   - `resolve_door_positions` (produces `door_positions`)  
   - `cut_openings` (produces `walls_with_openings`)  
   - `publish` (requires all prior outputs for final submission).  

2. **Dependency Chain:** The starting stock must include `assembled_plan`, `metric_mosaic`, `room_boundaries`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network` to enable subsequent operations. These inputs are critical for calibrating and structuring the model.  

**Unresolved Cases:**  
- **Alternative Pathways:** The trajectory does not test whether steps like `calibrate_east_sheet` or `stitch_sheets` could substitute for `assembled_plan` in this context. The current evidence assumes `assembled_plan` is sufficient.  
- **Reordering Flexibility:** While the trajectory follows a linear sequence, the rules do not explicitly rule out reordering steps like `split_intersections` or `weld_endpoints` if their outputs are already present in the starting stock.  

**Observations from Trajectory R20 (FP02):**  
- All steps completed without irreversible failures, confirming the validity of the sequence.  
- The final `publish` action succeeded, indicating the required outputs (`floor_slabs`, `walls_with_openings`, etc.) were fully realized.  
- No evidence exists to validate or invalidate the necessity of calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) in this instance.  

This skill applies to cases where the starting stock includes the specified preconditions and the deliverable requires structured walls, floors, and door openings. Alternative workflows may exist but are not tested here.
</trajectory_skill>