<trajectory_skill id="R01">


### Skill: Door Position Resolution Dependency  
**Supported Rule**:  
In the context of delivering `door_positions` as the required output, the `resolve_door_positions` tool is necessary and sufficient when preceded by `trace_rooms`, `weld_endpoints`, and `split_intersections`. This sequence ensures the wall network and room boundaries are resolved, enabling accurate door positioning.  

**Observations**:  
- Trajectory **R01** (FP12) confirms that `resolve_door_positions` produces the required `door_positions` output after prior steps (`trace_rooms`, `weld_endpoints`, `split_intersections`).  
- The final `publish` action succeeds only after `door_positions` is available, validating its critical role.  

**Untested Possibility**:  
Alternative workflows might omit `split_intersections` or `weld_endpoints`, but the evidence rules out this possibility in this instance. The `door_positions` output depends on the wall network (`wall_network`) and room boundaries (`room_boundaries`), which require these steps.  

**Unresolved Case**:  
The skill does not generalize to cases where `door_positions` might be derived from other tools (e.g., `cut_openings`), but the provided tools explicitly link `resolve_door_positions` to the required output. Thus, this rule applies strictly to the given instance.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: **Cut Openings After Resolving Door Positions and Extruding Walls**

**Supported Rules:**  
1. **Cut Openings Dependency:** To produce `walls_with_openings`, the tool `cut_openings` must be applied **after** obtaining `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
   - **Applicability:** This is inferred from the trajectory’s failure to include `cut_openings` before publication, despite `wall_solids` and `door_positions` being available by Step 7.  
   - **Observations:** The trajectory’s Step 8 (`publish`) failed because `walls_with_openings` was missing, confirming the necessity of `cut_openings` for the deliverable.  

2. **Order of Operations:**  
   - `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`  
   - **Rationale:** The sequence ensures wall solids exist, door positions are resolved, and openings are cut before finalizing the deliverable.  

**Unresolved Cases:**  
- **Alternative Path:** Could `resolve_door_positions` implicitly modify `wall_solids` without `cut_openings`?  
  - **Evidence Rules Out:** The trajectory’s Step 7 includes `door_positions` but not `walls_with_openings`, and the `cut_openings` tool explicitly requires both `wall_solids` and `door_positions` as inputs.  
- **Tool Reusability:** Could `cut_openings` be applied earlier (e.g., after `split_intersections`)?  
  - **Evidence Supports:** The trajectory’s Step 6 produces `wall_solids`, and Step 7 produces `door_positions`, making them available for `cut_openings` at Step 8.  

**Citation:**  
- Trajectory `R02` (FP12) failed due to missing `walls_with_openings` at publication.  
- Step 7’s `available_outputs` confirms `wall_solids` and `door_positions` were present but unutilized.  

**Note:** This skill applies to instances where `walls_with_openings` is required, but does not generalize to cases where door positions are absent or wall solids are not extruded.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Room Boundary Tracing as a Prerequisite for Floor Slab Construction

**Supported Rule:**  
To produce `floor_slabs`, the intermediate output `room_boundaries` must be generated via the `trace_rooms` tool. This is evidenced by the successful trajectory (R03) where `trace_rooms` was executed before `build_floor_slabs`, resulting in valid `floor_slabs` and task completion.

**Applicability:**  
This rule applies to instances where the target deliverable is `floor_slabs` and the starting inventory includes an `assembled_plan` (to infer room enclosures). The workflow assumes that `room_boundaries` are required to define the spatial extents for slab construction.

**Unresolved Cases:**  
- **Calibration Dependency:** The trajectory did not use `calibrate_east_sheet`, `calibrate_west_sheet`, or `calibrate_mosaic`. While the starting stock includes `metric_mosaic`, the success of the task suggests calibration may not be mandatory here, but this remains untested.  
- **Alternative Paths:** The absence of `door_positions` or `walls_with_openings` implies that openings are not required for this task, but this could vary across instances.  

**Evidence-Ruled Out:**  
- Repeating `trace_rooms` or omitting it would fail, as the trajectory’s success depends on its execution before `build_floor_slabs`.  
- The use of `split_intersections` or `weld_endpoints` is unnecessary for this specific deliverable, as the task succeeded without them.  

**Caveat:**  
This rule is instance-specific. A single successful trajectory cannot confirm this as a universal requirement. Other workflows might involve different dependencies (e.g., wall solids or door positions).
</trajectory_skill>

<trajectory_skill id="R04">


### Skill: **Mandatory Floor Slabs Construction Before Publication**  
**Supported Rule**: The `build_floor_slabs` tool must be executed before the `publish` tool to fulfill the `complete_model` deliverable.  
**Applicability**: This rule applies when the starting inventory lacks `floor_slabs` and the target requires "room floors and walls with door openings."  
**Observations**:  
- Trajectory R04 failed publication despite having `walls_with_openings` but missing `floor_slabs` (not in `starting_stock` or intermediate outputs).  
- The `build_floor_slabs` step was omitted, indicating it is a prerequisite for `complete_model`.  
**Unresolved Case**: If `floor_slabs` were already present in the starting inventory, this rule would not apply. However, the evidence here rules out such a scenario.  
**Alternative Explanation**: The `complete_model` might theoretically be achievable without floor slabs, but the rejection of publication in R04 confirms that floor slabs are explicitly required.  
**Citation**: Trajectory R04 (step 5 publication rejection) validates the necessity of `floor_slabs` for successful delivery.
</trajectory_skill>

<trajectory_skill id="R05">


### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, first extrude walls into solids (`extrude_walls`), then resolve door positions (`resolve_door_positions`), and finally cut openings using the resolved positions (`cut_openings`).  
**Applicability**: Valid when `wall_solids` and `door_positions` are required intermediates, and the target output is `walls_with_openings`.  
**Unresolved Cases**:  
- If door positions are pre-defined (e.g., via `split_axes` or `wall_network`), `resolve_door_positions` may be skipped, but this trajectory rules out such an alternative.  
- The order of `extrude_walls` and `resolve_door_positions` is critical; reversing them would fail due to missing inputs.  
**Cited Evidence**:  
- Trajectory R05: `extrude_walls` (step 1) produced `wall_solids`, which was a prerequisite for `cut_openings` (step 3).  
- `resolve_door_positions` (step 2) provided necessary input for `cut_openings`.  
- The sequence was validated by the successful publication of `walls_with_openings` (step 4).  
**Alternative Explanation**: If `door_positions` were derived from `split_axes` or `wall_network` (as in other workflows), `resolve_door_positions` might be redundant. However, this trajectory confirms that `resolve_door_positions` is required here.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill: Avoid Redundant Wall Footprint Construction  
**Supported Rules**:  
- **If** `wall_network` is already available, **do not** call `build_wall_footprints` before `extrude_walls`.  
- **If** `wall_solids` is required for `cut_openings`, ensure `wall_footprints` is generated via `build_wall_footprints` or an alternative path.  

**Observations**:  
- In trajectory **R06**, `build_wall_footprints` was called after `weld_endpoints` (step 6), but the candidate was voided, ending the order.  
- The inventory at step 5 included `wall_network` but not `wall_footprints`, suggesting the tool might have been applied redundantly or incorrectly.  
- The failure rules out using `wall_network` directly for `extrude_walls` (since `extrude_walls` requires `wall_footprints` as input).  

**Unresolved Cases**:  
- **Untested possibility**: Could `wall_network` implicitly provide the data needed for `extrude_walls` without `wall_footprints`?  
- **Evidence rules out**: Directly using `wall_network` for `extrude_walls` in this context, as the tool failed when attempting to generate `wall_footprints`.  

**Alternative Explanations**:  
- The failure might stem from missing prerequisites for `build_wall_footprints` (e.g., unlisted inputs).  
- The sequence could require `trace_rooms` or `calibrate_east_sheet/west_sheet` to generate `wall_footprints` before `extrude_walls`.  

**Applicability**: Valid only if `wall_footprints` is explicitly required for `extrude_walls` (as per tool definitions). This skill avoids unnecessary steps but does not guarantee success without verifying input dependencies.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: **Resolve Door Positions via `resolve_door_positions`**
- **Supported Rule**: To deliver `door_positions`, the `resolve_door_positions` tool must be applied after wall axes or solids are established (e.g., `wall_axes`, `wall_solids`, or `split_axes`). This step is critical for locating openings in model coordinates.
- **Applicability**: Required when the target output is `door_positions` and the inventory lacks this artifact. The trajectory rules out omitting this step, as evidenced by the failed publication in `R07` (no `door_positions` in final inventory).
- **Unresolved Case**: If `wall_solids` or `wall_axes` are absent, alternative tools (e.g., `cut_openings`) might be needed first. However, in this instance, the inventory included `split_axes` and `wall_network`, which are prerequisites for `resolve_door_positions`.
- **Citation**: Trajectory `R07` (step 4 failure) confirms that `door_positions` was absent at submission, validating the necessity of `resolve_door_positions` for success.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: **Room Boundaries to Floor Slabs**
**Supported Rule**:  
After identifying room boundaries via `trace_rooms`, the next required step is to build floor slabs using `build_floor_slabs`. This is necessary to fulfill the deliverable of "floor_slabs" for all enclosed rooms.  

**Applicability**:  
This rule applies when `trace_rooms` has been successfully executed (producing `room_boundaries`) and the target output `floor_slabs` is missing from the inventory. The sequence ensures room boundaries inform slab construction.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `build_floor_slabs` require additional prerequisites (e.g., wall network or metric calibration) not explicitly checked in this trajectory?  
- **Evidence Rules Out**: The trajectory’s failure to call `build_floor_slabs` directly after `trace_rooms` confirms its absence in the steps, despite `room_boundaries` being available.  

**Observations**:  
- Trajectory `R08` traces rooms (step 3) but skips `build_floor_slabs`, leading to missing `floor_slabs` at submission (step 5).  
- `build_wall_footprints` was used instead, which does not address the required deliverable.  

**Alternative Explanations**:  
- The order might require `extrude_walls` or `cut_openings` before `build_floor_slabs`, but this is not validated here.  
- Resource constraints (e.g., work units) might have prevented `build_floor_slabs`, though the remaining work units (8) suggest feasibility.  

**Citation**: Trajectory `R08` (steps 1–5) demonstrates the absence of `build_floor_slabs` as the critical missing step.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Completing the Model Requires Extruding Walls and Cutting Openings

**Supported Rules:**  
1. **Extrude Walls First:** To generate wall solids (`wall_solids`), the `extrude_walls` tool must be used before cutting openings. This step is necessary for creating the structural walls required to schedule door openings.  
   - **Observation (R09, Step 7):** The `publish` tool failed, indicating the `complete_model` output was incomplete. The `wall_solids` (required for `walls_with_openings`) were absent from the inventory, as `extrude_walls` was never executed.  

2. **Cut Openings After Extrusion:** The `cut_openings` tool depends on `wall_solids` to create `walls_with_openings`. This step must follow `extrude_walls` and precede `resolve_door_positions` to ensure openings are physically integrated into the walls.  
   - **Observation (R09, Step 6):** `resolve_door_positions` was executed without `walls_with_openings`, suggesting the missing `cut_openings` step caused the incomplete model.  

3. **Resolve Door Positions Last:** Once walls with openings are created, `resolve_door_positions` finalizes the model by aligning door placements with the wall network.  
   - **Observation (R09, Step 6):** `door_positions` were generated, but the absence of `walls_with_openings` invalidated the model’s completeness.  

**Untested Possibility:**  
- Could `resolve_door_positions` suffice without `cut_openings`? The evidence rules this out (R09’s failed publication). However, alternative workflows (e.g., using pre-existing wall solids) might bypass `extrude_walls`, but this instance’s starting stock does not include `wall_solids`.  

**Unresolved Cases:**  
- If `wall_solids` were already present in the starting stock, `extrude_walls` might be redundant. However, the trajectory’s starting stock includes only `assembled_plan`, `metric_mosaic`, and `source_sheets`, implying `wall_solids` must be generated.  
- The order of `split_intersections` and `weld_endpoints` (steps 2–3) may vary without affecting the final model, but this instance’s steps are not sufficient to confirm.  

**Applicability:**  
This skill applies to workflows requiring walls with openings. It does not establish an "always" rule (e.g., `extrude_walls` may be optional in other contexts) but confirms its necessity in this instance.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Assembly Sequence  
**Supported Rules**:  
1. **Wall Network Foundation**: `weld_endpoints` must precede `extrude_walls` and `trace_rooms` to establish a coherent wall network (`wall_network`).  
2. **Room Boundaries**: `trace_rooms` requires `wall_network` and `split_axes` to define room boundaries (`room_boundaries`).  
3. **Structural Layers**: `build_floor_slabs` and `build_wall_footprints` must occur before `extrude_walls` to generate foundational geometry (`floor_slabs`, `wall_footprints`, `wall_solids`).  
4. **Door Integration**: `resolve_door_positions` (using `door_positions`) and `cut_openings` depend on `wall_solids` to modify walls with openings (`walls_with_openings`).  
5. **Final Publication**: `publish` requires all artifacts (`assembled_plan`, `floor_slabs`, `walls_with_openings`, `room_boundaries`, `metric_mosaic`) to be present in the inventory.  

**Applicability**: Valid when starting stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`.  

**Unresolved Cases**:  
- **Alternative Order**: Could `split_intersections` or `calibrate_east_sheet` be interleaved without disrupting the sequence? The trajectory does not test this.  
- **Redundancy**: Is `metric_mosaic` strictly necessary for `assembled_plan` calibration, or could it be omitted? The evidence does not address this.  

**Observations**:  
- Trajectory R10 successfully completes the task by following the above steps, confirming the sequence’s validity under the given conditions.  
- No irreversible failures occurred, but the example does not rule out other valid sequences (e.g., parallel processing of calibration steps).  

**Caveat**: This skill is provisional and applies only to the observed instance. Other configurations or constraints may alter the required order.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill:  
**Rule:** To produce `walls_with_openings`, the step `resolve_door_positions` must be executed *before* `cut_openings`, and it requires a valid `wall_network` or equivalent spatial data.  

**Applicability:**  
- **Established by Observations:** The trajectory failed at `resolve_door_positions` (step 4), indicating the tool could not complete processing with the inventory at that time. The available outputs after step 3 included `wall_network`, but the failure suggests missing dependencies (e.g., door schedules, coordinate mappings, or unprocessed wall data).  
- **Untested Possibility:** The absence of `wall_solids` (required for `cut_openings`) might mean `resolve_door_positions` cannot proceed without first extruding walls (`extrude_walls`). This is untested because the trajectory skipped `extrude_walls` entirely.  
- **Ruled Out:** The evidence rules out the possibility that `resolve_door_positions` could succeed with the inventory after step 3. The failure implies either missing inputs (e.g., door data) or an incorrect sequence (e.g., needing `wall_solids` first).  

**Alternative Explanations:**  
1. The `resolve_door_positions` tool might require an unlisted input (e.g., a door schedule or coordinate grid) not present in the inventory.  
2. The `wall_network` from step 3 might lack positional data for openings, making `resolve_door_positions` ineffective without additional processing (e.g., `trace_rooms` or `extract_wall_axes`).  
3. The failure could stem from a tool-specific error (e.g., version mismatch) rather than inventory limitations.  

**Note:** This skill is provisional and applies only to the instance’s conditions. A single failure does not confirm a general rule.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill:  
**Sequence of Processing Steps for Complete Model Assembly**  
In the trajectory R12, the successful completion of the work order required the following ordered processing steps:  
1. **Trace rooms** to establish `room_boundaries`.  
2. **Build floor slabs** using `floor_slabs`.  
3. **Construct wall footprints** to generate `wall_footprints`.  
4. **Extrude walls** into full-height solids (`wall_solids`).  
5. **Resolve door positions** to determine `door_positions`.  
6. **Cut openings** in walls to produce `walls_with_openings`.  
7. **Publish** the final deliverable `complete_model` once all prerequisites are met.  

**Observations Establish:**  
- The sequence ensures all required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, etc.) are generated and available for the final publication.  
- The starting_stock included `assembled_plan` and `metric_mosaic`, which were not modified, indicating they are prerequisites or intermediate artifacts.  
- The order of operations (e.g., extruding walls before cutting openings) aligns with logical dependencies (walls must exist before openings are cut).  

**Untested Possibilities:**  
- Alternative sequences (e.g., resolving door positions before extruding walls) might still work in other cases, but this trajectory does not validate or invalidate them.  
- The role of `split_axes` or `wall_network` in this instance is untested; their absence from the final deliverable suggests they are intermediate steps not required for publication.  

**Ruled Out in This Case:**  
- Repeating completed steps (e.g., recalibrating sheets) would void the candidate, as confirmed by the irreversible failure mechanism.  
- Missing inputs (e.g., lacking `door_positions` before `cut_openings`) would prevent the workflow from proceeding, but this trajectory avoided such errors.  

**Unresolved Cases:**  
- The necessity of `metric_mosaic` and `assembled_plan` for the final deliverable remains untested; their inclusion in starting_stock may be coincidental or required for alignment.  
- The exact criteria for "complete_model" acceptance (e.g., whether all outputs must be present) are not explicitly defined in the trajectory.  

This skill applies specifically to the instance R12 and cannot be generalized as an absolute rule. Alternative workflows may exist, but this trajectory demonstrates a valid path.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Wall Openings Workflow  
**Supported Rules:**  
1. **Sequence Dependency:** To produce `walls_with_openings`, the following steps must be executed in order:  
   - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
   - This sequence ensures wall solids (`wall_solids`) are generated from footprints, door positions are resolved for openings, and openings are cut into walls.  

2. **Necessity of Door Positioning:** `resolve_door_positions` is required to determine the coordinates for openings, as evidenced by its inclusion in the successful trajectory (R13).  

**Unresolved Cases:**  
- **Alternative Pathways:** Could `resolve_door_positions` be bypassed if door placements are pre-defined? The evidence does not test this scenario.  
- **Tool Redundancy:** Could `build_wall_footprints` be replaced by `wall_network` (already in starting_stock)? The trajectory explicitly uses `build_wall_footprints`, so this remains untested.  

**Observations:**  
- Trajectory R13 confirms the sequence works, producing `walls_with_openings` with valid outputs.  
- No irreversible failures occurred, validating the steps' correctness under the recorded conditions.  

**Caveats:**  
- This sequence is provisional; deviations (e.g., omitting `resolve_door_positions`) may fail, but this instance does not test such cases.  
- Starting_stock includes `wall_network`, but the trajectory prioritizes `build_wall_footprints`, suggesting tool-specific rules not yet explored.
</trajectory_skill>

<trajectory_skill id="R14">


### Skill: Resolving Door Positions Requires Explicit Calibration  
**Supported Rules**:  
- **Necessity of `resolve_door_positions`**: The trajectory failed to produce `door_positions`, the required output for the task. This step is explicitly needed to locate openings in model coordinates, as no other tool generates this output.  
- **Dependency on Wall Solids**: `resolve_door_positions` requires inputs like `wall_solids` (produced by `extrude_walls`) or `walls_with_openings` (produced by `cut_openings`). The trajectory included `extrude_walls` but omitted `cut_openings`, leaving unresolved openings.  

**Applicability**:  
- **Required in All Cases**: The absence of `door_positions` in the final inventory (trajectory R14) confirms that `resolve_door_positions` must be executed before publication.  
- **Order Dependency**: This step must follow wall extrusion (`extrude_walls`) to ensure wall solids exist for positioning.  

**Unresolved Cases**:  
- **Alternative Inputs**: Could `wall_network` or `split_axes` suffice as inputs for `resolve_door_positions`? The evidence does not test this, as the trajectory skipped the step entirely.  
- **Tool Reusability**: The tool `resolve_door_positions` is single-use, but its absence here does not rule out its necessity in other workflows.  

**Cited Observations**:  
- Trajectory R14’s final inventory lacked `door_positions` (step 6).  
- `cut_openings` was not executed, leaving openings unprocessed.  
- `extrude_walls` was completed, but `resolve_door_positions` was omitted.  

**Conclusion**: The failure in R14 rules out omitting `resolve_door_positions` when `door_positions` is required. However, this single case does not establish whether alternative inputs or tool reorderings could suffice.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Floor Slab Construction Sequence

**Supported Rule**:  
To deliver floor slabs for enclosed rooms, the sequence `weld_endpoints → trace_rooms → build_floor_slabs` is required when starting stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`. This sequence ensures wall networks and room boundaries are established before slab creation.

**Applicability**:  
Valid for trajectories where:  
- Starting stock contains `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`.  
- The target is to produce `floor_slabs` via `build_floor_slabs`.  

**Unresolved Cases**:  
- **Alternative Path**: If `room_boundaries` are pre-existing (e.g., from prior steps not shown), `trace_rooms` might be skipped. However, this case rules out skipping `trace_rooms` when `wall_network` and `split_axes` are present.  
- **Tool Dependency**: The sequence assumes `weld_endpoints` and `trace_rooms` are necessary for slab generation, but other workflows (e.g., using `wall_solids` directly) could theoretically exist.  

**Cited Evidence**:  
- Trajectory `R15` (FP12) confirms success via `weld_endpoints → trace_rooms → build_floor_slabs` (steps 1–3).  
- `build_floor_slabs` requires `room_boundaries` (produced by `trace_rooms`) and `wall_network` (produced by `weld_endpoints`).  
- No evidence supports bypassing `trace_rooms` or altering the order.  

**Excluded Possibilities**:  
- Using `door_positions` or `cut_openings` is unnecessary here, as the deliverable focuses on slabs, not openings.  
- Repeating `weld_endpoints` or `trace_rooms` is invalid due to single-use processing constraints.  

This skill is provisional and applies only to the observed conditions in `R15`. Other instances may require adjustments based on differing starting stocks or deliverables.
</trajectory_skill>

<trajectory_skill id="R16">


### Skill: Building Floor Slabs Requires Prior Wall Processing  
**Supported Rule**: To deliver floor slabs (`floor_slabs`), the `build_floor_slabs` tool must be executed **after** wall solids (`wall_solids`) and openings (`walls_with_openings`) are finalized.  
- **Observations from R16**: The trajectory failed at `publish` because `floor_slabs` was absent. The steps completed included `extrude_walls` (producing `wall_solids`) and `cut_openings` (producing `walls_with_openings`), but `build_floor_slabs` was never called. This establishes that the missing tool directly caused the rejection.  
- **Untested Possibility**: Could `floor_slabs` have been generated from earlier outputs like `room_boundaries`? The evidence rules this out, as `room_boundaries` alone does not imply slab construction.  
- **Alternative Explanation**: If `floor_slabs` were already in `starting_stock`, the failure would not occur. However, the initial inventory explicitly lists `starting_stock` without `floor_slabs`, confirming it must be produced.  

**Applicability**: This rule applies when the target output is `floor_slabs` and the inventory includes `wall_solids`/`walls_with_openings` but not `floor_slabs`.  
**Unresolved Case**: If `floor_slabs` could be derived from unlisted starting outputs (e.g., `metric_mosaic`), the rule might not hold. However, the evidence confirms the need for explicit construction.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Mandatory Step for Door Openings**

**Supported Rule**:  
To fulfill the requirement for scheduled door openings in the complete model, **`cut_openings`** must be executed **after** **`resolve_door_positions`** and **`extrude_walls`** to produce **`walls_with_openings`**. This step is critical for integrating door positions into the wall solids.

**Applicability**:  
This rule applies when the target deliverable includes walls with scheduled openings (e.g., doors), and the inventory contains **`door_positions`**, **`wall_solids`**, and **`wall_footprints`**. It is required in trajectories where **`walls_with_openings`** is a prerequisite for publication.

**Unresolved Cases**:  
- **Alternative Explanation**: If **`walls_with_openings`** is absent, the failure might stem from missing **`wall_solids`** (e.g., if **`extrude_walls`** was skipped). However, the trajectory confirms **`wall_solids`** exists, so the root cause is definitively the absence of **`cut_openings`**.  
- **Test Case Limitation**: A single trajectory (R17) cannot confirm whether **`cut_openings`** is universally mandatory or context-dependent (e.g., if openings are pre-defined).  

**Citation**:  
Trajectory R17 observes that **`cut_openings`** was omitted, leading to **`walls_with_openings`** missing at publication. This rules out the possibility of skipping **`cut_openings`** in similar cases.  

**Actionable Insight**:  
Ensure **`cut_openings`** is included in workflows requiring door openings, as resolving positions alone does not modify wall geometry.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: Wall Openings Require Door Position Resolution  
**Supported Rules**:  
1. **Sequence Dependency**: To produce `walls_with_openings`, the steps `resolve_door_positions` and `cut_openings` must follow `extrude_walls` (which depends on `build_wall_footprints`).  
   - **Applicability**: Confirmed by trajectory R18, where `resolve_door_positions` (step 3) and `cut_openings` (step 4) were critical to achieving the target output.  
   - **Observation**: The `walls_with_openings` output was only available after resolving door positions (step 3) and cutting openings (step 4).  

2. **Prerequisite Inputs**: `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) are mandatory inputs for `cut_openings`.  
   - **Applicability**: Validated by the trajectory’s inventory progression, where `wall_solids` and `door_positions` were present before `cut_openings` was executed.  

**Unresolved Cases**:  
- **Alternative Path**: Could `cut_openings` be executed without `resolve_door_positions`?  
  - **Ruled Out**: The trajectory explicitly requires `resolve_door_positions` to generate `door_positions`, which is a prerequisite for `cut_openings` (as `cut_openings` depends on model coordinates for openings).  
- **Starting Stock Overlap**: Could `wall_network` or `wall_axes` (from starting stock) replace `build_wall_footprints`?  
  - **Untested**: The trajectory used `build_wall_footprints` but did not leverage existing `wall_network` or `wall_axes`. This could be an alternative, but the evidence does not confirm or refute it.  

**Caveats**:  
- This skill applies to cases where door positions are not precomputed (e.g., missing `door_positions` in starting stock).  
- The sequence assumes `wall_solids` are explicitly generated; if they are already present (e.g., from starting stock), `extrude_walls` may be skipped.  

**Cited Evidence**: Trajectory R18 (steps 1–4) confirms the sequence’s validity but does not test alternatives.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Wall Openings Require Sequential Extrusion, Door Positioning, and Cutting  

**Supported Rules:**  
1. **Extrude walls first** (`extrude_walls`) to generate `wall_solids`, which are prerequisites for determining door positions.  
2. **Resolve door positions** (`resolve_door_positions`) using `wall_solids` to define openings.  
3. **Cut openings** (`cut_openings`) after resolving door positions to produce `walls_with_openings`.  

**Applicability:**  
This sequence is required when the target deliverable includes walls with scheduled door openings. The starting inventory must include `wall_solids` (from `extrude_walls`) and other foundational outputs like `assembled_plan` or `room_boundaries` to ensure compatibility with downstream steps.  

**Unresolved Cases:**  
- If `wall_solids` are missing from the inventory, `resolve_door_positions` or `cut_openings` cannot proceed, necessitating prior extrusion.  
- Alternative workflows (e.g., calibrating fragments via `calibrate_east_sheet` or `calibrate_west_sheet`) are unrelated to this skill and may coexist independently.  

**Cited Evidence:**  
- **Trajectory R19** confirms successful completion via `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
- Observations show `walls_with_openings` is only generated after `door_positions` and `wall_solids` are available, ruling out reverse dependencies.  

**Note:** This sequence does not apply to cases where openings are pre-defined without wall extrusion (e.g., structural elements pre-existing in `starting_stock`).
</trajectory_skill>

<trajectory_skill id="R20">


### Skill: Constructing a Complete Model with Door Openings  
**Supported Rules**:  
1. **Wall Preparation Sequence**: To produce `walls_with_openings`, the workflow requires:  
   - `extrude_walls` (to generate `wall_solids`)  
   - `resolve_door_positions` (to determine door placements)  
   - `cut_openings` (to apply openings to walls).  
   This sequence is validated by trajectory **R20**, where these steps were executed in order without conflicts.  

2. **Final Assembly Dependency**: The `publish` tool requires `walls_with_openings`, `floor_slabs`, and `assembled_plan` to be present in the inventory. Trajectory **R20** confirms this, as the final `publish` step succeeded only after all three outputs were available.  

**Unresolved Cases**:  
- **Alternative Order of Operations**: While the trajectory shows `extrude_walls` preceding `resolve_door_positions`, the rules do not explicitly mandate this order. Other sequences (e.g., resolving door positions first) might be valid but were not tested in this instance.  
- **Role of `assembled_plan`**: The starting stock already included `assembled_plan`, so its presence was not contingent on prior steps. However, its integration with `walls_with_openings` and `floor_slabs` for the final model remains an untested hypothesis.  

**Evidence Rules Out**:  
- **Redundant Steps**: Tools like `calibrate_east_sheet` or `trace_rooms` were not used in the successful trajectory, indicating they are unnecessary for this specific deliverable.  
- **Missing Intermediate Outputs**: The workflow does not require `split_axes` or `wall_network` for the final model, as they were already present in the starting stock.  

**Applicability**: This skill applies to instances where the starting stock includes `assembled_plan`, `floor_slabs`, and `wall_footprints`, and the target deliverable is a complete model with door openings.
</trajectory_skill>