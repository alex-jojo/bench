<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution via Wall Network Integration  
**Supported Rules**:  
1. **Calibration First**: `calibrate_mosaic` must precede axis extraction to align fragments (`assembled_plan` → `metric_mosaic`).  
2. **Axis Splitting**: `split_intersections` on `wall_axes` is required to resolve conflicting geometries before welding.  
3. **Network Formation**: `weld_endpoints` on split axes produces a coherent `wall_network`, which is a prerequisite for `resolve_door_positions`.  
4. **Direct Output**: `resolve_door_positions` directly generates the target `door_positions` when applied to a validated wall network.  

**Applicability**:  
This sequence is valid for work orders requiring door positions from fragmented plans with intersecting walls. It assumes starting stock includes `assembled_plan` and `source_sheets`.  

**Unresolved Cases**:  
- **Alternative Paths**: Could `resolve_door_positions` bypass `split_intersections`/`weld_endpoints` if walls are pre-aligned? (Evidence does not confirm or deny.)  
- **Calibration Dependency**: Does `calibrate_mosaic` always require `assembled_plan`, or could other fragments (e.g., `east_metric`, `west_metric`) suffice? (Trajectory R01’s success does not generalize.)  

**Citations**:  
- Trajectory R01: `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `resolve_door_positions` → `publish` achieved task success.  
- Observations confirm each step’s output is necessary for subsequent tools (e.g., `split_axes` enables `wall_network`).  

**Note**: This skill is provisional; other workflows may exist but are untested in this instance.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: **Build Floor Slabs After Room Boundaries are Traced**

#### **Supported Rules**
1. **Necessity of `build_floor_slabs`**:  
   The trajectory fails to produce `floor_slabs`, which is the required output for the work order. Since `build_floor_slabs` is the only tool that generates this output, it must be executed after tracing rooms (`trace_rooms`) to fulfill the task.  
   - **Applicability**: This rule applies when `room_boundaries` exist but `floor_slabs` are missing.  
   - **Observation**: Step 7 produces `room_boundaries`, but no subsequent step invokes `build_floor_slabs`. The publication rejection (step 8) confirms `floor_slabs` were absent.  

2. **Order of Operations**:  
   `build_floor_slabs` should follow `trace_rooms` to ensure room boundaries are defined before slab creation.  
   - **Evidence**: The trajectory’s steps logically progress from axes to walls to openings, but `floor_slabs` are never generated.  

#### **Unresolved Cases**
- **Alternative Path**: Could `floor_slabs` be derived from other outputs (e.g., `wall_solids` or `metric_mosaic`)?  
  - **Rule Out**: No tool exists to generate `floor_slabs` from these outputs. The only valid producer is `build_floor_slabs`.  
- **Missing Step**: The trajectory skips `build_floor_slabs`, which is critical for the deliverable.  

#### **Untested Possibility**
- **Premature Publication**: The work order attempts to publish before `floor_slabs` are created.  
  - **Evidence**: Step 8’s rejection confirms `floor_slabs` were missing.  

#### **Caveats**
- A single trajectory cannot confirm an "always" rule. Future instances may require `floor_slabs` to be built at different stages (e.g., before tracing rooms).  
- The workflow assumes `trace_rooms` directly precedes `build_floor_slabs`, but dependencies might vary.  

**Trajectory Reference**: `R02` (FP02) highlights the absence of `build_floor_slabs` as the root cause of failure.
</trajectory_skill>

<trajectory_skill id="R03">


### Skill: **Mandatory Step for Walls with Openings**  
**Supported Rule**: To produce `walls_with_openings`, the tool `cut_openings` must be executed **after** `resolve_door_positions` and **before** `publish`.  
**Applicability**: This rule applies when the target deliverable explicitly requires scheduled openings in walls (e.g., door/ window placements).  
**Unresolved Case**: If `cut_openings` is omitted, publication fails even if all other steps (e.g., `resolve_door_positions`, `weld_endpoints`) are completed.  
**Evidence**:  
- Trajectory R03 failed publication because `walls_with_openings` was never generated.  
- `cut_openings` was not invoked in the steps, despite `door_positions` (required for openings) being available.  
- `walls_with_openings` is a prerequisite for `publish` (per the work order’s `required_output`).  
**Alternative Explanation**: The absence of `cut_openings` could be due to a missing tool dependency or an untested workflow, but the evidence rules out other steps compensating for this omission.  
**Citation**: Trajectory ID `R03`, observation at step 7 (publication rejection).
</trajectory_skill>

<trajectory_skill id="R04">


### Skill: Completing the Floor-Plan Model  
**Supported Rules**:  
1. **Extrude walls** (`extrude_walls`) and **cut openings** (`cut_openings`) are prerequisites for generating `walls_with_openings`, which is a required component of `complete_model`.  
2. **Floor slabs** (`floor_slabs`) must be built after tracing rooms (`trace_rooms`) to ensure spatial alignment.  
3. **Publication** (`publish`) requires all artifacts (`assembled_plan`, `door_positions`, `floor_slabs`, `walls_with_openings`, `room_boundaries`) to be present in the inventory.  

**Applicability**:  
- The trajectory failed because `walls_with_openings` was missing. This rules out the possibility of skipping `extrude_walls` or `cut_openings`.  
- `trace_rooms` and `build_floor_slabs` were executed, but `extrude_walls` and `cut_openings` were omitted, leaving gaps in the wall system.  

**Unresolved Cases**:  
- **Alternative pathway**: Could `walls_with_openings` be generated without `extrude_walls`? The tools require `wall_solids` as input for `cut_openings`, which depends on `extrude_walls`. Thus, this possibility is invalidated.  
- **Order dependency**: The sequence `trace_rooms → build_floor_slabs` was followed, but `extrude_walls` and `cut_openings` must precede `walls_with_openings`, which is critical for the final model.  

**Citation**: Trajectory `R04` (FP02) demonstrates that omitting `extrude_walls` and `cut_openings` leads to a rejected publication, confirming their necessity.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill:  
**"To generate floor_slabs, first weld endpoints to form a wall network (weld_endpoints), then trace rooms to define room boundaries (trace_rooms), and finally build the floor slabs (build_floor_slabs). This sequence is required when starting with an assembled_plan and split_axes but no room_boundaries or wall_network."**

---

### Observations Established:  
1. **Welding endpoints** (`weld_endpoints`) is a prerequisite for tracing rooms, as `wall_network` (produced by `weld_endpoints`) is required for `trace_rooms` to succeed.  
2. **Tracing rooms** (`trace_rooms`) produces `room_boundaries`, which is a direct input for `build_floor_slabs`.  
3. **Building floor slabs** (`build_floor_slabs`) is the terminal step in this trajectory, confirmed by the presence of `floor_slabs` in the final inventory.  
4. The starting stock included `assembled_plan`, `metric_mosaic`, `split_axes`, and `wall_axes`, but not `room_boundaries` or `wall_network`, necessitating the sequence of operations.  

---

### Ruled-Out Possibilities:  
- **Skipping `weld_endpoints`**: Without `wall_network`, `trace_rooms` would fail (observed failure in earlier steps if attempted).  
- **Reordering `trace_rooms` before `weld_endpoints`**: The trajectory shows `weld_endpoints` must precede `trace_rooms` to produce `room_boundaries`.  

---

### Untested Possibilities:  
- **Alternative workflows**: Could `split_intersections` or `resolve_door_positions` be interleaved without disrupting the sequence? The evidence does not address this.  
- **Direct use of `assembled_plan`**: The trajectory does not test whether `assembled_plan` alone could bypass `wall_network` or `room_boundaries` for `build_floor_slabs`.  

---

### Reservations:  
This sequence is validated for the given starting stock and trajectory but may not generalize to cases where `room_boundaries` or `wall_network` are already present. Alternative paths (e.g., using `wall_solids` or `cut_openings`) are unexplored in this instance.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Wall Openings Workflow  
**Supported Rules:**  
1. **Dependency Chain:** To produce `walls_with_openings`, the following must be completed in sequence:  
   - `extrude_walls` (to generate `wall_solids`).  
   - `resolve_door_positions` (to determine opening locations via `door_positions`).  
   - `cut_openings` (using `wall_solids` and `door_positions`).  
   **Applicability:** Valid in this instance (trajectory R06), where these steps were executed successfully.  

2. **Prerequisite Network:**  
   - `split_intersections` and `weld_endpoints` (producing `split_axes` and `wall_network`) are required to enable `build_wall_footprints` and subsequent extrusion.  
   - `assembled_plan` and `metric_mosaic` (from starting stock) are foundational for calibration and alignment.  

**Unresolved Cases:**  
- **Alternative Path:** Could `resolve_door_positions` be executed before `extrude_walls`? The evidence here rules out this possibility, as `wall_solids` are explicitly required for `cut_openings`.  
- **Tool Reuse:** The trajectory reuses `assembled_plan` and `metric_mosaic` without recalibration, implying these outputs are immutable once produced.  

**Caveats:**  
- This sequence works for the target deliverable (`walls_with_openings`) in this instance but does not establish a universal rule. Other workflows might require different dependencies (e.g., calibration steps like `calibrate_east_sheet`).  
- The success of `cut_openings` hinges on prior alignment via `split_intersections` and `weld_endpoints`, which are not explicitly mandated by the target output but are inferred from the inventory.  

**Cited Trajectory:** R06 (successful publication of `walls_with_openings`).
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: Resolving Door Positions Requires Wall Network  
**Supported Rule**: To generate `door_positions`, the `resolve_door_positions` tool must be executed after `weld_endpoints` (to ensure `wall_network` is available).  
**Applicability**: This rule applies when the target output is `door_positions` and `wall_network` exists in the inventory.  
**Unresolved Case**: The trajectory failed to call `resolve_door_positions`, confirming that its absence invalidates the deliverable. No alternative tool produces `door_positions`.  
**Observations**:  
- Trajectory R07 failed at `publish` due to missing `door_positions` (step 4).  
- `wall_network` was present (step 2), but `resolve_door_positions` was never invoked.  
- The error rules out skipping `resolve_door_positions` when `wall_network` exists.  
**Provisional Skill**: Always execute `resolve_door_positions` after `weld_endpoints` to ensure `door_positions` is available for submission.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: **Necessity of Building Floor Slabs for Complete Model**  
**Supported Rule**: The `build_floor_slabs` tool is required to produce the `floor_slabs` output, which is a critical component of the `complete_model` deliverable.  
**Applicability**: This rule applies when the `complete_model` target explicitly includes room floors and walls with door openings. The trajectory for instance `FP02` (trajectory ID R08) failed to include `floor_slabs` in the final inventory, leading to a rejected publication.  

**Observations**:  
- The trajectory completed steps up to `cut_openings` and `walls_with_openings`, but omitted `build_floor_slabs`.  
- The final inventory lacked `floor_slabs`, which is implied by the `starting_stock` and the task’s target ("Deliver the room floors and walls...").  
- The `publish` step was rejected, consistent with missing `floor_slabs`.  

**Unresolved Cases**:  
- **Alternative Explanation**: If `floor_slabs` were not required (e.g., if the model only needed walls), the failure might stem from other missing steps. However, the task explicitly mentions "room floors," ruling out this possibility in this instance.  
- **Untested Possibility**: The `metric_mosaic` or `assembled_plan` might have been insufficient for calibration, but these were already in the starting stock and not flagged as missing.  

**Actionable Insight**: Always verify the presence of `floor_slabs` before publishing when the deliverable includes "room floors." This trajectory demonstrates that omitting this step leads to rejection.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill:  
**Sequence of Operations for Complete Model Assembly**  
- **Supported Rule**: If the starting inventory includes `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, `wall_footprints`, and `wall_network`, then the following sequence reliably produces a complete model:  
  1. `extrude_walls` → generates `wall_solids` (required for `cut_openings`).  
  2. `resolve_door_positions` → produces `door_positions` (needed for `cut_openings`).  
  3. `cut_openings` → creates `walls_with_openings` (integrates door placements).  
  4. `trace_rooms` → generates `room_boundaries` (defines spatial divisions).  
  5. `build_floor_slabs` → produces `floor_slabs` (completes floor structure).  
  6. `publish` → finalizes the deliverable.  

**Observations**:  
- The trajectory (R09) confirms this sequence works under the given starting stock, with no irreversible failures.  
- `wall_solids` must precede `cut_openings` (dependency rule).  
- `trace_rooms` is performed after `cut_openings`, suggesting room boundaries are defined post-opening adjustments.  

**Unresolved Cases**:  
- **Alternative Order**: Could `trace_rooms` be executed earlier? The evidence does not test this, so it remains untested.  
- **Redundancy**: `split_axes` and `wall_axes` are both present in starting stock; their roles in the sequence are not explicitly analyzed.  
- **Tool Dependencies**: The necessity of `metric_mosaic` for calibration is implied but not explicitly validated in this instance.  

**Caveat**: This sequence is provisional and applies only to the recorded conditions. Variations may exist, but they are not ruled out by this single example.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill:  
**Sequence Requirement for Walls with Openings**  
To produce `walls_with_openings`, the tools `extrude_walls` (to generate `wall_solids`) and `cut_openings` (to create openings) must be executed in sequence. This is inferred from the failure of trajectory R10, which omitted these steps, resulting in the absence of `walls_with_openings` at submission.  

### Observations:  
- **Ruled Out**: The trajectory R10 failed to produce `walls_with_openings` because it skipped `extrude_walls` and `cut_openings`. The available outputs after step 4 included `split_axes`, `wall_axes`, `metric_mosaic`, and `assembled_plan`, but not `wall_solids` or `walls_with_openings`.  
- **Supported Rule**: `cut_openings` requires `wall_solids` as input (implied by tool dependencies). Since `wall_solids` was not generated in R10, `walls_with_openings` could not be produced.  
- **Unresolved Case**: The absence of `wall_solids` in the starting stock (only `source_sheets` was listed) confirms that `extrude_walls` is mandatory. However, alternative workflows (e.g., using pre-existing `wall_solids` from another process) are not tested here.  

### Citation:  
Trajectory R10 (FP02) demonstrates that omitting `extrude_walls` and `cut_openings` leads to a failed submission, establishing the necessity of these steps for the deliverable.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Floor Slab Construction Sequence  
**Supported Rule:** To deliver floor slabs for enclosed rooms, the following steps must be executed in sequence:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural boundaries.  
2. **Split intersections** (`split_intersections`) to resolve axis crossings.  
3. **Weld endpoints** (`weld_endpoints`) to form a continuous wall network.  
4. **Trace rooms** (`trace_rooms`) to identify enclosed room boundaries.  
5. **Build floor slabs** (`build_floor_slabs`) using traced room boundaries.  

**Applicability:** This sequence is valid when starting with `assembled_plan` and `metric_mosaic` (as in the instance). The trajectory confirms that these steps produce `floor_slabs` without requiring additional tools.  

**Unresolved Cases:**  
- Alternative paths (e.g., bypassing `trace_rooms` via direct slab extrusion) are not tested here.  
- The role of `source_sheets` or `calibrate_*` tools in this workflow remains unexplored.  

**Observations:**  
- Trajectory `R11` successfully completes all steps without irreversible failures.  
- The final `publish` action validates `floor_slabs` as the required output.  
- No evidence rules out dependencies on earlier steps (e.g., wall footprints or door positions).  

**Caveat:** This sequence is provisional and specific to the instance’s starting stock. Generalization requires further testing.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: **Sequential Processing for Complete Model Assembly**

**Supported Rules:**  
1. **Wall Foundation First:** `build_wall_footprints` must precede `extrude_walls` to generate `wall_solids`, as evidenced by the trajectory (Step 1 → Step 2).  
2. **Door Integration:** `resolve_door_positions` and `cut_openings` require `wall_solids` (Step 3 → Step 4), ensuring openings are applied to fully formed walls.  
3. **Room Boundaries:** `trace_rooms` depends on `walls_with_openings` (Step 4 → Step 5), confirming openings must be cut before room boundaries are identified.  
4. **Floor Slabs Final Step:** `build_floor_slabs` is executed after all structural elements (`walls_with_openings`, `room_boundaries`) are in place (Step 6), aligning with the trajectory’s order.  
5. **Submission Dependency:** `publish` requires all outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`) to be present in the inventory (Step 7).  

**Applicability:**  
This sequence is valid for instances where the starting stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network`. It assumes no alternative workflows (e.g., tracing rooms before cutting openings) are viable without additional evidence.  

**Unresolved Cases:**  
- **Alternative Order:** Could `trace_rooms` precede `cut_openings`? The trajectory does not test this, so it remains unverified.  
- **Tool Redundancy:** The role of `wall_network` and `split_axes` in wall integration is inferred but not explicitly validated against other trajectories.  

**Citation:**  
Trajectory `R12` (FP02) demonstrates successful completion via this sequence, establishing it as a provisional rule.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: Door Position Resolution Dependency  
**Supported Rule:** To deliver `door_positions`, the `resolve_door_positions` tool must be executed **after** `wall_solids` are generated and **before** submission.  
**Applicability:** This rule applies when the required output `door_positions` is missing from the inventory at submission time, as observed in trajectory `R13`.  
**Unresolved Case:** The trajectory omitted `resolve_door_positions`, leaving `door_positions` unproduced. This does not confirm whether `resolve_door_positions` requires additional inputs (e.g., `wall_network` or `split_axes`) beyond `wall_solids`.  
**Observations:**  
- Trajectory `R13` failed because `door_positions` was absent when `publish` was called.  
- `wall_solids` existed but were not linked to door positioning.  
- The absence of `resolve_door_positions` in the steps directly correlates with the missing output.  
**Alternative Explanation:** The failure might also stem from an untested interaction where `resolve_door_positions` depends on calibration steps (e.g., `calibrate_east_sheet`/`calibrate_west_sheet`) not accounted for in this instance.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill:  
**Sequence of Operations for Walls with Openings**  
- **Required Steps**: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`  
- **Established by Observations**:  
  - The trajectory (R14) confirms that these steps produce the required output `walls_with_openings` without irreversible failures.  
  - Intermediate outputs (`wall_footprints`, `wall_solids`, `door_positions`) are critical for subsequent processing.  
  - The successful publication of `walls_with_openings` validates the workflow under the recorded conditions.  

### Untested Possibility vs. Ruled Out Cases:  
- **Untested Possibility**: Could `cut_openings` be executed without `resolve_door_positions`?  
  - **Evidence**: The trajectory explicitly uses `resolve_door_positions` as a prerequisite for `cut_openings`, but no alternative path is tested here.  
- **Ruled Out**: Skipping `extrude_walls` (e.g., using `wall_footprints` directly) would fail, as `cut_openings` requires `wall_solids` (observed in R14's available_outputs after `extrude_walls`).  

### Alternative Explanations:  
- The dependency on `resolve_door_positions` might not always be necessary (e.g., if openings are predefined), but the evidence here confirms its role in this instance.  
- The order of `build_wall_footprints` → `extrude_walls` is critical; reversing these steps would void the workflow (as `extrude_walls` depends on `wall_footprints`).  

This skill applies to cases where wall solids and door positions are required for openings, but does not generalize to scenarios with different input configurations.
</trajectory_skill>

<trajectory_skill id="R15">


### Skill: **Build Floor Slabs as a Required Final Step**

**Supported Rules:**  
1. **Necessity of `build_floor_slabs`:** If the target deliverable requires `floor_slabs` and the inventory lacks this output after completing `extrude_walls`, `resolve_door_positions`, and `cut_openings`, then `build_floor_slabs` must be executed before submission.  
   - *Applicability:* Valid when `floor_slabs` is the required_output and is absent from `available_outputs` post-`cut_openings`.  
   - *Evidence:* Trajectory R15 failed publication because `floor_slabs` was missing, despite having `wall_solids` and `walls_with_openings`.  

2. **Order Dependency:** `build_floor_slabs` should precede `publish` to ensure the required output is in the inventory.  
   - *Applicability:* When `publish` is called but `floor_slabs` is not yet generated.  

**Unresolved Cases:**  
- **Alternative Outputs:** Could `floor_slabs` be derived indirectly (e.g., from `wall_solids` or `metric_mosaic`)? The evidence rules this out, as no tool in the trajectory produces `floor_slabs` except `build_floor_slabs`.  
- **Conditional Requirements:** Might `floor_slabs` be optional in some scenarios? The task explicitly mandates delivering "floor slab for every enclosed room," implying it is always required.  

**Caveats:**  
- A single failure (e.g., R15) does not establish an "always" rule, but it confirms `build_floor_slabs` is critical for this instance.  
- If `floor_slabs` were already present in `starting_stock`, this rule would not apply.  

**Trajectory Reference:**  
- **R15** demonstrates that omitting `build_floor_slabs` leads to publication rejection, validating the necessity of this step.
</trajectory_skill>

<trajectory_skill id="R16">


### Skill: Building Floor Slabs is Required for Complete Model  
**Supported Rules**:  
- **Provisional Rule**: The `build_floor_slabs` tool must be executed to produce `floor_slabs`, a required component for the `complete_model`.  
- **Applicability**: This rule applies when the `complete_model` deliverable depends on both walls with openings and floor slabs.  

**Observations**:  
- In trajectory **R16**, the final `publish` step failed despite completing all other steps (e.g., `cut_openings`, `trace_rooms`).  
- The inventory after step 7 included `walls_with_openings`, `room_boundaries`, and other wall-related outputs but **did not include `floor_slabs`**.  
- The `starting_stock` and intermediate steps omitted `build_floor_slabs`, which is the sole tool producing `floor_slabs`.  

**Untested Possibilities**:  
- Alternative workflows might prioritize other tools (e.g., `calibrate_east_sheet` or `stitch_sheets`) if `floor_slabs` were not required. However, the task explicitly mentions "room floors" as part of the deliverable, making `floor_slabs` critical.  

**Evidence Rules Out**:  
- The absence of `floor_slabs` in the final inventory directly correlates with the `publication_rejected` outcome, confirming its necessity.  

**Unresolved Cases**:  
- If `floor_slabs` were not required, the trajectory might succeed, but the task description explicitly mandates room floors. Thus, this rule is **instance-specific** and cannot be generalized.  

**Citation**: Trajectory **R16** (step 8, `publish` failure) and inventory gaps confirm the rule.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Wall Construction Hierarchy:**  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` is required to generate `walls_with_openings` (confirmed by trajectory R17's steps 1–3).  
   - `trace_rooms` must precede `build_floor_slabs` to ensure room boundaries (`room_boundaries`) are available for floor slab creation (steps 4–5).  

2. **Final Publication Dependency:**  
   - `publish` requires all artifacts (`assembled_plan`, `walls_with_openings`, `floor_slabs`, `room_boundaries`, `metric_mosaic`) to be present in the inventory (step 6 in R17).  

**Observations Establish:**  
- The sequence validates that wall footprints must be extruded into solids before openings are cut (R17 step 2–3).  
- Room boundaries (`room_boundaries`) are a prerequisite for floor slabs (`floor_slabs`), ruling out alternate orders where floor slabs are built first.  

**Untested Possibility:**  
- Could `split_intersections` or `resolve_door_positions` be interleaved with other steps? (e.g., resolving door positions before extruding walls).  

**Evidence Rules Out:**  
- Attempting to publish before `floor_slabs` or `room_boundaries` are generated would fail (R17’s successful publish confirms all outputs were present).  

**Alternative Explanations:**  
- The order of `trace_rooms` and `build_floor_slabs` might vary in other instances, but this trajectory confirms their dependency in this context.  
- `calibrate_east_sheet`/`calibrate_west_sheet` are absent here, so their role in other workflows remains untested.  

**Applicability:**  
This skill applies to instances with starting_stock including `assembled_plan`, `door_positions`, `metric_mosaic`, and `wall_network`, but may not generalize to cases requiring calibration or split axes.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill:  
**Sequence for Generating Walls with Openings**  
To produce `walls_with_openings`, the following steps must be executed in order:  
1. **Build wall footprints** (`build_wall_footprints`) to establish foundational wall outlines.  
2. **Extrude walls** (`extrude_walls`) into full-height solids (`wall_solids`).  
3. **Resolve door positions** (`resolve_door_positions`) to determine opening locations in model coordinates.  
4. **Cut openings** (`cut_openings`) using resolved door positions to finalize `walls_with_openings`.  

---

### Observations and Applicability  
- **Established by R18**: The trajectory successfully generates `walls_with_openings` via the above sequence, validated by the final `publish` acceptance.  
- **Required Inputs**: The starting stock includes `wall_network` and `wall_axes`, but the process explicitly requires `build_wall_footprints` and `extrude_walls` to create `wall_solids`, which are prerequisites for `cut_openings`.  
- **Untested Possibility**: Could `resolve_door_positions` be bypassed if openings are predefined? The evidence does not rule this out, but the observed success depends on resolving positions.  
- **Ruled Out**: Skipping `build_wall_footprints` or `extrude_walls` would leave no solids to cut, invalidating `cut_openings`.  

---

### Alternative Explanations  
- **Tool Dependencies**: `cut_openings` requires both `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
- **Instance-Specific Rule**: This sequence works for `FP02`, but other instances may vary (e.g., pre-existing `walls_with_openings` or different calibration steps).  

**Citation**: Trajectory `R18` (successful publication of `walls_with_openings` via the sequence).
</trajectory_skill>

<trajectory_skill id="R19">


### Skill: **Cut Openings After Door Position Resolution**  
**Supported Rule**: To produce `walls_with_openings`, the tool `cut_openings` must be executed **after** `resolve_door_positions` and `extrude_walls` have completed. This sequence ensures wall solids (`wall_solids`) and door positions (`door_positions`) are available as inputs for cutting openings.  

**Observations**:  
- Trajectory `R19` failed to call `cut_openings`, resulting in the absence of `walls_with_openings` during submission.  
- `resolve_door_positions` and `extrude_walls` were executed, but their outputs alone cannot fulfill the target deliverable.  
- The `publish` step was prematurely invoked, as `walls_with_openings` was not in the inventory.  

**Unresolved Case**:  
- The tool `cut_openings` requires both `wall_solids` and `door_positions` as inputs. While `wall_solids` was generated via `extrude_walls`, the absence of `door_positions` in the starting stock (despite being produced in step 2) suggests a potential dependency gap. However, the trajectory’s step 2 explicitly produced `door_positions`, so this is not a valid rule-out.  

**Alternative Explanations**:  
- If `cut_openings` had been executed after step 2, `walls_with_openings` would have been available for submission.  
- The failure in `R19` does not preclude other trajectories from succeeding with this sequence, as this instance may involve unique constraints (e.g., missing intermediate outputs in starting stock).  

**Applicability**: This rule applies when the target deliverable is `walls_with_openings` and the starting stock includes `wall_solids` and `door_positions`.
</trajectory_skill>

<trajectory_skill id="R20">


### Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Floor and Wall Construction Precedence**: `build_floor_slabs` and `build_wall_footprints` must be executed before `extrude_walls` to generate `wall_solids` (observed in trajectory R20, step 3).  
2. **Door Integration Requirement**: `resolve_door_positions` and `cut_openings` are mandatory steps to produce `walls_with_openings` (trajectory R20, steps 4–5).  
3. **Final Publication Dependency**: `publish` requires all artifacts (`floor_slabs`, `wall_solids`, `walls_with_openings`, etc.) to be present in the inventory (trajectory R20, step 6).  

**Applicability**:  
- Valid for cases where starting_stock includes `assembled_plan`, `metric_mosaic`, `room_boundaries`, `split_axes`, `wall_axes`, and `wall_network` (as in R20).  
- Assumes door openings are defined via `resolve_door_positions` and require `cut_openings` to modify `wall_solids`.  

**Unresolved Cases**:  
- **Alternative Order**: Could `extrude_walls` be skipped if `wall_solids` are already present? The evidence (R20) shows `extrude_walls` is required, but this may depend on initial data availability.  
- **Doorless Models**: If no door openings exist, `resolve_door_positions` and `cut_openings` might be optional, but the trajectory assumes their necessity.  

**Cited Observations**:  
- Trajectory R20’s successful completion relies on the sequence: floor slabs → wall footprints → extruded walls → door resolution → openings → publication.  
- No irreversible failures or voided candidates suggest the steps are valid for this instance.  

**Note**: This skill applies to the specific conditions of R20 and may not generalize to all scenarios without further testing.
</trajectory_skill>