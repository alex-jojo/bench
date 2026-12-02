<trajectory_skill id="R01">


### Provisional Skill: **Room Boundaries Precedence for Floor Slabs**  
**Supported Rule**: To produce `floor_slabs`, the intermediate output `room_boundaries` must be generated via `trace_rooms` before invoking `build_floor_slabs`.  
**Applicability**: Valid in contexts where the target deliverable is `floor_slabs` and the workflow includes calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`), stitching sheets (`stitch_sheets`), and extracting wall networks (`extract_wall_axes`, `split_intersections`, `weld_endpoints`).  
**Observations**:  
- In trajectory **R01**, `trace_rooms` (step 6) directly precedes `build_floor_slabs` (step 7), and both are critical for the final `floor_slabs` output.  
- The absence of `room_boundaries` in earlier steps (e.g., before step 6) confirms that `trace_rooms` is a prerequisite.  
**Unresolved Cases**:  
- Alternative workflows might bypass `trace_rooms` if room boundaries are inferred from other steps (e.g., `wall_network`), but this trajectory rules out such a path.  
- The rule does not apply to deliverables requiring `wall_solids` or `doors_with_openings`, which depend on separate processes.  

**Citation**: Trajectory R01 (steps 6–7) establishes the dependency between `trace_rooms` and `build_floor_slabs`.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: **Build Floor Slabs Before Finalizing the Model**

**Supported Rules:**  
- **Rule 1:** The `build_floor_slabs` tool must be executed before `publish` to ensure the "complete_model" deliverable includes room floors.  
- **Rule 2:** The `complete_model` requires both `wall_solids` (from `extrude_walls`) and `floor_slabs` (from `build_floor_slabs`) to be present in the inventory.  

**Applicability:**  
This rule applies when the target deliverable explicitly includes "room floors and walls" (as in the work order for `floor-plan-FP03-training-R02`). The trajectory for **R02** failed to call `build_floor_slabs`, leaving `floor_slabs` absent from the inventory at the time of `publish`.  

**Unresolved Cases:**  
- **Untested Possibility:** The absence of `floor_slabs` might not always cause a `publish` rejection. Other missing components (e.g., untraced rooms or unclosed door positions) could also invalidate the deliverable.  
- **Alternative Explanation:** The `complete_model` might require additional steps (e.g., `calibrate_mosaic` or `build_wall_footprints`) not accounted for in this trajectory.  

**Citations:**  
- **Observation:** In trajectory **R02**, `floor_slabs` were never generated, and `publish` failed despite having `walls_with_openings` and `wall_solids`.  
- **Evidence Rules Out:** The presence of `wall_network`, `room_boundaries`, and `door_positions` does not compensate for missing floor slabs in the inventory.  

**Note:** This skill is provisional and applies only to cases where "room floors" are explicitly required. A single failure does not establish an absolute rule.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Door Position Resolution via Sequential Wall and Room Analysis

**Supported Rules:**  
1. **Calibration and Assembly Precedence:** Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching sheets (`stitch_sheets`) are prerequisites for extracting wall axes (`extract_wall_axes`) and resolving door positions.  
   - *Observation:* Trajectory R03 first calibrates the east fragment, stitches sheets into an assembled plan, then extracts wall axes. This establishes that fragment calibration and plan assembly are required before wall analysis.  

2. **Wall Network and Room Boundaries as Dependencies:** Welding wall endpoints (`weld_endpoints`) and tracing rooms (`trace_rooms`) must occur before resolving door positions (`resolve_door_positions`).  
   - *Observation:* Trajectory R03 processes wall axes into a network (`weld_endpoints`), traces rooms, and only then resolves door positions. This sequence ensures door positions align with room boundaries and wall structures.  

3. **Splitting Axes for Precision:** Splitting wall axes at intersections (`split_intersections`) is necessary to refine wall data before welding endpoints.  
   - *Observation:* The trajectory splits axes before welding, suggesting that unsplit axes might lead to inaccuracies in wall networks.  

**Unresolved Cases:**  
- **Alternative Order for Calibration:** While the trajectory uses `calibrate_east_sheet` first, the evidence does not rule out calibrating west sheets first (as `west_metric` is in starting stock). This could be an untested possibility.  
- **Redundant Steps:** The sequence assumes all wall axes must be split (`split_intersections`) before welding. However, the trajectory’s success does not confirm whether omitting this step would still yield valid door positions.  

**Evidence Rules Out:**  
- **Skipping Wall Analysis:** The trajectory’s failure to generate `door_positions` without prior wall axes extraction (step 3) confirms that wall data is critical.  
- **Direct Door Positioning Without Rooms:** The step `resolve_door_positions` depends on `room_boundaries` (step 6), ruling out door positioning independent of room tracing.  

**Applicability:** This skill applies to instances requiring door positions in model coordinates, provided the starting stock includes calibrated fragments and the workflow includes wall/room analysis. A single example (R03) does not confirm universal validity, but the observed sequence is consistent with the deliverable’s requirements.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: **Cut Openings After Door Position Resolution**

**Supported Rule**:  
If `door_positions` is available and `walls_with_openings` is required, the missing step is to apply `cut_openings` to generate the deliverable. This is inferred from the trajectory's failure to produce `walls_with_openings` despite resolving door positions and completing other steps.

**Observations**:  
- The trajectory included `resolve_door_positions` (step 5), which produced `door_positions`, but omitted `cut_openings` entirely.  
- The final `publish` step failed because `walls_with_openings` was absent from `available_outputs` (step 6).  
- All prior steps (splitting axes, welding endpoints, tracing rooms, etc.) were completed but irrelevant to the missing deliverable.  

**Untested Possibility**:  
A non-`cut_openings` method to generate `walls_with_openings` might exist (e.g., a hypothetical tool not listed in the instance). However, the tools provided explicitly require `cut_openings` to produce this output, so this possibility is **ruled out** in this context.  

**Alternative Explanation**:  
If `walls_with_openings` depends on an unlisted prerequisite (e.g., `wall_solids` or `wall_network`), the failure could stem from an incomplete inventory. However, `wall_network` was present in `available_outputs` (step 2), and `cut_openings` does not explicitly require additional inputs beyond `door_positions`.  

**Applicability**:  
This rule applies when `door_positions` is available and `walls_with_openings` is the target deliverable. It does not establish an absolute rule (e.g., "always cut openings after resolving doors") but identifies a **necessary step** in this instance.  

**Cited Trajectory**:  
- **Trajectory R04** (instance FP03) failed due to absence of `walls_with_openings` at publication.
</trajectory_skill>

<trajectory_skill id="R05">


### Skill: Wall Openings Workflow  
**Supported Rules**:  
1. **Extrude Walls First**: To produce `walls_with_openings`, `extrude_walls` must be executed first to generate `wall_solids` (confirmed by trajectory R05, step 1).  
2. **Door Position Resolution**: `resolve_door_positions` must precede `cut_openings` to determine opening locations (trajectory R05, steps 3–4).  
3. **Unnecessary Intermediate Step**: `trace_rooms` (producing `room_boundaries`) is not required for this deliverable, as it was included in the trajectory but not directly tied to the final output.  

**Applicability**:  
- Valid for workflows requiring `walls_with_openings` when `wall_solids` and door positions are prerequisites.  
- The sequence `extrude_walls → resolve_door_positions → cut_openings` is critical.  

**Unresolved Cases**:  
- The inclusion of `trace_rooms` in the trajectory suggests alternative workflows may involve room boundaries, but this is not mandated by the evidence.  
- No evidence rules out the possibility that `trace_rooms` could be a prerequisite in other contexts (e.g., if room boundaries affect opening placement).  

**Citations**:  
- Trajectory R05: `extrude_walls` (step 1) → `cut_openings` (step 4) directly produces `walls_with_openings`.  
- `resolve_door_positions` (step 3) is a prerequisite for `cut_openings`.  
- `trace_rooms` (step 2) is an untested possibility, as its absence does not invalidate the workflow.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Resolving Door Positions is Mandatory for Publication**

#### **Established by Observations**  
In trajectory **R06**, the publication step failed because the required output `door_positions` was absent. The available outputs at the time of publication included `assembled_plan`, `east_metric`, `source_sheets`, and `wall_axes`, but not `door_positions`. This confirms that **the `resolve_door_positions` tool must be executed** to generate the required deliverable.  

#### **Untested Possibility**  
It remains untested whether alternative workflows (e.g., deriving door positions from `wall_axes` or `assembled_plan`) could bypass `resolve_door_positions`. However, the evidence rules out such alternatives in this instance, as the publication rejection explicitly requires `door_positions`.  

#### **Unresolved Cases**  
- **Alternative Explanations**: The failure might stem from missing prior steps (e.g., `extrude_walls` or `cut_openings`), but the trajectory does not include these steps.  
- **Tool Dependencies**: The `resolve_door_positions` tool’s inputs (e.g., `walls_with_openings`) are not confirmed as present in the inventory, leaving uncertainty about its feasibility.  

#### **Applicability**  
This skill applies when the target deliverable is `door_positions` and the inventory lacks it. It does not establish a universal rule but highlights a necessary step in this instance.  

#### **Citation**  
Trajectory **R06** (FP03) demonstrates that omitting `resolve_door_positions` leads to publication rejection, confirming its necessity.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: Floor Slab Construction Dependency  
**Supported Rule**: To fulfill the target deliverable (`floor_slabs`), the `build_floor_slabs` tool must be executed **after** wall-related operations (e.g., `extract_wall_axes`, `extrude_walls`, or `trace_rooms`) that establish spatial boundaries.  
**Applicability**: This rule applies when the inventory lacks `floor_slabs` but includes wall-derived outputs like `wall_axes` or `wall_solids`.  
**Unresolved Case**: The trajectory failed to call `build_floor_slabs`, even though `wall_axes` was available. This suggests the sequence may require additional prerequisites (e.g., `trace_rooms` to define rooms) or a dependency on `wall_solids` (not yet produced in this case).  
**Evidence**:  
- Trajectory `R07` produced `wall_axes` but no `floor_slabs` (Step 4 attempt to publish failed due to missing required output).  
- `build_floor_slabs` is the **only tool** producing `floor_slabs`, and it was not invoked.  
**Alternative Explanation**: The workflow might require `wall_solids` (generated via `extrude_walls`) before `build_floor_slabs`, which was not achieved in this instance.  

**Caveat**: A single failure does not confirm a universal rule; other trajectories may succeed with different ordering or additional steps.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: Wall Extrusion and Opening Cuts are Required for Complete Model  
**Supported Rules**:  
1. **Extrude Walls**: `extrude_walls` must be executed before `cut_openings` to generate `wall_solids`, which are prerequisites for creating `walls_with_openings`.  
2. **Cut Openings**: `cut_openings` requires `wall_solids` and `door_positions` as inputs to produce `walls_with_openings`, a critical component of `complete_model`.  

**Applicability**:  
- The trajectory failed to publish because `wall_solids` and `walls_with_openings` were absent from the inventory. The existing steps resolved door positions but skipped extruding walls and cutting openings.  
- The `complete_model` deliverable explicitly requires walls with openings, which this trajectory did not achieve.  

**Unresolved Cases**:  
- **Alternative Path**: Could `walls_with_openings` be generated without `wall_solids` (e.g., via direct manipulation of `door_positions`)? The evidence does not rule this out, as the trajectory did not test this possibility.  
- **Tool Order**: The sequence of `extrude_walls` → `cut_openings` is implied by the workflow, but the rules do not confirm this as the only valid order.  

**Observations**:  
- Trajectory R08’s publication rejection confirms that `walls_with_openings` (or its dependencies) were missing.  
- The absence of `wall_solids` in the final inventory (step 7) directly links to the incomplete model.  

**Caveat**: This skill is provisional and applies only to the recorded conditions. It does not establish an absolute rule for all instances.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Wall Extrusion Precedes Room Tracing:** `extrude_walls` must be executed before `trace_rooms` to ensure wall solids exist for room boundary identification.  
2. **Floor Slabs Require Room Boundaries:** `build_floor_slabs` depends on `trace_rooms` output to align slabs with defined rooms.  
3. **Door Openings Need Resolved Positions:** `cut_openings` requires `resolve_door_positions` to locate openings in model coordinates.  
4. **Final Publication Depends on All Artifacts:** `publish` is valid only when `walls_with_openings`, `floor_slabs`, and `room_boundaries` are present.  

**Observations Establish:**  
- In trajectory R09, the sequence `extrude_walls → trace_rooms → build_floor_slabs → resolve_door_positions → cut_openings → publish` succeeded with starting_stock including `assembled_plan`, `wall_network`, and `split_axes`.  
- The absence of `calibrate_mosaic` or `stitch_sheets` suggests these steps are unnecessary when `assembled_plan` is already available.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Alternative sequences (e.g., calibrating fragments before extruding walls) may work in other contexts.  
- **Ruled Out:** Repeating `extrude_walls` after `walls_solids` is invalid (single-use constraint).  

**Alternative Explanations:**  
- The success of R09 might depend on the pre-existing `assembled_plan` and `wall_network`, which could vary in other instances.  
- `resolve_door_positions` could theoretically precede `cut_openings` in different workflows, but this trajectory’s order was critical for alignment.  

**Note:** This skill applies to cases with similar starting_stock but cannot generalize to all scenarios (e.g., workflows requiring calibration steps).
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor Slab Construction Dependency

**Supported Rule:**  
The creation of `floor_slabs` requires the prior completion of `wall_network` (via `weld_endpoints`) and the absence of unresolved dependencies like `door_positions`. This is inferred from the trajectory's successful steps (stitching sheets, extracting axes, splitting intersections, welding endpoints) and the failure at `resolve_door_positions`, which halted the process before attempting `build_floor_slabs`.

**Applicability:**  
This rule applies when the inventory includes `wall_network` and no unresolved door/door-position conflicts. It assumes `floor_slabs` can be built independently of door positions, as the trajectory’s failure was due to a separate step (`resolve_door_positions`) rather than the absence of `wall_network`.

**Unresolved Cases:**  
- **Untested Possibility:** `door_positions` might be a prerequisite for `floor_slabs` (e.g., aligning openings). However, the evidence does not confirm this, as the trajectory never reached `build_floor_slabs`.  
- **Evidence Rules Out:** The failure at `resolve_door_positions` does not invalidate the dependency on `wall_network` for `floor_slabs`, as the process was terminated before attempting floor slab construction.  

**Citation:**  
Trajectory `R10` (steps 1–4: `stitch_sheets`, `extract_wall_axes`, `split_intersections`, `weld_endpoints` successfully produced `wall_network`). Step 5’s failure at `resolve_door_positions` prevented further actions, leaving `build_floor_slabs` unexecuted.
</trajectory_skill>

<trajectory_skill id="R11">


### Skill: **Resolving Door Positions Requires Tracing Rooms First**  
**Supported Rule**: To generate `door_positions`, the prior step of `trace_rooms` must complete successfully. This is evidenced by trajectory **R11**, where `trace_rooms` (step 4) produced `room_boundaries`, which was a prerequisite for `resolve_door_positions` (step 5) to yield the required output.  

**Observations**:  
- The trajectory successfully delivered `door_positions` only after `trace_rooms` completed, establishing a dependency chain.  
- The starting stock included `assembled_plan` but did not include `room_boundaries` or `wall_network`, which were generated via `trace_rooms` and `weld_endpoints`.  

**Untested Possibility**:  
- Could `resolve_door_positions` be applied without `trace_rooms` if alternative tools (e.g., `calibrate_mosaic` or `stitch_sheets`) provide room boundaries? This remains untested in this instance.  

**Evidence Rules Out**:  
- Reusing `assembled_plan` directly without `trace_rooms` or `wall_network` would fail, as the trajectory shows `door_positions` depends on room boundaries derived from tracing.  

**Alternative Explanations**:  
- The success of this trajectory does not preclude other workflows (e.g., using `split_intersections` or `extract_wall_axes` alone) but confirms that `trace_rooms` is a valid and necessary step in this context.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Building Floor Slabs Requires Sequential Wall Network Preparation

**Supported Rules:**  
To produce `floor_slabs`, the following steps must be completed in sequence:  
1. **Split wall axes** (`split_intersections`) to resolve crossings.  
2. **Weld endpoints** (`weld_endpoints`) into a coherent wall network.  
3. **Trace rooms** (`trace_rooms`) to identify room boundaries.  
4. **Build floor slabs** (`build_floor_slabs`) using the traced room boundaries.  

**Applicability:**  
This sequence is valid under the recorded conditions where `wall_axes` (starting stock) and `assembled_plan` are available. The trajectory (R12) confirms that splitting intersections and welding endpoints are prerequisites for room tracing and subsequent slab construction.  

**Unresolved Cases:**  
- **Alternative Path:** If `wall_network` were already present without splitting axes, could `trace_rooms` bypass `split_intersections`? The evidence does not address this, as the trajectory explicitly uses `split_intersections` before `weld_endpoints`.  
- **Missing Inputs:** If `room_boundaries` were available externally, could `build_floor_slabs` proceed without `trace_rooms`? The observed trajectory rules this out, as `room_boundaries` are produced by `trace_rooms`.  

**Citation:**  
Trajectory R12 demonstrates that `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` is required. The `floor_slabs` output depends on the room boundaries derived from the wall network, which necessitates prior axis splitting and endpoint welding.  

**Note:** This skill applies to cases with similar starting stocks (e.g., `wall_axes`, `assembled_plan`). Variations in input availability may alter the sequence.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill:  
**Sequence Requirement for Wall Openings**  
To produce `walls_with_openings`, the workflow must first generate `wall_solids` via `extrude_walls`, then apply `cut_openings` to those solids. This sequence is necessary, as evidenced by the rejection of the final `publish` step in trajectory R13, which lacked `walls_with_openings` in the inventory.  

### Observations & Applicability:  
- **Established**: The trajectory R13 failed to produce `walls_with_openings` because it skipped `extrude_walls` and `cut_openings`, confirming that these steps are prerequisites for the deliverable.  
- **Ruled Out**: The possibility of bypassing `extrude_walls` (e.g., directly cutting openings from `source_sheets`) is invalid, as no tool in the inventory accepts `source_sheets` as input for `cut_openings`.  
- **Untested Possibility**: If `wall_solids` were pre-existing in starting_stock (not the case here), `cut_openings` could be applied directly. However, this scenario is not supported by the given evidence.  

### Alternative Explanations:  
- The failure might stem from an untested dependency, such as requiring `door_positions` or `wall_axes` before `cut_openings`, though these are not explicitly mentioned in the trajectory.  
- The `stitch_sheets` output (`assembled_plan`) might indirectly influence calibration steps, but the trajectory does not explore this pathway.  

### Note:  
This skill applies to cases where `walls_with_openings` is the target. A single instance (R13) cannot confirm universal rules, but it validates the necessity of `extrude_walls` → `cut_openings` in this context.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Wall Construction Hierarchy:**  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` is required to generate `wall_solids` and `walls_with_openings`.  
   - **Applicability:** Valid in this instance where wall footprints exist in starting_stock and no alternative wall creation methods are tested.  
   - **Unresolved:** If wall footprints were absent, `extrude_walls` or `cut_openings` would fail (not tested here).  

2. **Door Integration Dependency:**  
   - `resolve_door_positions` must precede `cut_openings` to align openings with model coordinates.  
   - **Applicability:** Confirmed in R14, where `door_positions` enabled accurate `walls_with_openings`.  
   - **Unresolved:** If door positions were unresolvable (e.g., missing data), this sequence would fail (not tested).  

3. **Final Assembly Trigger:**  
   - `publish` requires all outputs: `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `assembled_plan`.  
   - **Applicability:** Valid here, as R14’s `available_outputs` included all required artifacts before submission.  
   - **Unresolved:** Missing components (e.g., untraced rooms) would block publication (not tested).  

**Alternative Explanations:**  
- The order of `trace_rooms` and `build_floor_slabs` could vary if room boundaries were independent of slabs (not tested).  
- `stitch_sheets` or `calibrate_mosaic` were omitted, implying the `assembled_plan` in starting_stock was pre-validated.  

**Caveats:**  
- This sequence is instance-specific (FP03/R14). A different starting_stock or toolset might require adjustments.  
- No evidence rules out parallel paths (e.g., bypassing `split_intersections` if axes were already resolved).  

**Cited Trajectory:** R14’s success validates these rules but does not establish universal applicability.
</trajectory_skill>

<trajectory_skill id="R15">


### Skill: Resolving Door Positions Requires Wall Data Integration  
**Supported Rules:**  
1. **Door Position Resolution Dependency**: `resolve_door_positions` requires wall solids or footprints (`wall_solids`, `wall_footprints`) and calibrated sheets (`assembled_plan`, `east_metric`, `west_metric`) to locate openings in model coordinates.  
2. **Missing Step in Trajectory**: The trajectory omitted `resolve_door_positions`, which is critical for producing the required output `door_positions`.  

**Observations:**  
- The trajectory successfully generated `wall_network`, `wall_footprints`, and `split_axes` but did not invoke `resolve_door_positions`.  
- The `publish` step failed because `door_positions` was absent from the inventory.  
- `assembled_plan` (from `stitch_sheets`) and calibration outputs (`east_metric`, `west_metric`) were present, suggesting prerequisites for `resolve_door_positions` were met.  

**Unresolved Cases:**  
- **Alternative Path**: Could `resolve_door_positions` have been applied earlier (e.g., after `split_intersections`)? The evidence does not confirm or refute this.  
- **Tool Order Ambiguity**: The sequence of `build_wall_footprints` vs. `extrude_walls` (which produces `wall_solids`) might affect `resolve_door_positions` success, but the trajectory did not test this.  

**Applicability:**  
This rule applies when `door_positions` is required and `resolve_door_positions` is not yet called, despite available wall and calibration data. The failure in trajectory R15 confirms the necessity of this step but does not rule out alternative workflows.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required, assuming starting inventory includes `assembled_plan`, `wall_network`, `split_axes`, and `room_boundaries`.  
**Applicability**: Valid in this instance (trajectory R16) where these steps completed without failure.  
**Unresolved Cases**:  
- **Alternative Path**: Could `resolve_door_positions` be executed before `extrude_walls`? The evidence does not rule this out, as the current trajectory assumes wall solids exist for door placement.  
- **Dependency Scope**: The starting_stock includes `wall_network` and `split_axes`, which may implicitly resolve spatial relationships, but their necessity for this sequence remains untested in other contexts.  
**Caveat**: This sequence succeeds in this case but does not establish a universal rule. Other trajectories might require different orders or inputs.  

**Observations**:  
- Step 4 (`cut_openings`) directly produced the target output `walls_with_openings`, confirming its dependency on prior steps.  
- No irreversible failures occurred, but the trajectory does not test parallel or alternative workflows (e.g., using `calibrate_mosaic` instead of `resolve_door_positions`).  
- The `publish` tool was validly called only after `walls_with_openings` was available, aligning with the requirement to submit only when all artifacts are present.
</trajectory_skill>

<trajectory_skill id="R17">


### Skill: **Cut Openings Requires Door Positions and Wall Solids**

**Supported Rules:**  
1. **Dependency Chain:**  
   - `cut_openings` requires `door_positions` and `wall_solids` as inputs.  
   - `resolve_door_positions` must be executed before `cut_openings` to locate openings.  
   - `extrude_walls` (producing `wall_solids`) must precede `cut_openings`.  

**Applicability:**  
- Valid in cases where the target output is `walls_with_openings`, and the inventory includes `wall_solids` but not `doors_positions`.  
- Applicable when the workflow skips `resolve_door_positions`, leading to missing `walls_with_openings` at submission.  

**Unresolved Cases:**  
- **Alternative Explanation:** If `door_positions` are implicitly derived from `assembled_plan` or `wall_network` (e.g., via unlisted tools), `resolve_door_positions` might be redundant. However, the trajectory **R17** explicitly lacks `door_positions` in the inventory before `cut_openings`, ruling out this possibility in this instance.  

**Evidence:**  
- Trajectory **R17** fails because `walls_with_openings` is missing. The inventory after step 7 includes `wall_solids` but not `door_positions`, confirming `resolve_door_positions` was omitted.  
- The publication rejection confirms the required output was absent, validating the dependency chain.  

**Provisional Rule:**  
`cut_openings` **must** follow `resolve_door_positions` and `extrude_walls` to produce `walls_with_openings`. Skipping `resolve_door_positions` invalidates the workflow.  

**Caveat:**  
A single instance (R17) cannot confirm this rule universally. Alternative workflows (e.g., deriving door positions from `assembled_plan`) might exist but are not validated here.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Completing a Floor-Plan Model with Door Openings

**Supported Rules:**  
1. **Sequential Processing:** To achieve the target deliverable (`complete_model`), the following steps must be executed in order:  
   - **Build floor slabs** (`build_floor_slabs`) to create `floor_slabs`.  
   - **Construct wall footprints** (`build_wall_footprints`) to generate `wall_footprints`.  
   - **Extrude walls** (`extrude_walls`) to produce `wall_solids`.  
   - **Resolve door positions** (`resolve_door_positions`) to obtain `door_positions`.  
   - **Cut openings** (`cut_openings`) to finalize `walls_with_openings`.  
   - **Publish** (`publish`) once all artifacts are confirmed.  

2. **Dependency on Starting Stock:** The trajectory assumes pre-existing outputs like `assembled_plan`, `room_boundaries`, and `wall_network` from the starting stock, eliminating the need for tools like `stitch_sheets` or `calibrate_east_sheet`/`calibrate_west_sheet`.  

**Applicability:**  
This sequence is valid for cases where the starting stock includes `assembled_plan`, `room_boundaries`, and `wall_network`, and where door openings are defined via `door_positions` derived from resolved positions.  

**Unresolved Cases:**  
- **Alternative Calibration Paths:** The absence of `calibrate_east_sheet`/`calibrate_west_sheet` in the trajectory does not confirm whether calibration is always unnecessary. It may depend on whether `assembled_plan` already incorporates metric alignment.  
- **Tool Redundancy:** The use of `split_intersections` or `extract_wall_axes` is not tested here, though their outputs (`split_axes`, `wall_axes`) are present in the starting stock.  

**Observations:**  
- **Trajectory R18** confirms the validity of the sequence, with all steps completing without failure.  
- **Evidence Rules Out:** Repeating steps (e.g., rebuilding `floor_slabs`) or omitting `cut_openings` would void the candidate, as seen in the irreversible failure semantics.  
- **Single Example Limitation:** This trajectory does not establish a universal rule; other instances might require calibration or additional steps.  

**Citation:**  
- Trajectory `R18` (FP03) demonstrates the sequence’s success under the given conditions.  
- The starting stock’s pre-existing outputs (`assembled_plan`, `wall_network`, etc.) justify omitting tools like `stitch_sheets`.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Completing a Floor-Plan Model Requires Sequential Calibration, Axis Processing, and Wall Extrusion  

**Supported Rules:**  
1. **Calibration of Fragments:** To assemble a coherent plan, both east and west fragments must be calibrated (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitched (`stitch_sheets`). This establishes a common metric frame for subsequent operations.  
2. **Axis Network Construction:** Wall axes must be extracted (`extract_wall_axes`), split at intersections (`split_intersections`), and welded into a network (`weld_endpoints`) to form a continuous wall structure.  
3. **Wall Development:** Wall footprints (`build_wall_footprints`) must be extruded into full-height solids (`extrude_walls`) to create valid wall geometry.  
4. **Door Integration:** Scheduled openings require resolving door positions in model coordinates (`resolve_door_positions`) and cutting them into wall solids (`cut_openings`).  
5. **Floor Integration:** Floor slabs (`build_floor_slabs`) must be constructed to complete the model.  

**Observations from Trajectory R19:**  
- The trajectory failed at `publish` because the required output `complete_model` was incomplete. The available outputs included `wall_footprints`, `wall_network`, and `assembled_plan`, but critical missing components were `floor_slabs`, `wall_solids`, `walls_with_openings`, and `door_positions`.  
- The sequence up to `build_wall_footprints` was valid, but subsequent steps to extrude walls, resolve doors, and build floors were omitted.  

**Untested Possibility vs. Rules Out:**  
- **Untested Possibility:** Could `complete_model` be achieved without `floor_slabs`? The evidence rules this out, as the target explicitly requires "room floors and walls with all scheduled door openings."  
- **Rules Out:** The absence of `wall_solids` (extruded walls) and `walls_with_openings` (doors) invalidates the model, confirming these steps are mandatory.  

**Alternative Explanations:**  
- The failure might also stem from missing steps like `trace_rooms` or `calibrate_mosaic`, but the trajectory’s available outputs include `assembled_plan` and `wall_network`, suggesting these were not required for the specific deliverable.  
- The rejection could depend on unobserved dependencies (e.g., missing `metric_mosaic`), but the trajectory’s starting stock and steps do not include such components, implying they are not critical for this instance.  

**Applicability:** This skill applies to instances requiring a complete floor-plan model with calibrated fragments, axis networks, extruded walls, door openings, and floor slabs. It does not generalize to cases where only partial components (e.g., walls without floors) are needed.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor Slab Construction Dependency Chain

**Supported Rule:**  
To produce `floor_slabs`, the sequence `weld_endpoints` → `trace_rooms` → `build_floor_slabs` is required. This chain ensures wall networks (`wall_network`) are first formed, enabling room boundary identification (`room_boundaries`), which is a prerequisite for floor slab generation.

**Applicability:**  
This rule applies when the starting inventory includes `wall_axes` and `split_axes` but lacks `room_boundaries` or `wall_network`. The trajectory demonstrates that `weld_endpoints` (step 1) and `trace_rooms` (step 2) are necessary to derive `room_boundaries`, which directly enables `build_floor_slabs` (step 3).

**Unresolved Cases:**  
- Alternative paths (e.g., using `extract_wall_axes` or `calibrate_mosaic` to bypass `weld_endpoints`) are not ruled out in this instance.  
- The necessity of `trace_rooms` for `floor_slabs` may vary depending on whether room boundaries are pre-defined in the starting inventory.  

**Cited Evidence:**  
Trajectory `R20` (instance `FP03`) confirms that `floor_slabs` could only be generated after `room_boundaries` were created via `trace_rooms`, which itself required `wall_network` from `weld_endpoints`. This sequence was critical for the task success.
</trajectory_skill>