<trajectory_skill id="R01">


### Provisional Skill: Resolving Door Positions Requires Wall Network Formation

**Supported Rule**:  
To achieve the target output `door_positions`, the trajectory demonstrates that **resolving door positions** (`resolve_door_positions`) must follow the creation of a **wall network** (`wall_network`). This is evidenced by the sequence in trajectory R01, where `weld_endpoints` (producing `wall_network`) precedes `resolve_door_positions` (producing `door_positions`). The wall network is critical for locating openings in model coordinates.

**Applicability**:  
This rule applies when the deliverable requires `door_positions` and the workflow includes assembling wall data (e.g., via `stitch_sheets`, `extract_wall_axes`, `split_intersections`, and `weld_endpoints`). It assumes the availability of calibrated fragments (`east_metric`, `west_metric`) and an assembled plan (`assembled_plan`).

**Unresolved Cases**:  
- **Alternative Pathways**: The trajectory does not use `extrude_walls` or `build_floor_slabs`, yet achieves the target. This suggests that wall network formation alone may suffice for resolving door positions, but further testing is required to confirm if this is a general rule or an instance-specific exception.  
- **Dependency Scope**: The rule does not address whether `build_wall_footprints` or `trace_rooms` are required in other scenarios, as these steps were absent in R01.  

**Ruled Out Possibility**:  
The evidence rules out the necessity of `extrude_walls` or `build_floor_slabs` for resolving door positions in this instance. However, this does not invalidate their use in other workflows, as the single example cannot establish an "always" rule.  

**Citation**:  
Trajectory R01 (FP05) confirms that `resolve_door_positions` succeeds when `wall_network` is present, with no reliance on floor slab or wall solid operations.
</trajectory_skill>

<trajectory_skill id="R02">


### Skill: Sequential Processing for Floor Slabs  
**Supported Rule:**  
To deliver `floor_slabs`, the following steps must be executed in order:  
1. **Stitch sheets** (`stitch_sheets`) to create an assembled plan.  
2. **Extract wall axes** (`extract_wall_axes`) from the assembled plan.  
3. **Split intersections** (`split_intersections`) to refine axes.  
4. **Weld endpoints** (`weld_endpoints`) to form a wall network.  
5. **Build wall footprints** (`build_wall_footprints`) using the network.  
6. **Trace rooms** (`trace_rooms`) to identify room boundaries.  
7. **Build floor slabs** (`build_floor_slabs`) based on room boundaries.  

**Applicability:**  
This sequence is valid when starting stock includes `east_metric`, `west_metric`, and `source_sheets`, and the target is `floor_slabs`. The trajectory (R02) confirms this workflow produces the required output without voiding candidates.  

**Unresolved Cases:**  
- **Alternative order:** Could `trace_rooms` be executed before `build_wall_footprints`? The trajectory rules this out, as `wall_footprints` is a prerequisite for `trace_rooms`.  
- **Missing steps:** If `split_intersections` is skipped, `wall_network` cannot be formed, blocking subsequent steps.  
- **Parallel paths:** No evidence exists to confirm if steps like `calibrate_mosaic` or `resolve_door_positions` could substitute for this sequence.  

**Observation Cite:**  
Trajectory R02’s success validates the sequence, while missing any step (e.g., omitting `stitch_sheets`) would leave `assembled_plan` unavailable, halting downstream processing.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: **Necessity of `build_floor_slabs` for `complete_model`**  
**Applicability**: When the required deliverable is `complete_model` (rooms and walls with door openings), the `build_floor_slabs` tool must be executed prior to publication.  
**Established by Observations**:  
- In trajectory `R03`, the final `publish` step was rejected despite all prior steps (e.g., `cut_openings`, `extrude_walls`, `resolve_door_positions`) being completed.  
- The `starting_stock` lacked `floor_slabs`, and no step in the trajectory invoked `build_floor_slabs`.  
- The `available_outputs` after step 5 included `walls_with_openings` but not `floor_slabs`, indicating the missing component for `complete_model`.  

**Untested Possibility**:  
- The absence of `floor_slabs` might not always invalidate `complete_model` (e.g., if floor slabs are optional in some configurations). However, this instance rules out the possibility that `complete_model` can be achieved without `floor_slabs`.  

**Alternative Explanations**:  
- The rejection could also stem from unobserved dependencies (e.g., missing calibration steps like `calibrate_mosaic`).  
- The order of operations might matter (e.g., `build_floor_slabs` could require prior steps not executed here).  

**Note**: This single example does not establish a universal rule; other instances might require additional steps or differ in constraints.
</trajectory_skill>

<trajectory_skill id="R04">


### Skill: **Cut Openings After Door Position Resolution**  
**Supported Rule**: To achieve the deliverable `walls_with_openings`, the step `cut_openings` must be executed **after** `resolve_door_positions` and before submission.  
**Applicability**: This rule applies when the inventory contains `door_positions` (from `resolve_door_positions`) but lacks `walls_with_openings`.  
**Unresolved Case**: If `cut_openings` is skipped, publication fails (as seen in trajectory R04). However, other steps (e.g., `trace_rooms`, `build_floor_slabs`) may be irrelevant to the required output.  
**Citation**: Trajectory R04’s failed publication confirms that `walls_with_openings` was absent, ruling out the possibility of completing the task without this step.  

**Alternative Explanation**: The absence of `walls_with_openings` might also stem from missing prerequisites (e.g., unprocessed wall solids), but the trajectory’s starting stock includes `wall_network` and `split_axes`, which are dependencies for `cut_openings`. Thus, the failure is attributable to omitting `cut_openings`.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: **Resolving Door Positions Requires Explicit Tool Use**

**Supported Rules:**  
1. **Door positions are a required output** for the deliverable, and their absence invalidates publication (observed in trajectory R05, where `publish` failed due to missing `door_positions`).  
2. **`resolve_door_positions` is the sole tool** producing `door_positions`, which is not generated in the trajectory (steps 1–4 use `calibrate_east_sheet`, `stitch_sheets`, `extract_wall_axes`, and `split_intersections`, none of which create `door_positions`).  

**Applicability:**  
This skill applies when the target output (`door_positions`) is not present in the starting stock or derived from earlier steps. It rules out relying on indirect methods (e.g., `wall_solids` or `wall_network`) to infer door positions.  

**Unresolved Cases:**  
- **Untested possibility:** Could `trace_rooms` or `cut_openings` implicitly generate door positions? The evidence does not address this, as these tools are not used in the trajectory.  
- **Ruled out:** The trajectory’s steps (up to `split_intersections`) do not produce `door_positions`, confirming that `resolve_door_positions` must be explicitly called.  

**Citation:** Trajectory R05’s failed publication (step 5) establishes that `door_positions` is required but absent, necessitating the use of `resolve_door_positions` in future workflows.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill: Resolving Door Positions Precedes Cutting Openings  
**Supported Rule**: To produce `walls_with_openings`, the operation `resolve_door_positions` must be completed before `cut_openings`.  
**Applicability**: This sequence is required when door positions are not pre-defined in the starting inventory (e.g., `door_positions` is not in `starting_stock`). The trajectory confirms that `resolve_door_positions` generates the necessary input for `cut_openings`.  
**Unresolved Cases**: If `door_positions` were already available (e.g., from prior processing or starting_stock), `resolve_door_positions` might be optional. However, the evidence here rules out skipping it when `door_positions` is not pre-existing.  
**Citation**: Trajectory `R06` shows `resolve_door_positions` (step 6) precedes `cut_openings` (step 7), producing `walls_with_openings` as the final output. Alternative explanations (e.g., using pre-existing `door_positions`) are excluded by the absence of such an output in `starting_stock`.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: Floor Slab Construction Dependency  
**Supported Rule**: To deliver `floor_slabs`, the intermediate output `room_boundaries` must be generated via `trace_rooms` before invoking `build_floor_slabs`.  
**Applicability**: This rule applies when the target output `floor_slabs` is required and the inventory lacks it. The trajectory demonstrates that omitting `trace_rooms` prevents `build_floor_slabs` from being executed, leading to publication rejection.  

**Unresolved Case**:  
- **Untested Possibility**: Could `build_floor_slabs` accept alternative inputs (e.g., `wall_network` or `wall_solids`) to bypass `room_boundaries`?  
- **Evidence Rules Out**: The trajectory’s failure confirms that `floor_slabs` were absent, and no tool in the chain (e.g., `weld_endpoints`, `extrude_walls`) produces `floor_slabs` directly. Thus, `trace_rooms` is critical.  

**Observations**:  
- Trajectory `R07` skipped `trace_rooms`, leaving `room_boundaries` ungenerated.  
- `publish` failed due to missing `floor_slabs`, which requires `room_boundaries` as a prerequisite (implied by tool dependencies).  
- `build_floor_slabs` was never called, indicating a missing step in the workflow.  

**Alternative Explanation**: If `room_boundaries` were derived from `wall_axes` or `split_axes` (via unlisted logic), `trace_rooms` might be redundant. However, the evidence does not support this, as `wall_axes` alone cannot infer room enclosures.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: Completing the Floor-Plan Model  
**Supported Rules**:  
- To achieve `complete_model`, **extrude_walls** (to generate `wall_solids`) and **cut_openings** (to produce `walls_with_openings`) are required. These steps ensure walls are fully constructed and door openings are incorporated.  
- **Publish** can only succeed if all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, and `assembled_plan`) are present.  

**Applicability**:  
- This trajectory (R08) failed because `wall_solids` and `walls_with_openings` were missing. The steps `extrude_walls` and `cut_openings` were omitted, leaving incomplete walls without openings.  
- The existing outputs (e.g., `wall_footprints`, `door_positions`, `floor_slabs`) are insufficient for the final deliverable.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `wall_footprints` alone suffice for wall construction? The evidence rules this out, as `wall_solids` (extruded walls) are explicitly needed for the 3D structure.  
- **Alternative Explanation**: If `cut_openings` was skipped, perhaps `door_positions` could be integrated differently. However, the rejection confirms that `walls_with_openings` is a mandatory artifact.  

**Citation**: Trajectory R08’s failure (step 7) validates the necessity of `walls_with_openings` for publication. The missing `extrude_walls` and `cut_openings` steps are critical for completing the model.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
1. **Dependency Chain:**  
   - `extrude_walls` must precede `cut_openings` (wall_solids → walls_with_openings).  
   - `resolve_door_positions` is required before `cut_openings` (door_positions → walls_with_openings).  
   - `trace_rooms` must occur before `build_floor_slabs` (room_boundaries → floor_slabs).  
   - `stitch_sheets` (assembled_plan) and `split_intersections` (split_axes) are foundational inputs for subsequent steps.  

2. **Inventory Utilization:**  
   - Starting_stock items like `assembled_plan`, `wall_network`, and `split_axes` are reused without reprocessing.  
   - `wall_axes` and `wall_footprints` are prerequisites for `extrude_walls` and `cut_openings`.  

**Applicability:**  
This sequence is valid for workflows where:  
- Wall solids and door positions are critical for openings.  
- Room boundaries must be defined before floor slabs are built.  
- Calibration outputs (`east_metric`, `west_metric`) are already aligned via `assembled_plan`.  

**Unresolved Cases:**  
- **Alternative Order:** Could `trace_rooms` be performed after `build_floor_slabs`? The evidence does not rule this out, but the trajectory shows `trace_rooms` precedes `build_floor_slabs`.  
- **Missing Inputs:** If `wall_solids` were absent, `cut_openings` would fail, but the trajectory assumes all starting_stock outputs are available.  

**Cited Trajectory:**  
- **R09** confirms the sequence works when starting_stock includes `assembled_plan`, `split_axes`, `wall_axes`, and `wall_network`.  
- **Observation:** All required outputs (`walls_with_openings`, `floor_slabs`, `room_boundaries`) are generated in order, leading to successful publication.  

**Untested Possibility:**  
If `split_intersections` were omitted, would `wall_network` still suffice for `extrude_walls`? The evidence does not address this, so it remains unresolved.
</trajectory_skill>

<trajectory_skill id="R10">


### Skill: Avoid trace_rooms in wall opening workflows  
**Supported Rule**: When the target is `walls_with_openings`, the sequence must include `extrude_walls` (to generate `wall_solids`) and `resolve_door_positions` (to locate openings) before `cut_openings`.  
**Applicability**: This rule applies when the starting stock includes `east_metric`, `source_sheets`, and `west_metric` but excludes `wall_solids` or `door_positions`.  
**Unresolved Case**: If `trace_rooms` is accidentally included, it may void the candidate (as seen in trajectory R10), but this does not confirm `trace_rooms` is universally invalid. It may be required in alternative workflows (e.g., for room-based alignment).  
**Citation**: Trajectory R10 failed at `trace_rooms` (step 5), confirming that its inclusion is incompatible with the target `walls_with_openings` in this instance.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Door Position Resolution via Wall Network Integration  
**Supported Rules:**  
1. **Sequence Dependency:** To produce `door_positions`, the operations `extract_wall_axes` → `split_intersections` → `weld_endpoints` must precede `resolve_door_positions`. This ensures a coherent wall network (`wall_network`) for accurate door placement.  
   - **Observation (R11):** `resolve_door_positions` succeeded only after `wall_network` was available (Step 4).  
   - **Applicability:** Required when `assembled_plan`, `east_metric`, and `west_metric` are present but `door_positions` is missing.  

2. **Single-Use Processing:** Reusing intermediate outputs (e.g., `wall_axes`, `split_axes`) is valid, but repeating operations (e.g., `extract_wall_axes`) would void the candidate.  
   - **Observation (R11):** No repeated operations were attempted; all steps used unique, completed outputs.  

**Unresolved Cases:**  
- **Alternative Path:** Could `resolve_door_positions` bypass `weld_endpoints` if `wall_solids` were available?  
  - **Evidence Rules Out:** `wall_solids` are not in the starting stock or intermediate outputs of R11.  
  - **Untested Possibility:** If `wall_solids` existed, `cut_openings` might precede `resolve_door_positions`, but this requires additional inputs not present here.  

**Caveats:**  
- This sequence assumes the starting stock includes `assembled_plan`, `east_metric`, and `west_metric`. Variations in initial inputs may require different steps (e.g., `calibrate_mosaic` for aligned fragments).  
- The success of R11 does not confirm this sequence is universally optimal; other trajectories might achieve `door_positions` via unobserved paths.  

**Citation:** Trajectory R11 (Steps 1–5) demonstrates the validity of this skill under the given conditions.
</trajectory_skill>

<trajectory_skill id="R12">


### Skill: Sequential Dependency for Floor Slabs Construction  
**Supported Rule**:  
To produce `floor_slabs`, the following steps must be completed in sequence:  
1. `split_intersections` → 2. `weld_endpoints` → 3. `build_wall_footprints` → 4. `trace_rooms` → 5. `build_floor_slabs`.  
This sequence is inferred from trajectory **R12**, where these steps were executed in order and resulted in successful delivery of `floor_slabs`.  

**Observations**:  
- The trajectory confirms that `trace_rooms` (producing `room_boundaries`) is a prerequisite for `build_floor_slabs`.  
- `build_wall_footprints` is required before `trace_rooms`, as `wall_footprints` were generated prior to room boundary extraction.  
- `split_intersections` and `weld_endpoints` establish the wall network (`wall_network`), which underpins subsequent wall-related operations.  

**Untested Possibilities**:  
- Could `wall_network` alone suffice for `trace_rooms` without `build_wall_footprints`?  
- Might `split_intersections` be omitted if `wall_network` is already available?  

**Ruled Out Cases**:  
- `build_floor_slabs` cannot be executed without `trace_rooms` (as `room_boundaries` are explicitly required for floor slab creation in this instance).  
- Reordering steps (e.g., skipping `split_intersections`) would void the workflow, as evidenced by the irreversible failure of repeated operations in the rules.  

**Applicability**:  
This rule applies to instances where `assembled_plan`, `east_metric`, and `west_metric` are available as starting stock, and the target is to deliver `floor_slabs`. Alternative paths may exist, but this sequence is validated by the successful trajectory.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: Floor Slab Construction Dependency  
**Supported Rule**: To produce `floor_slabs`, the intermediate outputs `room_boundaries` (from `trace_rooms`) and `wall_solids` (from `extrude_walls`) are required.  
**Applicability**: This rule applies when the target deliverable is `floor_slabs` and the inventory lacks `room_boundaries` or `wall_solids`.  
**Unresolved Case**: The trajectory failed to execute `trace_rooms` or `extrude_walls`, leaving `floor_slabs` ungenerated. This does not rule out the possibility that `floor_slabs` could be built from alternative inputs (e.g., direct modeling of room footprints), but the evidence here confirms the necessity of `room_boundaries` and `wall_solids` in this instance.  
**Citation**: Trajectory R13 (FP05) failed publication because `floor_slabs` were missing, despite having `assembled_plan`, `wall_axes`, and calibrated sheets. The sequence omitted critical steps (`trace_rooms`, `extrude_walls`) required to derive `room_boundaries` and `wall_solids`, which are prerequisites for `floor_slabs`.  

**Alternative Explanation**: If `wall_footprints` (from `build_wall_footprints`) were available instead of `wall_axes`, could `wall_solids` be generated directly? The evidence does not confirm or deny this, as the trajectory did not test this path.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Wall Openings Workflow  
**Supported Rules:**  
1. **Sequence Dependency:** To produce `walls_with_openings`, the following steps must be executed in order:  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
   - This sequence ensures wall solids (`wall_solids`) are properly formed, door positions are resolved, and openings are cut.  
2. **Intermediate Outputs:** The starting stock (`assembled_plan`, `wall_axes`, `east_metric`, `west_metric`) is sufficient to initiate the workflow, as no additional calibration (e.g., `calibrate_mosaic`) is required in this instance.  

**Unresolved Cases:**  
- **Alternative Orderings:** The evidence does not rule out whether `resolve_door_positions` could precede `extrude_walls` in other configurations.  
- **Tool Redundancy:** The role of `split_intersections` and `weld_endpoints` in forming `wall_network` is critical here, but their necessity might vary depending on preexisting wall geometry.  

**Observations:**  
- Trajectory `R14` successfully achieves `walls_with_openings` by strictly following the above sequence, confirming its validity for this instance.  
- No irreversible failures occurred, and all steps reused available outputs without duplication.  

**Caveat:** This skill applies to cases where wall footprints and door positions are explicitly required. Variations in input data (e.g., pre-existing wall solids) might alter the required steps.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Door Position Resolution Dependency

**Supported Rule**:  
To deliver the required `door_positions` output for the task, the `resolve_door_positions` tool must be executed **after** establishing a coherent wall network (`wall_network`) and prior to publication. This step is critical for locating openings in model coordinates.

**Applicability**:  
This rule applies when the target deliverable requires `door_positions`, and the inventory includes `wall_network` (or its prerequisites like `wall_solids`/`wall_axes`). The trajectory demonstrates that omitting `resolve_door_positions` leads to a publication rejection, as the required output is absent.

**Unresolved Cases**:  
- The trajectory does not test whether `resolve_door_positions` could be executed earlier in the sequence (e.g., after `split_intersections` but before `weld_endpoints`).  
- It is unclear if `door_positions` could be derived from alternative outputs like `walls_with_openings` (if available), though this is not tested here.  

**Evidence**:  
- Trajectory **R15** fails at `publish` due to absence of `door_positions` in the inventory.  
- The available outputs after step 3 include `wall_network` but not `door_positions`, confirming the missing step.  
- The `resolve_door_positions` tool is explicitly listed as a valid processor for generating `door_positions`, but it was not executed in the sequence.  

**Alternative Explanations**:  
- If `walls_with_openings` were present (via `cut_openings`), it might obviate the need for `resolve_door_positions`, but this is not observed in the inventory.  
- The failure could also stem from incomplete prerequisites for `resolve_door_positions` (e.g., missing calibration steps like `calibrate_mosaic`).  

**Actionable Insight**:  
Future workflows must explicitly include `resolve_door_positions` when `door_positions` is required, ensuring it runs after wall network formation and before submission.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Sequential Processing for Complete Model Assembly**

**Supported Rules:**  
1. **Wall Construction Hierarchy:**  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` is required to generate `wall_solids` and `walls_with_openings`.  
   - *Applicability:* When wall footprints and door positions are prerequisites for wall solids and openings.  
   - *Unresolved:* Does this hierarchy apply universally, or is it contingent on starting stock (e.g., absence of pre-existing wall solids)?  

2. **Door Integration Dependency:**  
   - `resolve_door_positions` must precede `cut_openings` to localize openings in model coordinates.  
   - *Applicability:* When door scheduling is explicit in the starting stock (e.g., `source_sheets`).  
   - *Unresolved:* Could `cut_openings` operate without `door_positions` if openings are defined elsewhere (e.g., via `assembled_plan`)?  

3. **Room Tracing Context:**  
   - `trace_rooms` requires `walls_with_openings` and `wall_network` to define room boundaries.  
   - *Applicability:* When rooms are enclosed by walls with openings.  
   - *Unresolved:* Could `trace_rooms` bypass `cut_openings` if openings are inferred from `wall_network` alone?  

4. **Floor Slab Finalization:**  
   - `build_floor_slabs` must occur after all wall-related steps to ensure spatial alignment.  
   - *Applicability:* When floor slabs depend on finalized wall geometries.  
   - *Unresolved:* Could floor slabs be constructed earlier if decoupled from wall workflows?  

**Evidence-Based Exclusions:**  
- **Calibration Steps (`calibrate_east_sheet`, `calibrate_west_sheet`):** Not used in this trajectory, suggesting they are irrelevant when `assembled_plan` and `split_axes` are already present in starting stock.  
- **Redundant Operations:** Repeating steps (e.g., `extrude_walls`) voids the candidate, confirming single-use constraints.  

**Alternative Explanations:**  
- The absence of `metric_mosaic` or `stitch_sheets` implies the assembled plan was pre-registered, bypassing calibration.  
- `trace_rooms` might alternatively use `room_boundaries` directly from `assembled_plan` if rooms are explicitly defined.  

**Applicability Constraints:**  
This skill assumes starting stock includes `assembled_plan`, `wall_network`, and `source_sheets`. Variations in starting stock (e.g., missing `wall_footprints`) would require divergent workflows.  

**Citation:**  
Trajectory `R16` (FP05) demonstrates the sequence as valid, but no single example confirms universal rules.
</trajectory_skill>

<trajectory_skill id="R17">


### Skill:  
**Provisional Rule:** To deliver "walls_with_openings," the steps **resolve_door_positions** and **cut_openings** must be executed after **building_wall_footprints** and **weld_endpoints**.  

**Observations:**  
- The trajectory failed to produce "walls_with_openings" because **cut_openings** was never invoked.  
- The inventory at publication included "wall_network" and "wall_footprints" but lacked "door_positions" (required for **cut_openings**) and "walls_with_openings."  
- The **publish** step was rejected due to missing the required output.  

**Untested Possibility:**  
- The absence of "door_positions" might indicate a missing prerequisite (e.g., **trace_rooms** or **extract_wall_axes**). However, the trajectory already included **extract_wall_axes** and **split_intersections**, which could imply door positions were inferred.  

**Evidence Rules Out:**  
- Skipping **resolve_door_positions** and **cut_openings** directly leads to failure in this instance.  
- Reordering steps (e.g., welding endpoints before resolving door positions) does not compensate for missing critical outputs.  

**Alternative Explanations:**  
- The failure could stem from an unlisted prerequisite (e.g., "room_boundaries" not being resolved).  
- The **calibrate_mosaic** tool might have been needed to align fragments before cutting openings, but it was not used in this trajectory.  

**Applicability:**  
This rule applies to instances requiring "walls_with_openings" as the deliverable. It does not establish a universal "always" rule but highlights a necessary sequence in this case.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Floor Slab Construction Sequence

**Supported Rule**:  
To deliver floor slabs for all enclosed rooms (`floor_slabs`), the following sequence is required:  
1. **Weld endpoints** to form a wall network (`wall_network`).  
2. **Build wall footprints** (`wall_footprints`).  
3. **Trace rooms** to identify room boundaries (`room_boundaries`).  
4. **Build floor slabs** directly from the traced room boundaries.  

**Applicability**:  
This sequence is valid when the starting inventory includes `assembled_plan`, `split_axes`, `wall_axes`, and metric calibrations (`east_metric`, `west_metric`). It assumes wall footprints and room boundaries are derived from the plan and axes, bypassing steps like `extrude_walls` or `cut_openings`.  

**Unresolved Cases**:  
- **Alternative Path**: Could `wall_solids` (from `extrude_walls`) replace `wall_footprints`? The evidence does not test this, as the trajectory skips extrusion.  
- **Dependency on Metrics**: The use of `east_metric` and `west_metric` suggests calibration is required for alignment, but their exact role in floor slab construction remains untested.  

**Cited Evidence**:  
Trajectory `R18` (FP05) successfully executed this sequence, producing `floor_slabs` without failure. The inventory at step 4 included all intermediate outputs, confirming the workflow’s validity under these conditions.  

**Note**: This rule applies to the recorded instance but cannot be generalized as an "always" rule. Other workflows may vary based on starting stock or tool availability.
</trajectory_skill>

<trajectory_skill id="R19">


### Skill: Completing a Floor-Plan Model Requires Extruding Walls and Building Floors  
**Supported Rules**:  
1. **Wall Solids are Mandatory**: The `extrude_walls` tool must be used to generate `wall_solids` before cutting openings (`cut_openings`) or resolving door positions (`resolve_door_positions`). The absence of `wall_solids` in the final inventory (trajectory R19) directly rules out the possibility of completing the model.  
2. **Floor Slabs are Required**: The `build_floor_slabs` tool must be executed to produce `floor_slabs`, as the target deliverable explicitly includes "room floors." Trajectory R19 omitted this step, leaving `floor_slabs` unproduced.  
3. **Door Openings Depend on Wall Solids**: `cut_openings` requires `wall_solids` as input (observed in step 6 of R19, where `walls_with_openings` was not generated). The missing `wall_solids` invalidates the possibility of resolving door positions.  

**Unresolved Cases**:  
- **Alternative Path**: Could `resolve_door_positions` be applied to `wall_axes` instead of `wall_solids`? The evidence rules this out, as `cut_openings` explicitly depends on wall solids (step 6 of R19 shows `walls_with_openings` was never produced).  
- **Order of Operations**: The trajectory assumed `weld_endpoints` and `split_intersections` were sufficient for wall networks, but the absence of `wall_solids` suggests that wall extrusion must precede these steps.  

**Citations**:  
- Trajectory R19’s failed publication confirms that `floor_slabs` and `wall_solids` were missing (step 6 observation).  
- The absence of `walls_with_openings` and `door_positions` in the final inventory (step 6) rules out door-related processing as a viable alternative.  

**Applicability**: This skill applies to instances where the starting stock includes fragmented sheets (e.g., `source_sheets`, `west_metric`) but lacks wall solids or floor slabs. It does not apply to cases where walls are already extruded or floors are pre-built.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `build_wall_footprints` → `extrude_walls` → `cut_openings` is required. This chain leverages existing inputs like `door_positions` (for openings) and `wall_network` (for wall structure) from the starting stock.  

**Applicability**: Valid when the starting inventory includes `assembled_plan`, `door_positions`, `split_axes`, `wall_network`, and `wall_axes` (as in this instance). The workflow assumes wall footprints and solids are foundational to openings.  

**Unresolved Cases**:  
- **Alternative Path**: Could `cut_openings` bypass `extrude_walls` if wall solids are derived differently? The evidence rules this out here, as `wall_solids` is explicitly generated.  
- **Missing Inputs**: If `door_positions` were absent, this sequence would fail, but the starting stock includes it.  

**Citation**: Trajectory `R20` confirms success with this sequence, but does not generalize to all scenarios (e.g., cases without `wall_network`).
</trajectory_skill>