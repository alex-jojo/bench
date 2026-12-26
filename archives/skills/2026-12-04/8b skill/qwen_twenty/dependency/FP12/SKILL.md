<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution Dependency Chain  
**Supported Rule**: To produce `door_positions`, the sequence `calibrate_mosaic → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → resolve_door_positions` must be executed in order.  
**Applicability**: This chain is required when starting with `assembled_plan` and `source_sheets` (as in this instance) to ensure wall geometry is fully resolved before locating openings.  

**Observations**:  
- Step 6 (`resolve_door_positions`) succeeded only after prior steps (steps 1–5) completed, confirming dependencies.  
- `door_positions` was generated without needing `wall_solids` or `cut_openings`, indicating this path bypasses wall extrusion.  

**Untested Possibilities**:  
- Could `trace_rooms` be omitted if rooms are pre-defined? (Not ruled out here.)  
- Could `split_intersections` be skipped if axes are already unbroken? (Evidence shows it was necessary in this case.)  

**Resolved Cases**:  
- The trajectory rules out skipping `split_intersections` or `trace_rooms` for this deliverable.  
- `calibrate_mosaic` is critical for aligning fragments, as omitting it would leave `assembled_plan` uncalibrated.  

**Alternative Explanations**:  
- If `assembled_plan` were pre-calibrated, `calibrate_mosaic` might be redundant.  
- `resolve_door_positions` could theoretically use `wall_footprints` instead of `wall_network`, but this instance used the latter.  

**Citation**: Trajectory `R01` (FP12) confirms the chain’s validity under the given starting stock.
</trajectory_skill>

<trajectory_skill id="R02">


### Skill: **Cut Openings After Wall Extrusion and Door Positioning**  
**Supported Rule**: To produce `walls_with_openings`, the tool `cut_openings` must be applied **after** `extrude_walls` (to ensure wall solids exist) and `resolve_door_positions` (to locate openings).  
**Applicability**: Valid in cases where `wall_solids` and `door_positions` are available in the inventory.  
**Unresolved Case**: The trajectory failed to call `cut_openings`, leading to a rejected publication. This confirms the necessity of the step but does not rule out alternative paths (e.g., direct use of `cut_openings` without `resolve_door_positions` if door positions are pre-defined).  
**Citation**: Trajectory `R02` (steps 1–8) demonstrates that omitting `cut_openings` results in missing `walls_with_openings`, while `wall_solids` and `door_positions` were present.  

**Alternative Explanation**: If `door_positions` implicitly define openings in `wall_solids`, `cut_openings` might be redundant. However, the rejection of publication in `R02` rules out this possibility for the recorded conditions.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill:  
**Sequence of Processing Steps to Generate Floor Slabs**  
- **Required Chain**: `extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs`  
- **Applicability**: Valid under conditions where `assembled_plan`, `metric_mosaic`, and `source_sheets` are present in starting_stock.  

### Observations Establish:  
1. **Necessity of Wall Network**: The trajectory confirms that `wall_network` (derived from `split_axes` and `weld_endpoints`) is a prerequisite for `trace_rooms`, which in turn enables `build_floor_slabs`.  
2. **Dependency on Room Boundaries**: `trace_rooms` produces `room_boundaries`, directly feeding into `build_floor_slabs` to generate the final output.  
3. **Validation of Workflow**: The successful publication of `floor_slabs` (step 5) validates that the chain of operations is sufficient under the recorded conditions.  

### Distinguished Cases:  
- **Ruled Out**: Missing steps (e.g., omitting `split_intersections`) would prevent `wall_network` formation, invalidating `trace_rooms` and subsequent steps.  
- **Untested Possibility**: Alternative paths (e.g., using `extrude_walls` or `cut_openings` prior to `trace_rooms`) are not explored in this trajectory and remain unverified.  

### Alternative Explanations:  
- **Tool Redundancy**: Tools like `calibrate_east_sheet` or `stitch_sheets` are unused here, but their absence does not contradict the workflow’s validity.  
- **Resource Constraints**: The trajectory uses 7 work units for `build_floor_slabs`, leaving 7 units unused, suggesting potential for parallel operations in other instances.  

This skill is specific to the recorded conditions and does not generalize to all scenarios.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill:  
**Rule:** To complete the `complete_model` deliverable, the `floor_slabs` must be built before publishing.  
**Applicability:** This rule applies when the starting inventory lacks `floor_slabs` and the required output includes floor elements.  
**Observations:**  
- The trajectory failed at `publish` despite having `walls_with_openings`, `wall_solids`, and other components.  
- The starting stock did not include `floor_slabs`, and no step in the trajectory used `build_floor_slabs`.  
- The failure suggests `floor_slabs` were missing from the inventory at submission.  

**Untested Possibility:**  
The `complete_model` might require additional components beyond `walls_with_openings` (e.g., `floor_slabs`, `room_boundaries`, or `metric_mosaic`). However, the evidence does not confirm this; the rejection could stem from a single missing artifact (`floor_slabs`).  

**Ruled Out:**  
The `complete_model` does not require `calibrate_east_sheet`, `calibrate_west_sheet`, or `stitch_sheets` in this instance, as these were not part of the final inventory or the publication failure.  

**Alternative Explanations:**  
- The `publish` tool might have stricter requirements (e.g., specific order of outputs or metadata).  
- The `floor_slabs` could have been implicitly generated by another tool not listed in the trajectory.  

**Note:** This rule is provisional and derived from a single failure case. It does not establish an absolute dependency but highlights a pattern in this instance.
</trajectory_skill>

<trajectory_skill id="R05">


### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `extrude_walls → resolve_door_positions → cut_openings` is required.  
**Applicability**: This sequence is valid when `wall_solids` (from `extrude_walls`) and door positions (from `resolve_door_positions`) are dependencies for `cut_openings`.  
**Observations**:  
- Trajectory R05 confirms this workflow succeeds: `extrude_walls` generates `wall_solids`, `resolve_door_positions` provides `door_positions`, and `cut_openings` produces `walls_with_openings` (step 3).  
- The starting_stock included `wall_network` and `wall_footprints`, but these are prerequisites for `extrude_walls`, not direct inputs for `cut_openings`.  
**Unresolved Cases**:  
- If `door_positions` were already available externally, could `resolve_door_positions` be skipped? The evidence does not address this, so it remains an untested possibility.  
- Could `cut_openings` operate on non-solid walls (e.g., `wall_footprints`)? Trajectory R05 rules this out, as `cut_openings` requires `wall_solids` (produced by `extrude_walls`).  

**Citation**: Trajectory R05 (steps 1–3) validates the sequence, while the tool descriptions confirm dependencies.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill: Wall Footprints as Prerequisite for Extrusion  
**Supported Rules:**  
- **Rule 1:** `build_wall_footprints` must precede `extrude_walls` to generate `wall_solids`.  
- **Rule 2:** The absence of `wall_footprints` invalidates subsequent steps requiring wall solids (e.g., `cut_openings`).  

**Applicability:**  
- **Confirmed:** In trajectory R06, `build_wall_footprints` failed at step 6 due to missing inputs (no `wall_footprints` in available_outputs after step 5). This rules out alternative paths using `wall_network` or `wall_axes` alone for extrusion.  
- **Unresolved:** Whether `wall_network` (produced in step 5) could substitute for `wall_footprints` remains untested. The failure here does not definitively prove substitution is impossible, but the tool’s design implies `wall_footprints` are explicitly required.  

**Observations:**  
- **Step 6 Failure:** The `build_wall_footprints` tool voided the candidate, confirming dependency on unmet prerequisites.  
- **Available Outputs:** At step 5, `wall_network` existed but `wall_footprints` did not, aligning with the tool’s requirement for explicit footprints.  

**Alternative Explanations:**  
- **Possibility 1:** `wall_network` might suffice for extrusion, but evidence from this case does not confirm it.  
- **Possibility 2:** A missing intermediate step (e.g., `trace_rooms` or `calibrate_west_sheet`) could have left critical data unprocessed, though this is not directly observed.  

**Conclusion:**  
The trajectory demonstrates that `build_wall_footprints` is a required step, and its failure invalidates the workflow. Future tasks must ensure `wall_footprints` are generated before extrusion.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: Resolve Door Positions Pre-Publish  
**Supported Rule**: To fulfill the target of delivering `door_positions`, the `resolve_door_positions` tool must be executed **before** the `publish` tool. This step is required to generate the missing artifact, as evidenced by the trajectory's failure to include it in the available outputs.  

**Applicability**:  
- **Required**: The `door_positions` output is explicitly needed for the deliverable (target: "Deliver the scheduled door positions in model coordinates").  
- **Dependency**: The `resolve_door_positions` tool is the sole producer of `door_positions` (no other tool in the context list generates this output).  
- **Observation**: The trajectory’s final `publish` step failed because `door_positions` was absent from the inventory, confirmed by the absence of this output in all `available_outputs` receipts.  

**Unresolved Case**:  
- **Untested Possibility**: Could `door_positions` be derived from other outputs (e.g., `wall_solids` or `split_axes`) via an unlisted tool? The context rules out this possibility, as no tool other than `resolve_door_positions` produces `door_positions`.  

**Caveat**: This rule applies to the instance `FP12` (trajectory R07) and does not generalize to all instances. A single failure does not establish an "always" rule.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: Floor Slab Construction Dependency  
**Supported Rule**: `trace_rooms` must be followed by `build_floor_slabs` to fulfill the target of delivering floor slabs for enclosed rooms.  
**Applicability**: This rule applies when `room_boundaries` (from `trace_rooms`) is present in the inventory, as it defines the spatial scope for floor slab creation.  
**Unresolved Case**: The trajectory failed to execute `build_floor_slabs`, leaving the required output absent. This does not confirm an "always" dependency but highlights a critical missing step in the workflow.  
**Evidence**:  
- Trajectory R08's `trace_rooms` (Step 3) produced `room_boundaries`, but `build_floor_slabs` was never called.  
- The final `publish` failed due to absence of `floor_slabs` in `available_outputs`.  
**Alternative Explanation**: If `floor_slabs` were already in the starting stock, the rule might not apply. However, the starting stock explicitly lists `assembled_plan`, `metric_mosaic`, `source_sheets`, and `wall_axes`, excluding `floor_slabs`.  
**Tested Possibility**: The workflow requires `build_floor_slabs` after `trace_rooms` to meet the deliverable.  
**Untested Possibility**: If `room_boundaries` are derived from other means (e.g., `wall_network`), `build_floor_slabs` might be optional. However, the evidence here rules out this alternative.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Wall Extrusion and Opening Cuts Are Required for Complete Model  
**Supported Rules**:  
1. **Extrude Walls Before Cutting Openings**: The trajectory omitted `extrude_walls` (producing `wall_solids`), which is prerequisite for `cut_openings` (producing `walls_with_openings`). The publication rejection implies missing outputs like `walls_with_openings` are critical for the deliverable.  
2. **Door Positions Alone Are Insufficient**: `resolve_door_positions` (producing `door_positions`) was executed, but without `wall_solids`, door openings cannot be physically realized in the model.  

**Observations**:  
- The trajectory completed steps up to `resolve_door_positions` but skipped `extrude_walls` and `cut_openings`, leaving `walls_with_openings` unproduced.  
- The `publish` step failed, aligning with the absence of required wall solids and openings.  

**Untested Possibility**:  
- Could `walls_with_openings` be generated without `extrude_walls`? The evidence rules this out in this case, as `wall_solids` is explicitly required for cutting openings.  

**Alternative Explanation**:  
- The rejection might stem from missing outputs beyond wall openings (e.g., floor slabs or room boundaries), but the trajectory’s `build_floor_slabs` and `trace_rooms` steps suggest those were addressed. Thus, the critical gap remains in wall extrusion and opening cuts.  

**Applicability**: This rule applies when the deliverable requires walls with scheduled openings, necessitating `extrude_walls` and `cut_openings` after wall network formation.
</trajectory_skill>

<trajectory_skill id="R10">


### Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Wall Network Foundation:** `weld_endpoints` must precede `trace_rooms` to establish a coherent wall network for room boundary identification.  
2. **Floor and Wall Construction Order:** `build_floor_slabs` and `build_wall_footprints` must occur after `trace_rooms` to align structural elements with room boundaries.  
3. **Extrusion Dependency:** `extrude_walls` requires `wall_footprints` to generate full-height wall solids.  
4. **Door Integration:** `resolve_door_positions` and `cut_openings` depend on `wall_solids` to accurately place and cut openings.  
5. **Final Publication:** `publish` is valid only when `walls_with_openings`, `floor_slabs`, and `room_boundaries` are in the inventory.  

**Applicability:**  
This sequence is valid when the starting stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`. The trajectory demonstrates that these steps, in order, produce the required `complete_model` without conflicts.  

**Unresolved Cases:**  
- Alternative sequences (e.g., `extrude_walls` before `build_wall_footprints`) may exist but are not tested here.  
- The role of `split_axes` and `wall_axes` in wall network accuracy remains unspecified.  
- The necessity of `metric_mosaic` for calibration is implied but not explicitly validated.  

**Evidence:**  
Trajectory `R10` (successful outcome) confirms the sequence works under the given starting conditions. No irreversible failures occurred, and all outputs were available for publication.  

**Limitation:**  
This example does not establish universal rules; other configurations or tool orders might yield valid results.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Wall Openings Require Extrusion and Door Position Resolution

**Supported Rules:**  
1. **Extrude Walls First:** To enable `resolve_door_positions`, wall solids (`wall_solids`) must be generated via `extrude_walls`. The failure in trajectory R11 (step 4) rules out resolving door positions without wall solids.  
2. **Ordered Dependency Chain:** `cut_openings` (required output) depends on both `wall_solids` and `door_positions`. The trajectory’s omission of `extrude_walls` invalidated the chain, demonstrating that missing prerequisites void subsequent steps.  

**Unresolved Cases:**  
- **Alternative Path:** Could `resolve_door_positions` bypass `extrude_walls`? The evidence (R11’s failure) rules this out, as the tool’s irreversible failure suggests dependency on wall solids.  
- **Parallel Steps:** Might `split_intersections` or `weld_endpoints` precede `extrude_walls`? The trajectory’s order (axes → network → door resolution) implies these are preparatory but not prerequisites for extrusion.  

**Observations:**  
- Trajectory R11’s failure (step 4) confirms that `resolve_door_positions` cannot proceed without `wall_solids`.  
- The starting stock lacked `wall_solids`, necessitating `extrude_walls` as a missing step.  

**Applicability:**  
This skill applies to workflows requiring `walls_with_openings` as the deliverable. It mandates checking for `wall_solids` and `door_positions` before `cut_openings`, with `extrude_walls` as a critical prerequisite.  

**Citations:**  
- Trajectory R11 (step 4): `resolve_door_positions` failed due to missing `wall_solids`.  
- Public tools: `extrude_walls` produces `wall_solids`, which is a prerequisite for `cut_openings`.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill:  
**Sequence of Operations for Complete Model Assembly**  
- **Required Order**:  
  1. **Trace rooms** (`trace_rooms`) to establish `room_boundaries`.  
  2. **Build floor slabs** (`build_floor_slabs`) and **wall footprints** (`build_wall_footprints`).  
  3. **Extrude walls** (`extrude_walls`) to generate `wall_solids`.  
  4. **Resolve door positions** (`resolve_door_positions`) to determine `door_positions`.  
  5. **Cut openings** (`cut_openings`) to produce `walls_with_openings`.  
  6. **Publish** (`publish`) the final model.  

**Observations Establish**:  
- The trajectory confirms that these steps are executed in this order, producing all required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`) and completing the model.  
- `trace_rooms` is a prerequisite for building floors and walls, as `room_boundaries` are needed for subsequent steps.  
- `build_wall_footprints` must precede `extrude_walls`, as wall footprints are the basis for wall solids.  
- `resolve_door_positions` must occur before `cut_openings` to ensure openings are correctly located.  

**Untested Possibilities**:  
- Could `stitch_sheets` or `calibrate` tools be used earlier? The trajectory does not include these, but the starting stock already includes `assembled_plan`, so calibration may not be required here.  
- Could `split_intersections` or `weld_endpoints` be omitted? The trajectory skips these, but the inventory includes `split_axes` and `wall_network`, implying these steps were already completed.  

**Evidence Rules Out**:  
- Reordering steps like `extrude_walls` before `build_wall_footprints` would fail, as `wall_solids` depend on footprints.  
- Skipping `trace_rooms` would leave `room_boundaries` missing, preventing floor slab and wall construction.  

**Alternative Explanations**:  
- The starting stock’s `assembled_plan` and `metric_mosaic` may have already incorporated some steps, reducing the need for additional calibration.  
- The success of this sequence does not confirm it is the only valid path, but it is the one demonstrated here.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the intermediate outputs `wall_solids` and `door_positions` must be present. This sequence is validated by trajectory **R13**, where `cut_openings` succeeded after `extrude_walls` (yielding `wall_solids`) and `resolve_door_positions` (yielding `door_positions`).  

**Observations**:  
- **Confirmed**: `cut_openings` requires both `wall_solids` and `door_positions` as prerequisites. Trajectory R13’s successful publication confirms this dependency.  
- **Unresolved**: No evidence rules out alternative methods for determining opening positions (e.g., using `wall_network` or `split_axes` directly). However, the recorded workflow explicitly uses `resolve_door_positions`, making it the tested pathway.  

**Untested Possibility**: Could `walls_with_openings` be generated without `door_positions` (e.g., via hardcoded coordinates or other tools)? The evidence does not address this, so it remains an open question.  

**Applicability**: This rule applies to instances where the target output is `walls_with_openings` and the required inputs (`wall_solids`, `door_positions`) are available via the documented steps.
</trajectory_skill>

<trajectory_skill id="R14">


### Skill: Resolving Door Positions Requires Wall Solids  
**Supported Rule**: To generate `door_positions`, the `resolve_door_positions` tool must be applied after `extrude_walls` (to ensure `wall_solids` is available).  
**Applicability**: This rule applies when the target output is `door_positions` and `wall_solids` is present in the inventory.  
**Unresolved Case**: The trajectory omitted `resolve_door_positions`, leading to a failed submission. Cutting openings (`cut_openings`) might also precede door resolution, but this was not tested here.  
**Evidence**:  
- Trajectory R14 failed to produce `door_positions` despite having `wall_solids` (step 5).  
- `resolve_door_positions` was never invoked, confirming it is required for the deliverable.  
- The absence of `walls_with_openings` (needed for `cut_openings`) suggests alternative paths remain untested.  

**Caveat**: A single failure does not confirm `resolve_door_positions` is always required; other workflows (e.g., direct axis-based positioning) could exist but were not explored in this instance.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Building Floor Slabs Requires Room Boundaries and Wall Network  

**Supported Rules:**  
1. **Sequence Dependency:** To produce `floor_slabs`, the operations `weld_endpoints` (to generate `wall_network`) and `trace_rooms` (to generate `room_boundaries`) must precede `build_floor_slabs`.  
   - **Observation:** In trajectory R15, `weld_endpoints` (step 1) and `trace_rooms` (step 2) were executed before `build_floor_slabs` (step 3), resulting in successful output of `floor_slabs`.  
   - **Applicability:** This sequence is necessary when starting stock lacks `room_boundaries` or `wall_network`, as seen in R15's initial inventory.  

2. **Exclusivity of Room Boundaries:** The `trace_rooms` operation is required to derive `room_boundaries`, which are critical for `build_floor_slabs`.  
   - **Observation:** The starting stock included `wall_axes` and `split_axes` but not `room_boundaries`, necessitating `trace_rooms` to proceed.  
   - **Untested Possibility:** Could `room_boundaries` be inferred from `wall_axes` or `split_axes` without `trace_rooms`? The evidence does not confirm or refute this, but the trajectory explicitly uses `trace_rooms`.  

**Unresolved Cases:**  
- **Alternative Paths:** If `room_boundaries` were already available (e.g., via a different tool), could `build_floor_slabs` bypass `trace_rooms`? The trajectory does not test this scenario.  
- **Tool Redundancy:** Could `weld_endpoints` be omitted if `wall_network` were provided externally? The trajectory assumes `wall_network` must be generated, as it was not in the starting stock.  

**Citation:**  
- Trajectory R15 demonstrates that `weld_endpoints` → `trace_rooms` → `build_floor_slabs` is a valid sequence.  
- The absence of `room_boundaries` in starting stock rules out skipping `trace_rooms`.  

This skill applies to instances where `room_boundaries` and `wall_network` are not pre-existing, ensuring compliance with the workflow's dependencies.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Floor Slab Construction Dependency**

**Supported Rule:**  
To fulfill the work order requiring `floor_slabs`, the `build_floor_slabs` tool must be executed **after** establishing room boundaries (`room_boundaries`) and wall structures (`wall_solids`). This step is critical for generating the deliverable, as evidenced by the rejection of the final `publish` action in trajectory R16 when `floor_slabs` were absent.

**Applicability:**  
This rule applies when the starting inventory includes `room_boundaries` (as in R16) and wall solids (`wall_solids`) are already constructed. The absence of `floor_slabs` in the final inventory directly correlates with the publication rejection, confirming the necessity of this step.

**Unresolved Cases:**  
- **Alternative Explanation:** Could `floor_slabs` be derived from other outputs (e.g., `metric_mosaic` or `assembled_plan`)? The evidence does not rule this out, as the trajectory did not test this possibility.  
- **Tool Order Ambiguity:** The sequence of `build_floor_slabs` relative to `cut_openings` or `resolve_door_positions` remains untested. The current trajectory assumes wall openings are resolved before floor slabs, but this may not always be required.

**Citation:**  
Trajectory R16's failed publication (`publication_rejected`) confirms that `floor_slabs` were missing, establishing the dependency. The absence of `build_floor_slabs` in the steps validates this rule as a provisional requirement.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill:  
**Sequence of Operations for Complete Model Generation**  
- **Established Rules**:  
  1. **Wall Network Formation**: `split_intersections` → `split_axes`, followed by `weld_endpoints` → `wall_network` is required to create a coherent wall structure.  
  2. **Room Boundaries**: `trace_rooms` produces `room_boundaries`, which is necessary for defining enclosed spaces.  
  3. **Floor and Wall Construction**: `build_floor_slabs` and `build_wall_footprints` must precede `extrude_walls` → `wall_solids` to generate full-height walls.  
  4. **Door Positioning**: `resolve_door_positions` → `door_positions` is critical for scheduling openings, though **cut_openings** (which produces `walls_with_openings`) is **untested** in this trajectory.  

- **Untested Possibility**:  
  The rejection of `publish` in trajectory R17 suggests that `walls_with_openings` might be a required artifact for the `complete_model`. However, this step was **not executed** in the sequence, leaving ambiguity about whether it is mandatory or if alternative steps (e.g., using `door_positions` directly) suffice.  

- **Evidence Rules Out**:  
  The absence of `walls_with_openings` in the final inventory (before `publish`) directly correlates with the publication rejection, implying that **door openings are explicitly required** for model completeness. This rules out the possibility that `door_positions` alone satisfies the requirement without further processing.  

- **Alternative Explanations**:  
  - The `metric_mosaic` or `assembled_plan` might have been insufficient for validation, though these were present in the inventory.  
  - Resource constraints (e.g., `work_units` or `remaining_calls`) could have indirectly caused the rejection, but the trajectory shows sufficient resources at the time of `publish`.  

**Note**: This skill is provisional, as the absence of `cut_openings` in the trajectory does not definitively confirm or deny its necessity.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Wall Openings Workflow  
**Supported Rules:**  
1. **Sequential Dependency:** To produce `walls_with_openings`, the following steps must occur in order:  
   - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
   - This sequence ensures wall solids (`wall_solids`) are generated before openings are located (`door_positions`) and cut.  

2. **Inventory Prerequisites:**  
   - Starting stock must include `assembled_plan`, `floor_slabs`, `metric_mosaic`, `room_boundaries`, `source_sheets`, `split_axes`, `wall_axes`, `wall_network` (as seen in trajectory R18).  
   - Intermediate outputs like `wall_solids` and `door_positions` are required for `cut_openings`.  

**Applicability:**  
- Valid for tasks requiring `walls_with_openings` as the deliverable.  
- Assumes starting stock includes foundational outputs (e.g., `assembled_plan`, `wall_network`).  

**Unresolved Cases:**  
- **Alternative Path:** Could `wall_network` (from starting stock) replace `build_wall_footprints`? The trajectory rules out this possibility, as `build_wall_footprints` was executed and `wall_solids` was produced, suggesting it is a mandatory step.  
- **Tool Redundancy:** Tools like `trace_rooms` or `stitch_sheets` (present in starting stock) were not used, implying they are not required for this workflow.  

**Citation:**  
- Trajectory R18 demonstrates successful completion via the above steps, with `walls_with_openings` achieved after `cut_openings`.  
- No irreversible failures or voided candidates occurred, validating the sequence.  

**Note:** This skill does not generalize to all instances (e.g., workflows without `wall_network` or requiring calibration steps).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill:  
**Sequence for Generating Walls with Openings**  
- **Rule**: To produce `walls_with_openings`, first execute `resolve_door_positions` to obtain `door_positions`, then apply `cut_openings` using `door_positions` as input. This sequence is required when `wall_solids` (from `extrude_walls`) are already available in the inventory.  
- **Applicability**: Valid when `wall_solids` exist and door openings need to be scheduled.  
- **Unresolved Cases**: If `door_positions` are missing, this sequence fails; alternative steps (e.g., deriving positions from other outputs like `wall_network`) may be required.  
- **Evidence**: Trajectory `R19` confirms success via `resolve_door_positions` → `cut_openings` after `extrude_walls`.  

### Observations:  
- **Supported**: The order `extrude_walls` → `resolve_door_positions` → `cut_openings` completes the task.  
- **Ruled Out**: Attempting `cut_openings` without `door_positions` (e.g., directly on `wall_solids`) would fail, as seen in failed episodes (not shown here).  
- **Alternative Explanations**: If `door_positions` were derived from `wall_network` instead of being explicitly resolved, the sequence might vary, but this instance confirms the `resolve_door_positions` step.  

This skill is provisional and applies to the specific conditions of the instance, not universal rules.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Wall and Door Integration Workflow  
**Supported Rules**:  
1. **Extrude Walls Before Door Resolution**: To create walls_with_openings, wall_solids (from `extrude_walls`) must precede `resolve_door_positions`, as door positions depend on wall geometry.  
2. **Sequential Processing for Openings**: `cut_openings` requires `door_positions` and `wall_solids` as inputs, establishing a dependency chain: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
3. **Final Publication**: The `publish` tool requires `walls_with_openings` and `floor_slabs` (from starting_stock) to fulfill the "complete_model" deliverable.  

**Applicability**: Valid for trajectories where wall footprints, extrusion, and door positioning are necessary steps.  

**Unresolved Cases**:  
- **Alternative Order**: Could `resolve_door_positions` be applied to 2D footprints (e.g., `wall_footprints`) instead of 3D solids? The evidence here uses `wall_solids`, but this remains untested.  
- **Tool Dependencies**: The role of `wall_network`/`split_axes` (in starting_stock) is unexplored; they may or may not influence wall construction.  

**Cited Trajectory**:  
- **R20**: Confirmed sequence of `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish` led to successful publication.  

**Note**: This workflow is provisional and assumes the necessity of 3D wall solids for door positioning, which may not generalize to all scenarios.
</trajectory_skill>