<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution via Room Tracing and Calibration  
**Supported Rules:**  
1. **Sequential Dependency:** To produce `door_positions`, the steps `trace_rooms` (generating `room_boundaries`) and `resolve_door_positions` must be executed in sequence.  
2. **Calibration Prerequisite:** `calibrate_mosaic` (producing `metric_mosaic`) is required before `trace_rooms` to align the plan for room boundary detection.  
3. **Wall Network Preparation:** `split_intersections`, `weld_endpoints`, and `extract_wall_axes` must precede `trace_rooms` to ensure a coherent wall network (`wall_network`).  

**Applicability:**  
This sequence applies when the starting inventory includes `assembled_plan` and `source_sheets`, and the target output is `door_positions`. The trajectory (R01) validates this path, as all steps were executed without failure, culminating in a successful publication.  

**Unresolved Cases:**  
- **Alternative Calibration Paths:** The use of `calibrate_mosaic` might not always be necessary if `assembled_plan` already contains metric data. However, the trajectory rules out skipping this step in this instance.  
- **Parallel Processing:** The order of `split_intersections` and `weld_endpoints` could theoretically be reordered, but the trajectory’s success confirms the observed sequence.  

**Evidence-Ruled Out:**  
- `resolve_door_positions` cannot be executed without `room_boundaries` (produced by `trace_rooms`).  
- `trace_rooms` requires a fully resolved wall network (`wall_network`), invalidating shortcuts like omitting `split_intersections` or `weld_endpoints`.  

**Caveat:** This skill is provisional and derived from a single successful trajectory. Variations in starting inventory or target outputs may necessitate adjustments.
</trajectory_skill>

<trajectory_skill id="R02">


### Skill: **Cut Openings After Resolving Door Positions**  
**Applicability**: When the target deliverable requires `walls_with_openings`, ensure `resolve_door_positions` is completed before invoking `cut_openings`.  

**Observations**:  
- The trajectory failed to produce `walls_with_openings` (required output) despite completing `resolve_door_positions` (step 7).  
- The missing step `cut_openings` (which produces `walls_with_openings`) was never executed, leading to publication rejection (step 8).  
- The inventory at step 7 included `wall_solids` (prerequisite for `cut_openings`), but the tool was not applied.  

**Untested Possibility**:  
- Could alternative tools (e.g., `build_wall_footprints`, `extrude_walls`) implicitly handle openings?  
**Evidence Rules Out**:  
- The required output `walls_with_openings` is exclusively produced by `cut_openings`, as confirmed by tool definitions. No other tool generates this artifact.  

**Alternative Explanations**:  
- The sequence might require additional steps (e.g., calibrating sheets or tracing rooms) to validate door positions, but the trajectory’s failure isolates `cut_openings` as the critical missing operation.  

**Rule**:  
If `resolve_door_positions` is completed and `wall_solids` exist, execute `cut_openings` to generate `walls_with_openings`. This step is mandatory for the deliverable and cannot be inferred from prior operations.  

**Citation**: Trajectory `R02` (FP04) demonstrates the necessity of `cut_openings` for success, as its absence directly caused publication rejection.
</trajectory_skill>

<trajectory_skill id="R03">


### Skill: Sequential Processing for Floor Slabs  
**Supported Rules**:  
1. **Dependent Operations**: To produce `floor_slabs`, the following steps must be executed in sequence:  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`.  
   This chain establishes wall axes, resolves intersections, forms a wall network, identifies rooms, and finally constructs floor slabs.  
2. **Starting Stock Utilization**: The initial outputs `assembled_plan`, `metric_mosaic`, and `source_sheets` are prerequisites for calibrating and tracing rooms.  
3. **Publication Requirement**: `publish` must be called **only after** `floor_slabs` is generated, as confirmed by the terminal `publication_accepted` outcome.  

**Applicability**:  
Valid for work orders requiring `floor_slabs` as the deliverable, provided the starting stock includes `assembled_plan`, `metric_mosaic`, and `source_sheets`.  

**Unresolved Cases**:  
- **Alternative Paths**: The trajectory does not test whether `trace_rooms` is strictly necessary (e.g., could `build_floor_slabs` bypass room boundaries?).  
- **Tool Redundancy**: The absence of `calibrate_east_sheet`/`calibrate_west_sheet` in this workflow suggests they are irrelevant for floor slab generation, but this requires further validation.  

**Citations**:  
- Trajectory `R03` demonstrates the sequence leading to a successful `floor_slabs` delivery.  
- Observations confirm each step adds critical outputs (e.g., `wall_network`, `room_boundaries`) required for subsequent operations.  
- The `process_score` increments linearly with each step, reinforcing dependency order.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: **Floor Slabs Construction as a Pre-Publication Requirement**

**Supported Rules:**  
1. **Mandatory Step:** `build_floor_slabs` must be executed **before** `publish` to satisfy the `complete_model` deliverable.  
   - **Applicability:** Valid in cases where `floor_slabs` are explicitly required by the target output (e.g., `complete_model`).  
   - **Observations:** Trajectory R04 failed publication despite completing wall-related steps (e.g., `cut_openings`, `trace_rooms`) but omitted `build_floor_slabs`. The `starting_stock` did not include `floor_slabs`, and the rejected publication suggests this artifact was critical.  

2. **Order Dependency:** `build_floor_slabs` should precede `trace_rooms` and `cut_openings` to ensure structural completeness.  
   - **Applicability:** Relevant when floor slabs are foundational to room boundaries and wall openings.  
   - **Observations:** The sequence in R04 (extrude walls → trace rooms → resolve door positions → cut openings) implicitly assumes floor slabs were already present. Their absence likely invalidated the model’s structural integrity.  

**Untested Possibility:**  
- **Alternative Path:** Could `floor_slabs` be derived from existing outputs (e.g., `wall_network` or `assembled_plan`)?  
  - **Evidence Rules Out:** The `starting_stock` explicitly lists `wall_network` but not `floor_slabs`, and no tool in the context produces `floor_slabs` from these. The failed publication in R04 confirms `floor_slabs` must be explicitly constructed.  

**Residual Uncertainty:**  
- **Single-Case Limitation:** This trajectory does not confirm whether `build_floor_slabs` is universally required or context-dependent (e.g., only for certain room configurations).  
- **Alternative Explanations:** The rejection might stem from missing artifacts beyond `floor_slabs` (e.g., untraced rooms or misaligned door positions), but the absence of `floor_slabs` is the most directly supported cause.  

**Citation:** Trajectory R04 (FP04) demonstrates that omitting `build_floor_slabs` leads to publication rejection, establishing its necessity in this instance.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill:  
**Sequence for Producing `walls_with_openings`**  
To achieve the required deliverable `walls_with_openings`, the following steps must be executed in order:  
1. **`trace_rooms`** → Produces `room_boundaries` (required for defining room enclosures).  
2. **`resolve_door_positions`** → Uses `room_boundaries` to locate openings (produces `door_positions`).  
3. **`cut_openings`** → Applies `door_positions` to `wall_solids` (already in starting_stock) to generate `walls_with_openings`.  

**Observations Establish**:  
- The trajectory confirms that `trace_rooms` and `resolve_door_positions` are prerequisites for `cut_openings`, as their outputs (`room_boundaries`, `door_positions`) are explicitly listed in the inventory after their execution.  
- The `cut_openings` step successfully produces `walls_with_openings`, which matches the work order’s target.  
- The `publish` tool is validly used once all required artifacts (`walls_with_openings`, `assembled_plan`, etc.) are confirmed.  

**Untested Possibility**:  
- Could `resolve_door_positions` be executed without `trace_rooms`? The evidence does not rule this out, as `room_boundaries` is not strictly required for door position resolution in general.  

**Ruled Out in This Case**:  
- Repeating `cut_openings` after `walls_with_openings` is already in inventory would void the candidate (per the rules).  
- Skipping `trace_rooms` or `resolve_door_positions` would leave missing dependencies, preventing `cut_openings` from succeeding.  

**Alternative Explanations**:  
- The workflow may vary depending on starting_stock (e.g., if `wall_solids` were missing, `extrude_walls` would be required first).  
- `trace_rooms` might be optional in other contexts, but this trajectory explicitly uses it.  

**Applicability**:  
This sequence is valid for work orders requiring `walls_with_openings` when `wall_solids` and `room_boundaries` are available. Single examples cannot confirm universal rules.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill: **Resolving Door Positions Requires Explicit Tool Use**

**Supported Rules:**  
1. **Critical Step for Door Positions:** The `resolve_door_positions` tool is necessary to generate `door_positions`, which is the required output for the task. This step must be executed **before** publication.  
   - **Applicability:** When the target deliverable is `door_positions`, this tool must be used with valid inputs (e.g., `wall_solids` or `wall_network`).  
   - **Evidence:** The trajectory failed to produce `door_positions`, leading to a rejected publication. The missing `resolve_door_positions` step directly caused the task failure.  

2. **Dependency on Wall Network:** The `resolve_door_positions` tool requires prior processing to create a coherent wall structure (e.g., `wall_network` from `weld_endpoints`).  
   - **Applicability:** Ensure `wall_network` or equivalent is available before invoking `resolve_door_positions`.  
   - **Evidence:** The trajectory included `weld_endpoints` (producing `wall_network`) but skipped `resolve_door_positions`, leaving the required output unfulfilled.  

**Unresolved Cases:**  
- **Alternative Inputs:** Could `door_positions` be derived from other outputs (e.g., `wall_solids` or `assembled_plan`)? The evidence rules this out, as `resolve_door_positions` is the **only tool** producing `door_positions` in the toolset.  
- **Order of Operations:** While `split_intersections` and `weld_endpoints` are valid steps, their placement does not replace the necessity of `resolve_door_positions` for the task.  

**Trajectory Analysis (R06):**  
- **Observation:** The trajectory completed `split_intersections`, `weld_endpoints`, and `build_wall_footprints` but omitted `resolve_door_positions`, resulting in a missing required output.  
- **Outcome:** The publication was rejected due to the absence of `door_positions`, confirming the criticality of the missing step.  

**Recommendation:**  
Always verify the presence of `resolve_door_positions` in the workflow when `door_positions` is required. This step cannot be inferred from other outputs and must be explicitly executed.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: Room Boundaries Required for Floor Slabs  
**Applicability**: When the target deliverable is `floor_slabs`, the observation establishes that `trace_rooms` (producing `room_boundaries`) must precede `build_floor_slabs`. This is inferred from the failure of trajectory R07, where the absence of `room_boundaries` in the inventory prevented the required output from being generated.  

**Supported Rule**:  
- **Mandatory Dependency**: `trace_rooms` → `room_boundaries` → `floor_slabs`.  
- **Evidence**: Trajectory R07 failed to produce `floor_slabs` despite completing steps like `split_intersections`, `weld_endpoints`, and `extrude_walls`. The missing `room_boundaries` (from unexecuted `trace_rooms`) directly invalidated the final publication.  

**Unresolved Case**:  
- **Alternative Path**: Could `build_floor_slabs` be executed without `room_boundaries` in other contexts? The evidence does not rule this out, as this instance only demonstrates a failure due to missing dependencies.  

**Caveat**: A single failure does not confirm an "always" rule. However, the trajectory explicitly rules out generating `floor_slabs` without `room_boundaries` in this scenario.  

**Cited Trajectory**: R07 (failed publication due to missing `floor_slabs`).
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Wall Openings Require Door Position Calibration  
**Supported Rules:**  
1. **Dependency Chain:** To produce `walls_with_openings`, the step `resolve_door_positions` must succeed first. This step locates openings in model coordinates, which is a prerequisite for `cut_openings`.  
2. **Calibration Precedence:** Calibration steps (`stitch_sheets`, `calibrate_mosaic`) must precede wall-axis extraction (`extract_wall_axes`) and splitting (`split_intersections`) to ensure alignment of fragments.  
3. **Failure Mode:** If `resolve_door_positions` fails (as in trajectory R08), the workflow cannot proceed to cut openings, even if other steps are completed.  

**Observations:**  
- Trajectory R08 completed steps up to `weld_endpoints` (producing `wall_network`), but `resolve_door_positions` failed irreversibly, voiding the candidate.  
- The required output `walls_with_openings` was never generated, confirming that the missing step `cut_openings` (which depends on `door_positions`) was unexecuted.  

**Unresolved Cases:**  
- **Alternative Explanation:** The failure of `resolve_door_positions` might stem from unmet prerequisites (e.g., missing `wall_network` or unaligned sheets), but the trajectory’s steps already included `stitch_sheets` and `weld_endpoints`, suggesting alignment was achieved.  
- **Untested Possibility:** If `resolve_door_positions` had succeeded, would `cut_openings` then complete? The trajectory does not confirm this, so the relationship between these steps remains conditional.  

**Applicability:** This skill applies to workflows requiring wall openings, where door positioning calibration is critical. It does not establish an "always" rule but highlights a necessary sequence in this instance.
</trajectory_skill>

<trajectory_skill id="R09">


### Skill: Floor-Plan Completion Sequence  
**Supported Rule**: To achieve a valid `complete_model`, the following steps must be executed in sequence:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to resolve axis crossings.  
3. **Weld endpoints** (`weld_endpoints`) to form a coherent wall network.  
4. **Trace rooms** (`trace_rooms`) to identify enclosed spaces.  
5. **Build floor slabs** (`build_floor_slabs`) for base surfaces.  
6. **Resolve door positions** (`resolve_door_positions`) to locate openings.  
7. **Extrude walls** (`extrude_walls`) to create full-height wall solids.  
8. **Cut openings** (`cut_openings`) to integrate door/doorway positions.  

**Applicability**: This sequence is required when starting stock includes `assembled_plan`, `metric_mosaic`, and `source_sheets`, and the target deliverable is `complete_model`.  

**Unresolved Case**: The trajectory failed to include steps 7 and 8 (extrude walls, cut openings), leading to publication rejection. This rules out the possibility that steps 1–6 alone suffice for `complete_model`. However, the absence of `walls_with_openings` in the final inventory confirms that these steps are mandatory.  

**Observation**: The trajectory’s `process_score` (0.6) reflects partial progress, but the final `publish` action failed due to missing required outputs. This validates that steps 7 and 8 are critical and untested in this instance.  

**Citation**: Trajectory `R09` (FP04) demonstrates that omitting wall extrusion and opening cuts voids the deliverable, even if other steps are completed.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Dependency Chain**:  
   - `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish`  
   - Each step requires the output of the prior step (e.g., `wall_network` enables `build_wall_footprints`, `wall_solids` enables `cut_openings`).  
2. **Critical Outputs**:  
   - `assembled_plan` and `metric_mosaic` (from starting_stock) are foundational for calibrating and aligning all subsequent operations.  
   - `split_axes` and `wall_axes` (from starting_stock) are prerequisites for `trace_rooms` and `resolve_door_positions`.  

**Observations**:  
- The trajectory confirms that all steps completed without irreversible failure, with `process_score` incrementally increasing (0.125 → 1.0).  
- `publish` succeeded only after all required outputs (`walls_with_openings`, `floor_slabs`, `room_boundaries`, etc.) were in inventory.  

**Untested Possibility**:  
- Could `trace_rooms` or `resolve_door_positions` be reordered? The evidence rules out this alternative, as `room_boundaries` and `door_positions` are explicitly generated in steps 4 and 6, respectively, and are required for final assembly.  

**Unresolved Case**:  
- The role of `calibrate_east_sheet`/`calibrate_west_sheet` (not used in this trajectory) remains untested. The current workflow assumes `metric_mosaic` (from starting_stock) suffices for calibration.  

**Applicability**:  
This skill applies to instances where starting_stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`. It assumes no missing steps (e.g., `stitch_sheets` is not required here).  

**Citation**: Trajectory `R10` (FP04) demonstrates successful execution of this sequence, with `task_success`: `true`.
</trajectory_skill>

<trajectory_skill id="R11">


### Skill: Floor Slab Construction Workflow  
**Supported Rules**:  
1. **Wall Network Formation**: `weld_endpoints` must precede room boundary identification to establish a coherent wall network (`wall_network`).  
2. **Room Boundary Extraction**: `trace_rooms` requires a validated wall network and assembled plan (`assembled_plan`) to define enclosed spaces (`room_boundaries`).  
3. **Floor Slab Generation**: `build_floor_slabs` depends on room boundaries and metric calibration (`metric_mosaic`) to produce valid outputs.  
4. **Publication Dependency**: `publish` necessitates all required outputs (`floor_slabs`) and confirmed inventory alignment.  

**Applicability**:  
- Validated in trajectory **R11** (FP04) where the sequence `weld_endpoints → trace_rooms → build_floor_slabs → publish` achieved a successful task success (`task_success`: `true`).  
- The process score incrementally increased (0.25 → 0.75 → 1.0), confirming each step’s necessity.  

**Unresolved Cases**:  
- **Alternative Order**: Could `trace_rooms` be executed before `weld_endpoints`? The evidence does not test this, but the observed success implies dependency on wall network integrity.  
- **Missing Inputs**: If `metric_mosaic` were absent, `build_floor_slabs` would fail, but this scenario is untested.  

**Caveats**:  
- This sequence is derived from a single successful trajectory and cannot guarantee universal applicability.  
- Other workflows (e.g., using `extract_wall_axes` or `split_intersections`) might yield valid results but are not explored here.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Floor-Plan Model Completion Sequence  
**Supported Rules:**  
1. **Dependency Order:**  
   - `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish`.  
   - Each step requires the output of the prior step (e.g., `wall_solids` from `extrude_walls` enables `trace_rooms`).  

2. **Publication Requirements:**  
   - `publish` requires all intermediate outputs: `walls_with_openings`, `floor_slabs`, `room_boundaries`, and `assembled_plan` (from starting_stock).  

**Observations from Trajectory R12:**  
- The sequence incrementally builds the model, with each step adding one required output (e.g., `wall_solids` in step 2, `room_boundaries` in step 3).  
- The final `publish` step succeeds only after all artifacts are present, validated by the `process_score` reaching 1.0.  

**Unresolved Cases:**  
- Alternative orders (e.g., `stitch_sheets` before `build_wall_footprints`) are not tested here.  
- The role of `calibrate_east_sheet`/`calibrate_west_sheet` in the starting_stock is untested but not ruled out.  

**Applicability:**  
This sequence works for trajectories with starting_stock including `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, and `wall_network`.  

**Citation:** Trajectory R12 (steps 1–7) demonstrates this workflow, with `process_score` confirming valid operations.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: **Resolving Door Positions is Mandatory Before Publication**

**Supported Rules:**  
To fulfill a task requiring `door_positions` as a deliverable, the `resolve_door_positions` tool must be executed **before** using the `publish` tool. This step is critical because the `door_positions` output is explicitly required by the work order, and its absence invalidates the publication attempt.  

**Applicability:**  
This rule applies to work orders where the target deliverable is `door_positions` and the starting inventory does not include this output. The trajectory demonstrates that omitting `resolve_door_positions` leads to a **publication rejection** (as seen in `R13`), confirming its necessity.  

**Unresolved Cases:**  
- If `door_positions` is already present in the starting inventory, this step may be skipped. However, the provided trajectory does not include such a scenario.  
- Alternative workflows (e.g., deriving door positions from `wall_solids` or `split_axes`) are not tested here and could be viable in other contexts.  

**Evidence:**  
- **Trajectory R13** failed publication because `door_positions` was missing, despite completing steps like `trace_rooms` and `extrude_walls`.  
- The `resolve_door_positions` tool is the only one that produces `door_positions`, making it irreplaceable in this context.  

**Caveat:**  
This rule is provisional and applies specifically to the given instance. A single failure does not establish a universal "always" rule, but it highlights the necessity of `resolve_door_positions` in this case.
</trajectory_skill>

<trajectory_skill id="R14">


### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, first extrude walls (`extrude_walls`) to generate `wall_solids`, then resolve door positions (`resolve_door_positions`) to determine openings, and finally cut openings (`cut_openings`).  
**Applicability**: Valid for tasks requiring scheduled openings in wall solids, given `wall_solids` and `door_positions` as prerequisites.  
**Unresolved Cases**: The inclusion of `trace_rooms` in the trajectory (which produces `room_boundaries`) is not strictly required here, but may be an alternative path in other contexts. This instance does not confirm or refute its necessity.  
**Observations**:  
- **Trajectory R14** successfully achieved the goal by following `extrude_walls → resolve_door_positions → cut_openings`.  
- **Evidence rules out**: Reordering (e.g., `cut_openings` before `resolve_door_positions`) or omitting `extrude_walls`.  
- **Alternative**: `trace_rooms` might be used in other workflows but is not critical for this specific deliverable.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill:  
**"After tracing rooms (room_boundaries), build_floor_slabs must be executed to produce the required output. This step is necessary to fulfill the deliverable, as evidenced by the publication rejection in trajectory R15 when floor_slabs were absent."**

---

### Observations & Rules:  
1. **Required Dependency**:  
   - The target deliverable (`floor_slabs`) is not produced in the trajectory.  
   - `trace_rooms` (step 2) generates `room_boundaries`, but this alone does not satisfy the work order’s requirement.  
   - The `build_floor_slabs` tool is the sole producer of `floor_slabs`, which is explicitly listed as the required output.  

2. **Evidence Rules Out**:  
   - Skipping `build_floor_slabs` leads to a failed publication (trajectory R15, step 4).  
   - No alternative tool in the inventory produces `floor_slabs`.  

3. **Untested Possibility**:  
   - Could `floor_slabs` be derived from other outputs (e.g., `wall_solids` or `metric_mosaic`)?  
   - The trajectory does not test this, and the tools do not support such derivation.  

4. **Applicability**:  
   - Valid only when `room_boundaries` (from `trace_rooms`) and `wall_solids` (from `extrude_walls`) are present.  
   - Assumes `build_floor_slabs` is not redundant in other contexts (e.g., if floor slabs are already implied by walls).  

---

### Unresolved Cases:  
- If `floor_slabs` could be inferred from `wall_solids` or other outputs, this skill might be unnecessary. However, the tools and trajectory do not support such an inference.  
- The skill does not address cases where `trace_rooms` fails or produces incomplete boundaries.
</trajectory_skill>

<trajectory_skill id="R16">


### Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Dependent Order:**  
   - `build_floor_slabs` and `build_wall_footprints` must precede `extrude_walls` (wall solids require footprints).  
   - `resolve_door_positions` must occur before `cut_openings` (door positions define openings).  
   - `extrude_walls` and `resolve_door_positions` are prerequisites for `cut_openings` (walls_with_openings).  
   - All intermediate outputs (e.g., `wall_network`, `split_axes`, `room_boundaries`) from starting_stock are reusable but not directly required for the final deliverable.  

2. **Publication Condition:**  
   - `publish` requires `walls_with_openings`, `floor_slabs`, and `assembled_plan` (from starting_stock) to be present.  

**Applicability:**  
This sequence works for trajectories where starting_stock includes `assembled_plan`, `metric_mosaic`, `room_boundaries`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network`.  

**Unresolved Cases:**  
- Alternative orders (e.g., `extrude_walls` before `build_wall_footprints`) may fail due to missing inputs.  
- If `walls_with_openings` is missing, `publish` cannot proceed.  

**Evidence:**  
Trajectory R16 (FP04) successfully completes the task by following this sequence, validated by incremental `process_score` increases and final `task_success`.  

**Excluded Possibilities:**  
- Reusing `wall_footprints` after `extrude_walls` is invalid (tool single-use).  
- Skipping `resolve_door_positions` would prevent `cut_openings` (observed in R16’s step 4).
</trajectory_skill>

<trajectory_skill id="R17">


### Skill: Wall Openings Require Explicit Cutting  
**Applicability**: When the target deliverable is `walls_with_openings`, ensure `cut_openings` is executed after `extrude_walls`.  
**Observations**:  
- Trajectory R17 failed to produce `walls_with_openings` because `cut_openings` was omitted, despite completing steps like `extrude_walls` and `build_wall_footprints`.  
- The process score stagnated at 0.66 after step 7, indicating missing required operations.  
- Publication was rejected due to absence of `walls_with_openings` in the inventory.  

**Unresolved Cases**:  
- Could `resolve_door_positions` or `stitch_sheets` indirectly enable openings? No evidence supports this; `cut_openings` explicitly produces the required output.  
- Is `walls_with_openings` contingent on prior calibration steps (e.g., `calibrate_east_sheet`)? The trajectory’s success without them suggests independence.  

**Rule**:  
If `extrude_walls` is completed but `walls_with_openings` is missing, `cut_openings` must be invoked next. This step is not inferable from earlier outputs like `wall_solids` or `wall_network`.  

**Citation**: Trajectory R17 (FP04) confirms failure without `cut_openings`, while other steps (e.g., `trace_rooms`, `build_floor_slabs`) are unrelated to openings.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Missing Floor Slabs and Door Openings Invalidate Publication**

**Supported Rules:**  
1. **Floor Slabs are Required:** The `build_floor_slabs` tool must be executed to produce `floor_slabs`, as its absence in the inventory directly correlates with the publication rejection.  
2. **Door Openings are Required:** The `cut_openings` and `resolve_door_positions` tools must be used to generate `walls_with_openings` and `door_positions`, as these are critical for a complete model but were not included in the trajectory.  
3. **Order Dependency:** Steps like `trace_rooms` and `extrude_walls` are prerequisites for `cut_openings`, but their execution alone is insufficient without downstream operations.  

**Applicability:**  
This rule applies to work orders requiring `complete_model` as the deliverable, where starting_stock includes `assembled_plan`, `metric_mosaic`, and `wall_axes`. The trajectory demonstrates that omitting `build_floor_slabs`, `cut_openings`, and `resolve_door_positions` results in a failed publication.  

**Unresolved Cases:**  
- **Alternative Calibration Paths:** The presence of `metric_mosaic` in starting_stock suggests calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`, `stitch_sheets`) may have been completed externally, but this is unverified.  
- **Redundant Steps:** The sequence `split_intersections → weld_endpoints → build_wall_footprints → extrude_walls` is valid, but its necessity for `complete_model` remains untested without further evidence.  

**Evidence-Ruled Out:**  
- The absence of `floor_slabs` and `walls_with_openings` in the final inventory definitively invalidates the publication, confirming these outputs are mandatory.  
- The trajectory’s success score (`0.55`) reflects incomplete processing, not a failure of individual steps, highlighting the need for all required outputs.  

**Untested Possibility:**  
A scenario where `metric_mosaic` alone satisfies calibration requirements, bypassing `calibrate_east_sheet`/`calibrate_west_sheet`, remains unexplored. However, the trajectory’s starting_stock already includes `metric_mosaic`, so this is not critical to the current instance.  

**Citation:** Trajectory `R18` (FP04) observes publication rejection due to missing `floor_slabs` and `walls_with_openings`, confirming their necessity.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Wall Openings Workflow  
**Rule**: To produce `walls_with_openings`, first execute `build_wall_footprints`, then `extrude_walls`, followed by `resolve_door_positions`, and finally `cut_openings`. This sequence ensures wall solids are generated, door positions are resolved, and openings are accurately cut.  

**Applicability**: Validated in trajectory **R19** (FP04), where this sequence successfully fulfilled the work order for "Deliver the walls with all scheduled openings cut." The steps were executed in order, and the final `publish` action was accepted.  

**Untested Possibilities**:  
- Alternative paths might exist (e.g., using `wall_network` directly instead of `build_wall_footprints`).  
- The role of `assembled_plan` or `metric_mosaic` in this workflow remains unexplored.  

**Ruled Out Cases**:  
- Repeating `cut_openings` after `walls_with_openings` is already produced would void the candidate (per the "single-use" constraint).  
- Skipping `resolve_door_positions` would leave openings unlocated, making `cut_openings` infeasible.  

**Preserved Alternatives**:  
- The dependency on `build_wall_footprints` may not always be required (e.g., if `wall_solids` is already available).  
- `resolve_door_positions` could theoretically be reordered relative to `extrude_walls` in some contexts.  

**Caveat**: This sequence works for the given instance but does not generalize to all scenarios.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Wall Openings Workflow  
**Rule:** To produce `walls_with_openings`, first extrude walls into `wall_solids`, resolve door positions via `resolve_door_positions`, then cut openings using `cut_openings`. This sequence is required when `door_positions` and `wall_solids` are not pre-existing in the inventory.  

**Applicability:**  
- **Established by observations:** Trajectory R20’s success confirms that `cut_openings` depends on both `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`). The step-by-step completion of these tools before `publish` aligns with the required output `walls_with_openings`.  
- **Untested possibility:** Could `resolve_door_positions` be bypassed if door placements are pre-defined? This case rules out such a shortcut, as `door_positions` was explicitly generated.  
- **Alternative explanations:** If `door_positions` were already available in starting_stock, `resolve_door_positions` might be skipped. However, this instance’s starting_stock lacks it, making the observed sequence mandatory here.  

**Limitation:** This rule applies to cases where `wall_solids` and `door_positions` are not pre-existing. Other workflows might vary based on initial inventory.  

**Citation:** Trajectory R20 (instance FP04) demonstrates the validated sequence, with `process_score` reaching 1.0 upon successful publication.
</trajectory_skill>