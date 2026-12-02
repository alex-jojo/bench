<trajectory_skill id="R01">


### Provisional Skill: Resolving Door Positions Requires Wall Network and Room Boundaries

**Supported Rules:**  
To produce `door_positions`, the intermediate outputs `wall_network` and `room_boundaries` must be present in the inventory. This sequence was critical in the successful trajectory (R01), where these outputs were generated prior to invoking `resolve_door_positions`.  

**Applicability:**  
This rule applies to instances where the target deliverable is `door_positions` and the workflow includes assembling a wall network and defining room boundaries. The calibration of the mosaic (`calibrate_mosaic`) and other preprocessing steps (e.g., `split_intersections`, `weld_endpoints`, `trace_rooms`) are prerequisites but not directly required for resolving door positions.  

**Unresolved Cases:**  
- **Alternative Pathways:** The trajectory does not rule out scenarios where `door_positions` could be resolved without explicitly tracing rooms (e.g., if room boundaries are inferred from other data).  
- **Tool Dependencies:** The use of `calibrate_mosaic` in this case may not be universally necessary if the `assembled_plan` is already available from starting stock.  

**Observations from R01:**  
- `wall_network` (step 4) and `room_boundaries` (step 5) were confirmed as prerequisites for `resolve_door_positions` (step 6).  
- The absence of these outputs would have invalidated the candidate, as evidenced by the irreversible failure rule.  

**Caveats:**  
This skill is derived from a single successful trajectory and cannot establish universal rules. Other workflows may involve different dependencies or bypass certain steps under alternative conditions.
</trajectory_skill>

<trajectory_skill id="R02">


### Skill: Wall Openings Require Explicit Cutting  
**Supported Rule**: To produce `walls_with_openings`, the `cut_openings` tool must be applied after resolving door positions (`door_positions`).  
**Applicability**: This rule applies when the target deliverable is `walls_with_openings` and `door_positions` is available.  
**Observations**:  
- Trajectory R02 resolved door positions (step 7) but skipped `cut_openings`, resulting in a publication rejection.  
- The inventory never included `walls_with_openings`, confirming the necessity of this step.  
**Unresolved Case**: If `door_positions` is missing, `cut_openings` cannot proceed. However, this scenario is not tested here.  
**Alternative Explanation**: The rejection might stem from missing outputs unrelated to openings (e.g., floor slabs or room boundaries), but the absence of `walls_with_openings` directly rules out this possibility.  

**Citation**: Trajectory R02 (steps 1–8) demonstrates that `cut_openings` was omitted, leading to a failed publication.
</trajectory_skill>

<trajectory_skill id="R03">


### Skill: Generating Floor Slabs via Room Boundaries  
**Supported Rule**:  
To produce `floor_slabs`, the intermediate output `room_boundaries` must be generated first via `trace_rooms`. This sequence is validated in trajectory **R03** (FP04), where `trace_rooms` (step 4) outputs `room_boundaries`, which is then used as input for `build_floor_slabs` (step 5). The successful publication of `floor_slabs` confirms this dependency.  

**Observations Establish**:  
- The workflow `trace_rooms → build_floor_slabs` is valid under the recorded conditions (starting_stock includes `assembled_plan`, `metric_mosaic`, and `source_sheets`).  
- `build_floor_slabs` requires prior room boundary identification, as evidenced by the availability of `room_boundaries` in step 5.  

**Untested Possibility**:  
Alternative workflows might bypass `trace_rooms` (e.g., using `wall_network` or `split_axes` directly for slab creation). However, the evidence does not rule out such paths, as this trajectory only demonstrates one valid sequence.  

**Unresolved Cases**:  
- Whether `build_floor_slabs` can operate without `room_boundaries` (e.g., via geometric inference from `wall_solids` or `wall_network`).  
- Variability in starting_stock (e.g., if `room_boundaries` were absent, would `build_floor_slabs` still function?).  

**Note**: This example does not establish an absolute rule; it only confirms a viable pathway under the specific conditions of trajectory R03.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: **Floor Slabs Construction as a Mandatory Precondition for Publication**

#### **Supported Rules**  
1. **Floor Slabs Requirement**: The `complete_model` deliverable necessitates the presence of `floor_slabs` in the inventory. This is inferred from the failure of the `publish` step in trajectory R04, where `floor_slabs` were absent despite all other required components (e.g., `walls_with_openings`, `room_boundaries`) being present.  
   - **Applicability**: This rule applies when the target deliverable includes floor structures (e.g., `floor_slabs`) and the `publish` tool is used.  
   - **Evidence**: In R04, the absence of `floor_slabs` (not produced by any step) directly correlates with the `publication_rejected` outcome.  

2. **Tool Order Dependency**: The `build_floor_slabs` tool must be executed **before** `publish` to ensure `floor_slabs` are available.  
   - **Applicability**: This rule applies when `floor_slabs` are a required component of the deliverable and are not part of the starting stock.  
   - **Evidence**: The trajectory omitted `build_floor_slabs`, leading to a failed publication.  

#### **Unresolved Cases**  
- **Alternative Explanation**: The `metric_mosaic` or `assembled_plan` might require recalibration (e.g., `calibrate_mosaic`), but the trajectory’s success in producing `metric_mosaic` without explicit calibration suggests this is not critical here.  
- **Untested Possibility**: Could `floor_slabs` be implicitly generated by another tool (e.g., `extrude_walls`)? No, as `extrude_walls` produces `wall_solids`, not `floor_slabs`.  

#### **Citations**  
- **Trajectory R04**: The `publish` step failed due to missing `floor_slabs` (step 5).  
- **Observation**: The starting stock did not include `floor_slabs`, and no tool in the sequence generated it.  

#### **Conclusion**  
This skill establishes that `floor_slabs` must be explicitly constructed using `build_floor_slabs` before publication. While the evidence rules out the possibility of `floor_slabs` being generated by other tools, alternative dependencies (e.g., recalibration) remain untested.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill:  
**Sequence for Producing `walls_with_openings`**  
- **Supported Rule**: To generate `walls_with_openings`, first trace rooms (`trace_rooms`) to establish `room_boundaries`, then resolve door positions (`resolve_door_positions`) to determine `door_positions`, and finally cut openings in `wall_solids` using `cut_openings`.  
- **Applicability**: Valid when `wall_solids` are present in the starting inventory (as in this instance).  
- **Unresolved Cases**:  
  - **Alternative Path**: If `wall_solids` are absent, `extrude_walls` might be required first, but this is untested here.  
  - **Dependency**: The necessity of `trace_rooms` for `resolve_door_positions` is implied but not explicitly validated; other workflows might bypass it.  
- **Ruled Out**:  
  - `cut_openings` cannot be applied without `door_positions` (as `door_positions` is a prerequisite in this trajectory).  
  - Skipping `trace_rooms` would risk misaligned openings, though this is not confirmed by this single instance.  

**Observations**:  
- Trajectory `R05` successfully completes the task by following the sequence `trace_rooms → resolve_door_positions → cut_openings`, confirming the viability of this path under the given conditions.  
- The presence of `wall_solids` in starting_stock eliminates the need for intermediate steps like `extrude_walls` in this case.  
- The terminal `publish` action validates that all required artifacts (`walls_with_openings`) are available, establishing the sequence’s efficacy for this instance.  

**Caveat**: This rule applies to scenarios with `wall_solids` and `room_boundaries` as prerequisites. Other configurations may require adjustments.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill: Resolving Door Positions Requires Wall Openings and Coordinates  
**Supported Rules**:  
1. **Door Position Resolution Dependency**: The `resolve_door_positions` tool (producing `door_positions`) is required to fulfill the target deliverable. This step cannot be omitted, as evidenced by the failed publication in trajectory R06.  
2. **Wall Structure Precondition**: `resolve_door_positions` depends on prior steps creating wall solids (`wall_solids`) or walls with openings (`walls_with_openings`), which are not directly produced in the trajectory. The absence of these outputs in the final inventory confirms this dependency.  
3. **Order of Operations**: The sequence `split_intersections → weld_endpoints → extrude_walls → cut_openings → resolve_door_positions` is implied as necessary, but the trajectory skips `extrude_walls` and `cut_openings`, leaving `door_positions` unattainable.  

**Unresolved Cases**:  
- **Alternative Path**: Could `resolve_door_positions` operate on `wall_footprints` (produced by `build_wall_footprints`) instead of `wall_solids`? The trajectory’s failure suggests this is invalid, but the evidence does not explicitly test this possibility.  
- **Calibration Role**: The presence of `metric_mosaic` (from `calibrate_mosaic`) might influence coordinate alignment, but its exact role in `resolve_door_positions` remains unexplored.  

**Citations**:  
- Trajectory R06’s failed publication confirms `door_positions` was absent.  
- The trajectory’s inventory never included `walls_with_openings` or `wall_solids`, ruling out direct use of `wall_footprints` for door resolution.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: **Build Floor Slabs as a Required Step**
**Supported Rules**:  
- The deliverable **floor_slabs** must be explicitly generated via the `build_floor_slabs` tool.  
- This tool is **not implicitly derived** from other operations (e.g., wall extrusion or axis splitting).  
- The trajectory **fails to include** `build_floor_slabs`, leading to a rejected publication.  

**Observations**:  
- Trajectory R07’s final `publish` step lacks `floor_slabs` in the inventory, directly causing rejection.  
- Starting_stock and intermediate outputs (e.g., `wall_solids`, `wall_network`) do not produce `floor_slabs` via any listed tool.  
- The absence of `build_floor_slabs` in the steps confirms it is **required** for the target deliverable.  

**Unresolved Cases**:  
- **Alternative pathway**: Could `floor_slabs` be generated via an unlisted or reordered tool? The evidence rules this out, as all tools are explicitly defined.  
- **Dependency order**: Is `build_floor_slabs` contingent on prior steps (e.g., `trace_rooms`)? The trajectory’s failure does not confirm or deny this, as the missing step is definitive.  

**Applicability**:  
- Use `build_floor_slabs` **after** wall-related operations (e.g., `extrude_walls`) to ensure floor slabs are constructed.  
- Verify `floor_slabs` is in the inventory before invoking `publish`.  

**Citation**: Trajectory R07 (FP04) explicitly omits `build_floor_slabs`, resulting in a publication rejection. This establishes the necessity of the tool for the deliverable.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: Wall Openings Require Extruded Walls and Door Positions  
**Supported Rules:**  
1. **Extrude walls first**: To generate `walls_with_openings`, the intermediate output `wall_solids` (from `extrude_walls`) is mandatory. This was missing in the failed trajectory (R08), as `extrude_walls` was not executed.  
2. **Door positions depend on wall solids**: The `resolve_door_positions` tool requires `wall_solids` as input to locate openings in model coordinates. The failure in step 6 (R08) confirms this dependency, as the tool voided the candidate when called without valid inputs.  
3. **Order of operations**: `extrude_walls` → `resolve_door_positions` → `cut_openings` is the required sequence. Skipping `extrude_walls` invalidates subsequent steps.  

**Unresolved Cases:**  
- **Alternative input for `resolve_door_positions`**: Could door positions be derived from earlier outputs like `wall_axes` or `split_axes`? The evidence (R08) rules this out, as the tool failed without `wall_solids`.  
- **Parallel processing**: Could `resolve_door_positions` and `extrude_walls` be reordered? The trajectory’s failure suggests `extrude_walls` must precede it.  

**Applicability:** This rule applies to workflows requiring `walls_with_openings` as the final output. Avoid calling `resolve_door_positions` or `cut_openings` without first generating `wall_solids`.  

**Cited Evidence:** Trajectory R08’s step 6 failure (voided candidate) and missing `wall_solids` in the inventory.
</trajectory_skill>

<trajectory_skill id="R09">


### Skill: Wall Solidification and Opening Integration  
**Supported Rules:**  
1. **Extrusion Requirement:** Wall solids (`wall_solids`) must be generated via `extrude_walls` before openings can be cut.  
2. **Opening Integration:** Scheduled door positions (`door_positions`) require `cut_openings` to produce `walls_with_openings`, a critical component of `complete_model`.  
3. **Order Dependency:** `extrude_walls` and `cut_openings` must precede `publish` to ensure all structural elements (floors, walls, openings) are finalized.  

**Applicability:**  
- **Valid in this instance:** The trajectory omitted `extrude_walls` and `cut_openings`, leaving `wall_network` and `door_positions` incomplete. The failed `publish` confirms these steps are mandatory.  
- **Unresolved Cases:** If `wall_solids` already exist (e.g., from prior processing), `cut_openings` might be skipped. However, this instance’s starting stock did not include `wall_solids`.  

**Untested Possibility:**  
- Could `walls_with_openings` be derived directly from `wall_network` and `door_positions` without `extrude_walls`? The evidence rules this out, as `wall_network` represents endpoints, not solid geometry.  

**Observations:**  
- Trajectory R09’s `publish` failure aligns with missing `walls_with_openings` (required for `complete_model`).  
- `door_positions` alone cannot create openings; they must be applied to solid walls.  

**Alternative Explanations:**  
- If `wall_solids` were pre-existing (not in starting stock), `cut_openings` might be redundant. However, this instance’s steps did not include `extrude_walls`, so `wall_solids` were never generated.
</trajectory_skill>

<trajectory_skill id="R10">


### Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Weld Endpoints First:** `weld_endpoints` must precede wall-related operations (e.g., `extrude_walls`, `cut_openings`) to form a coherent wall network (`wall_network`).  
   - *Observation (R10, Step 1):* `wall_network` is generated before `wall_solids`, ensuring walls are connected.  
   - *Untested Possibility:* Could `wall_network` be created later? No, as `wall_solids` depends on it.  

2. **Wall Footprints and Extrusion:** `build_wall_footprints` → `extrude_walls` is required to produce `wall_solids`.  
   - *Observation (R10, Steps 2–3):* `wall_footprints` is created before `wall_solids`, aligning with geometric dependencies.  
   - *Evidence Rules Out:* Skipping `build_wall_footprints` would fail to generate `wall_solids`.  

3. **Room Boundaries and Floor Slabs:** `trace_rooms` must occur before `build_floor_slabs` to define room boundaries.  
   - *Observation (R10, Steps 4–5):* `room_boundaries` is available before `floor_slabs`, ensuring floors align with rooms.  
   - *Alternative Explanation:* Could floors be built without room boundaries? Possibly, but this sequence ensures accuracy.  

4. **Door Openings Dependency:** `resolve_door_positions` → `cut_openings` is critical for openings.  
   - *Observation (R10, Steps 6–7):* `door_positions` is generated before `walls_with_openings`, validating positional data.  
   - *Untested Possibility:* Could openings be cut without resolving positions? No, as `door_positions` is a prerequisite.  

**Unresolved Cases:**  
- **Order Flexibility:** Could `split_intersections` or `calibrate_*` tools be inserted earlier? The trajectory does not include them, but their absence does not invalidate the sequence.  
- **Parallel Processing:** Could some steps (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`) be interleaved? The recorded order does not require it, but the rules do not prohibit it.  

**Applicability:** This sequence works for the given instance (FP04) but may vary based on starting_stock or target deliverables. Always verify prerequisite outputs before processing.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill:  
**"To generate floor slabs for enclosed rooms, first weld wall endpoints into a network, then trace room boundaries, and finally build floor slabs. This sequence avoids requiring wall extrusion or door positioning in this instance."**  

### Observations:  
1. **Welding endpoints** (`wall_network`) and **tracing rooms** (`room_boundaries`) were critical steps in this trajectory, producing outputs directly usable for `build_floor_slabs`.  
2. **No extrusion** (`wall_solids`) or **door resolution** (`door_positions`) was required, as the starting stock included `split_axes` and `assembled_plan`, which likely provided sufficient geometric context.  
3. **Publication** succeeded after `floor_slabs` was generated, confirming the deliverable met the work order’s target.  

### Untested Possibilities:  
- **Alternative path**: If `wall_solids` were missing from the starting stock, extruding walls might be necessary. However, this instance’s inventory bypassed that step.  
- **Door integration**: The absence of `door_positions` suggests door openings were not part of the required deliverable here, though this could vary by task.  

### Resolved Cases:  
- **Rules out** the need for `calibrate_east_sheet`/`calibrate_west_sheet` or `stitch_sheets` in this workflow, as the `assembled_plan` and `metric_mosaic` were already available.  
- **Does not generalize** to all scenarios; for example, if wall extrusion or door alignment were required, additional steps would be needed.  

### Applicability:  
Valid when starting stock includes `split_axes`, `assembled_plan`, and `wall_axes`, and the target is solely floor slabs without requiring wall solids or door details.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rule**: To deliver a complete model, process steps must follow this order:  
1. **Build wall footprints** (`build_wall_footprints`) to establish foundational wall geometry.  
2. **Extrude walls** (`extrude_walls`) to generate full-height wall solids.  
3. **Trace rooms** (`trace_rooms`) to define room boundaries and identify enclosed spaces.  
4. **Build floor slabs** (`build_floor_slabs`) to create room floor structures.  
5. **Resolve door positions** (`resolve_door_positions`) to map scheduled openings.  
6. **Cut openings** (`cut_openings`) to modify wall solids with door/exit placements.  
7. **Publish** (`publish`) the final model once all artifacts are available.  

**Observations**:  
- The trajectory confirms that each step’s output (e.g., `wall_footprints`, `wall_solids`, `room_boundaries`, `door_positions`, `walls_with_openings`) is required for subsequent steps.  
- The sequence avoids redundant processing (e.g., `extrude_walls` depends on `wall_footprints` from Step 1).  
- The final `publish` action succeeds only after all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) are in the inventory.  

**Unresolved Cases**:  
- **Alternative Order**: Could `trace_rooms` be performed before `extrude_walls`? The evidence does not test this, but the starting stock includes `wall_network` (from `weld_endpoints`), which might allow room tracing independently.  
- **Missing Inputs**: If `wall_solids` were missing, `cut_openings` would fail, but the trajectory assumes prior steps are completed.  

**Applicability**: Valid for this instance (FP04-R12) but not generalized as an absolute rule. Other trajectories may vary based on starting stock or tool availability.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: Door Position Resolution Dependency  
**Supported Rule**: To deliver `door_positions`, the `resolve_door_positions` tool must be executed after `weld_endpoints` or `extrude_walls` to ensure wall solids/axes are available.  
**Applicability**: Required when `door_positions` is a target output and `split_axes`, `wall_network`, or `wall_solids` exist in the inventory.  
**Unresolved Case**: If `resolve_door_positions` is skipped, `publish` fails due to missing `door_positions` (as seen in trajectory R13).  
**Citation**: Trajectory R13’s failed publish confirms `door_positions` was absent, while `wall_solids` existed but were insufficient for door placement.  
**Alternative**: Could `cut_openings` suffice without `resolve_door_positions`? Evidence rules this out, as `cut_openings` requires explicit door coordinates.
</trajectory_skill>

<trajectory_skill id="R14">


### Skill: Sequential Processing for Walls with Openings  
**Supported Rules:**  
1. **Extrude walls** (`extrude_walls`) must precede **cutting openings** (`cut_openings`) to generate `walls_with_openings`.  
2. **Resolve door positions** (`resolve_door_positions`) is a required intermediate step to provide input for `cut_openings`.  
3. **Trace rooms** (`trace_rooms`) and other outputs like `room_boundaries` are not directly necessary for this deliverable but may be part of the broader workflow.  

**Applicability:**  
This sequence applies when the target is `walls_with_openings`, and the starting inventory lacks `door_positions`. The steps ensure wall solids are created, door positions are resolved, and openings are cut.  

**Unresolved Cases:**  
- Whether `trace_rooms` is mandatory for all instances (e.g., if room boundaries affect opening placement).  
- Alternative paths where `door_positions` might be derived from other tools (e.g., `split_intersections` or `wall_network`).  

**Evidence:**  
Trajectory R14 confirms that `extrude_walls` → `resolve_door_positions` → `cut_openings` successfully produces `walls_with_openings` without conflicts. Attempts to skip `resolve_door_positions` would fail due to missing inputs.  

**Caveat:**  
This example does not establish a universal rule; other workflows might involve different dependencies.
</trajectory_skill>

<trajectory_skill id="R15">


### Skill: **Build Floor Slabs Post-Room Tracing**  
**Supported Rules:**  
- **Necessity of `build_floor_slabs`:** The trajectory demonstrates that `floor_slabs` (the required output) is absent when `publish` is attempted. Since `trace_rooms` (step 2) produces `room_boundaries` but no floor slab data, the missing step is explicitly invoking `build_floor_slabs` after room boundaries are defined. This aligns with the tool’s purpose to "Build the room floor slabs" and is critical for fulfilling the work order’s target.  

**Applicability:**  
- **Required when:** `trace_rooms` is used to define room boundaries but `floor_slabs` is not yet generated.  
- **Precedence:** Must occur after `extrude_walls` (to ensure wall solids exist) and `trace_rooms` (to align floor slabs with room boundaries).  

**Unresolved Cases:**  
- **Alternative dependency paths:** Could `floor_slabs` be derived from other outputs (e.g., `wall_solids` or `metric_mosaic`)? The evidence rules this out, as `floor_slabs` is only produced by `build_floor_slabs`, and the trajectory’s failure confirms its absence.  
- **Tool ordering ambiguity:** Could `build_floor_slabs` be interleaved with `resolve_door_positions`? The trajectory’s rejection suggests that `floor_slabs` must be present for `publish` to succeed, regardless of door positioning.  

**Citation:**  
- **Trajectory R15 (FP04):** Step 4’s `publish` rejection confirms `floor_slabs` was missing. Step 2’s `trace_rooms` output (`room_boundaries`) indicates the prerequisite for floor slab construction was met but not acted upon.  

**Note:** This skill does not establish an "always" rule but identifies a critical missing step in the workflow for this instance.
</trajectory_skill>

<trajectory_skill id="R16">


### Skill: Constructing a Complete Floor-Plan Model  
**Supported Rules**:  
1. **Sequential Dependencies**:  
   - `build_floor_slabs` must precede `extrude_walls` and `cut_openings` to ensure floor slabs and wall solids are available for subsequent operations.  
   - `resolve_door_positions` requires `wall_solids` (produced by `extrude_walls`) to locate openings accurately.  
   - `cut_openings` depends on `wall_solids` and `door_positions` to generate `walls_with_openings`.  
   - `publish` requires all artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`, etc.) from the starting stock and intermediate steps.  

2. **Inventory Validation**:  
   - The starting stock includes `assembled_plan`, `metric_mosaic`, `room_boundaries`, and `split_axes`, which are prerequisites for calibrating and resolving spatial relationships.  
   - `wall_network` and `wall_axes` (from starting stock) enable wall extrusion and door positioning.  

**Untested Possibilities**:  
- Alternative sequences (e.g., resolving door positions before extruding walls) may or may not work. This trajectory validates one valid path but does not rule out others.  
- The role of `calibrate_east_sheet`/`calibrate_west_sheet` in aligning fragments is untested here, as `assembled_plan` was already in the starting stock.  

**Ruled-Out Cases**:  
- Repeating completed operations (e.g., re-extruding walls after `wall_solids` is already present) would void the candidate, as observed in the trajectory’s strict adherence to irreversible steps.  
- Missing inputs (e.g., attempting `cut_openings` without `door_positions`) would fail, but this case does not test such scenarios.  

**Observations**:  
- Trajectory **R16** successfully completes the work order by following the sequence:  
  `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
- All intermediate outputs are retained in `available_outputs`, confirming no redundant or conflicting steps.  

**Limitations**:  
- This example does not establish universal rules (e.g., whether `stitch_sheets` is always required).  
- Alternative explanations (e.g., using `calibrate_mosaic` instead of `assembled_plan`) remain untested.  

**Applicability**:  
Valid for cases where starting stock includes `assembled_plan`, `room_boundaries`, and `wall_network`, and where door openings are resolved via `resolve_door_positions` after wall extrusion.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Cutting Openings Requires Extruded Walls**

**Supported Rules:**  
1. **Extrude Walls First:** The `extrude_walls` tool must complete successfully before `cut_openings` can be applied. This is evidenced by the trajectory's step 5 producing `wall_solids`, which is a prerequisite for scheduling openings.  
2. **Missing Critical Step:** The trajectory failed to invoke `cut_openings`, resulting in the absence of `walls_with_openings` in the final inventory. This directly caused the publication rejection.  

**Applicability:**  
- **Required for Success:** To achieve the target output `walls_with_openings`, `cut_openings` must be executed after `extrude_walls`.  
- **Order Dependency:** Tools like `trace_rooms` or `build_floor_slabs` (steps 6 and 7) can be reordered independently but do not replace the necessity of `cut_openings`.  

**Unresolved Cases:**  
- **Alternative Path:** Could `resolve_door_positions` or `stitch_sheets` indirectly enable `cut_openings`? The evidence rules this out, as `cut_openings` requires explicit scheduling of openings, not just calibration or room tracing.  
- **Tool Availability:** The `cut_openings` tool was not used in the trajectory, but its absence is not a system limitation—it is a procedural oversight.  

**Citation:**  
- Trajectory `R17` confirms `wall_solids` (step 5) exists but lacks `walls_with_openings` (required output). The `cut_openings` tool is unused, and publication failed due to missing artifacts.  

**Conclusion:**  
The trajectory demonstrates that `cut_openings` is a mandatory step after `extrude_walls`. This rule applies to all instances requiring scheduled openings but does not preclude alternative workflows if `cut_openings` is bypassed (e.g., via manual adjustments).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Completing a Floor-Plan Model  
**Supported Rules:**  
1. **Sequential Dependencies:**  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `trace_rooms` are foundational steps for wall network and room boundaries.  
   - `cut_openings` and `resolve_door_positions` are prerequisites for `walls_with_openings`, which is critical for the `complete_model` deliverable.  
   - `build_floor_slabs` must be executed after `trace_rooms` to finalize floor structures.  

2. **Inventory Validation:**  
   - The `complete_model` requires `walls_with_openings` (missing in R18) and `floor_slabs` (unattempted in R18).  
   - `metric_mosaic` and `assembled_plan` (from starting_stock) are sufficient for calibration but insufficient alone.  

**Observations Established:**  
- In **trajectory R18**, the failure to execute `cut_openings`, `resolve_door_positions`, and `build_floor_slabs` directly caused the `publish` rejection.  
- The sequence up to `trace_rooms` (steps 1–5) produced valid intermediate outputs (`wall_network`, `room_boundaries`), but omitted critical steps for door openings and floors.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `walls_with_openings` be generated without `resolve_door_positions` (e.g., via alternative tools)?  
- **Ruled Out:** The absence of `walls_with_openings` and `floor_slabs` in the final inventory definitively invalidates the `complete_model` deliverable.  

**Alternative Explanations:**  
- The `metric_mosaic` (from starting_stock) might have been intended for calibration, but its presence does not substitute for door-opening or floor-slabs processing.  
- The `assembled_plan` (from starting_stock) may have been sufficient for wall footprints, but `build_wall_footprints` was explicitly executed, indicating a need for explicit wall construction.  

**Citation:** Trajectory R18 (steps 1–6) demonstrates that omitting door-opening and floor-slabs steps leads to rejection, while foundational steps (split_intersections, weld_endpoints, etc.) are valid but incomplete.
</trajectory_skill>

<trajectory_skill id="R19">


### Skill: Sequential Processing for Wall Openings  
**Supported Rule**: If the starting inventory includes `wall_network` and `wall_axes`, then `extrude_walls` must precede `resolve_door_positions`, which must precede `cut_openings` to produce `walls_with_openings`.  

**Applicability**: Valid when the starting stock contains `assembled_plan`, `metric_mosaic`, `room_boundaries`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network`.  

**Observations**:  
- Trajectory R19 successfully produced `walls_with_openings` by following this sequence, confirming the necessity of `extrude_walls` (step 2) and `resolve_door_positions` (step 3) as prerequisites for `cut_openings` (step 4).  
- The inventory after step 2 included `wall_solids`, which is required for `cut_openings`.  

**Unresolved Cases**:  
- If `wall_network` or `wall_axes` were missing from the starting stock, alternative steps (e.g., `extract_wall_axes` or `weld_endpoints`) might be needed, but this is untested.  
- The order of `build_wall_footprints` (step 1) and `extrude_walls` (step 2) is not critical to the final outcome, as both were included in the starting stock.  

**Citation**: Trajectory R19 (steps 2–4) validates the dependency chain between `extrude_walls`, `resolve_door_positions`, and `cut_openings`.
</trajectory_skill>

<trajectory_skill id="R20">


### Skill: Sequential Processing for Wall Openings  
**Supported Rule**: To produce `walls_with_openings`, the operations `extrude_walls` (to generate `wall_solids`) and `resolve_door_positions` (to derive `door_positions`) must precede `cut_openings`. This sequence ensures wall solids and opening coordinates are available for the cutting operation.  
**Applicability**: Valid for cases where door positions are determined via `resolve_door_positions` and walls require extrusion into solids.  
**Unresolved Case**: If door positions could be resolved independently of wall extrusion (e.g., from pre-existing data), this sequence might not be required. However, the evidence from trajectory R20 rules out such an alternative in this instance.  
**Citation**: Trajectory R20 shows `extrude_walls` → `resolve_door_positions` → `cut_openings` successfully produces `walls_with_openings`. Alternative orders (e.g., resolving doors first) were not tested here.
</trajectory_skill>