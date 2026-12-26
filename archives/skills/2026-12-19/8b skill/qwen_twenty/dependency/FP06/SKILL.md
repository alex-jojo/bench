<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution Dependency  
**Supported Rule**: To produce `door_positions`, the sequence `calibrate_mosaic → extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions` is required.  
**Observations**:  
- Trajectory R01 successfully generates `door_positions` only after completing all preceding steps (steps 1–5).  
- The `assembled_plan` (from starting_stock) and `metric_mosaic` (from `calibrate_mosaic`) are prerequisites for subsequent wall-related operations.  
- `split_intersections` and `weld_endpoints` are critical for forming a coherent `wall_network`, which is necessary for accurate door positioning.  

**Untested Possibility**:  
- Could `resolve_door_positions` be executed earlier without `split_intersections` or `weld_endpoints`? The evidence does not rule this out, but the observed trajectory explicitly requires these steps.  

**Alternative Explanations**:  
- The dependency might arise from the need to align wall axes and resolve geometric conflicts before locating openings.  
- Other trajectories might bypass some steps if starting_stock includes intermediate outputs (e.g., pre-split axes).  

**Applicability**: Valid only when `assembled_plan` and `source_sheets` are present.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill:  
**"To produce `floor_slabs`, the operation `trace_rooms` must be executed first to obtain `room_boundaries`."**  

---

### Observations & Applicability:  
1. **Established Path**:  
   - In trajectory `R02`, `trace_rooms` (step 5) generates `room_boundaries`, which is a required input for `build_floor_slabs` (step 6). The successful completion of `floor_slabs` depends on this sequence.  
   - The starting stock included `assembled_plan` and `metric_mosaic`, but `room_boundaries` was not present, necessitating `trace_rooms` to derive it.  

2. **Untested Possibility**:  
   - **Alternative**: Could `floor_slabs` be built without `room_boundaries` via another method (e.g., using `wall_network` or `wall_solids`)?  
   - **Evidence Rules Out**: This trajectory’s success relies explicitly on `room_boundaries` as a prerequisite for `build_floor_slabs`, and no other steps (e.g., `weld_endpoints`, `split_intersections`) directly enable slab creation.  

3. **Constraints**:  
   - **Single-Instance Limitation**: This rule applies to the context of `FP06` and the workflow in `R02`. Other instances may differ (e.g., if `room_boundaries` are precomputed or if slabs are derived from wall footprints).  
   - **Tool Dependency**: `build_floor_slabs` requires `room_boundaries` as per the tool’s design, per the provided `tools` definitions.  

---

### Resolved Cases:  
- **Confirmed**: `trace_rooms` → `room_boundaries` → `build_floor_slabs` is a valid sequence.  
- **Unresolved**: Whether `floor_slabs` can be generated without `room_boundaries` in alternative workflows (e.g., using `wall_solids` or `metric_mosaic` directly).  

This skill is actionable for future tasks in the same instance but must be applied cautiously, as it is derived from a single successful trajectory.
</trajectory_skill>

<trajectory_skill id="R03">


### Skill: **Mandatory Floor Slab Construction for Complete Model**  
**Supported Rule**: To satisfy the deliverable "complete_model," the `build_floor_slabs` tool must be executed **after** `extrude_walls` and **before** `publish`.  
**Applicability**: This rule applies when the target includes "room floors" (as in the work order title) and the starting_stock lacks `floor_slabs`.  

**Observations**:  
- The trajectory **R03** failed at `publish` despite completing wall-related steps (e.g., `wall_solids`, `walls_with_openings`).  
- The `floor_slabs` output was **never generated**, as `build_floor_slabs` was absent from the steps.  
- The required_output `complete_model` likely depends on both walls and floors, but the missing `floor_slabs` invalidated the deliverable.  

**Untested Possibility**:  
- Could `floor_slabs` be derived from other outputs (e.g., `source_sheets`)? The evidence rules this out, as `build_floor_slabs` is the only tool producing it.  

**Alternative Explanation**:  
- If the work order had omitted "room floors" from the target, `floor_slabs` might be unnecessary. However, the title explicitly includes "room floors," making this scenario unlikely.  

**Citation**: Trajectory `R03` (step 1–8) demonstrates the necessity of `build_floor_slabs` for a valid `complete_model`.
</trajectory_skill>

<trajectory_skill id="R04">


### Skill: **Provisional Rule for Walls with Openings**
**Supported Rule:**  
To produce `walls_with_openings`, the sequence `extrude_walls` → `cut_openings` (using `door_positions`) is required. This is inferred from the failure of trajectory R04, where `walls_with_openings` was absent at submission, despite `door_positions` being available. The missing `wall_solids` (a prerequisite for `cut_openings`) suggests `extrude_walls` was unexecuted.  

**Applicability:**  
This rule applies when `wall_footprints` (from starting_stock) are available, as they are necessary for `extrude_walls`. The sequence ensures wall solids are generated before openings are cut.  

**Unresolved Cases:**  
- If `wall_solids` were already present in starting_stock, `extrude_walls` could be skipped. However, the trajectory’s starting_stock explicitly lists `wall_footprints`, not `wall_solids`, implying `extrude_walls` is mandatory here.  
- The absence of `walls_with_openings` in R04’s final inventory confirms that `cut_openings` was not executed, even though `door_positions` existed.  

**Evidence:**  
- Trajectory R04’s `available_outputs` after step 3 included `door_positions` but not `walls_with_openings` or `wall_solids`.  
- The failed publication in step 4 validates that `walls_with_openings` was missing.  

**Alternative Explanations:**  
- If `cut_openings` required additional inputs (e.g., `wall_network`), its absence might have been a secondary failure. However, `wall_network` was present in starting_stock, so this is less likely.  
- The order of `resolve_door_positions` before `extrude_walls` is not strictly enforced here, but the trajectory’s success depends on the missing steps.  

**Citation:**  
Trajectory R04 (FP06) demonstrates that omitting `extrude_walls` and `cut_openings` prevents achieving the target output.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required. This chain transforms the initial `assembled_plan` and `metric_mosaic` into the final deliverable.  

**Observations**:  
- Trajectory R05 confirms this sequence works, as each step’s output (e.g., `wall_axes`, `split_axes`, `wall_network`, `wall_solids`, `door_positions`) is added to the inventory before `cut_openings` generates `walls_with_openings`.  
- The `publish` tool succeeds only after `walls_with_openings` is available, validating the dependency chain.  

**Untested Possibilities**:  
- Alternative orderings (e.g., skipping `split_intersections` or `weld_endpoints`) might still produce valid walls, but the evidence does not rule them out.  
- The necessity of `resolve_door_positions` before `cut_openings` is implied by the trajectory but not explicitly proven; other workflows might bypass it if door positions are pre-defined.  

**Applicability**: This rule applies when the starting stock includes `assembled_plan`, `metric_mosaic`, and `source_sheets`, and the target is `walls_with_openings`.  

**Caveats**: A single successful trajectory does not confirm this sequence is the only valid path. Other workflows might achieve the same result with fewer steps or different tools.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill: Resolving Door Positions Requires Explicit Tool Invocation  
**Supported Rule**: To generate `door_positions`, the `resolve_door_positions` tool must be executed. This step is critical for fulfilling the target output of "Deliver the scheduled door positions in model coordinates."  

**Observations**:  
- The trajectory failed to produce `door_positions`, as it was not included in the final `available_outputs` list.  
- The `resolve_door_positions` tool, which explicitly produces `door_positions`, was never invoked in the sequence of actions.  
- The publication step failed due to the absence of the required output, confirming that `door_positions` was not generated.  

**Untested Possibility**:  
- Could alternative tools (e.g., `cut_openings`, `extrude_walls`) indirectly infer door positions? The evidence rules this out, as no such dependency is established in the recorded steps.  

**Applicability**:  
- This rule applies to instances requiring `door_positions` as a deliverable. It does not preclude scenarios where other workflows might achieve the same outcome, but this trajectory demonstrates the necessity of `resolve_door_positions` in the given context.  

**Trajectory Reference**:  
- **ID**: R06 (FP06)  
- **Key Step**: Missing invocation of `resolve_door_positions` leading to publication rejection.  

**Preserved Alternative**:  
- If `door_positions` were derived from prior outputs (e.g., `walls_with_openings`), this would require explicit validation. However, the current evidence does not support such a pathway.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: **Floor Slabs Require Explicit Construction**
- **Supported Rule**: The deliverable `floor_slabs` can only be achieved by directly invoking `build_floor_slabs`. No intermediate tool (e.g., wall-related operations) produces this output.  
- **Applicability**: Valid when `floor_slabs` is the target output and `build_floor_slabs` is not already in the inventory.  
- **Unresolved Case**: The trajectory failed to call `build_floor_slabs`, leading to a rejected publication. This does not rule out the possibility that `floor_slabs` could be derived from other tools in different contexts (e.g., if `metric_mosaic` or `assembled_plan` implicitly contained floor data).  
- **Evidence**: Trajectory `R07` omitted `build_floor_slabs`, and the final inventory lacked `floor_slabs`, confirming the necessity of this tool for the task.  

**Citation**: Trajectory `R07` (step 4) failed due to missing `floor_slabs`, while `build_floor_slabs` was never executed.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill:  
**Rule:** To produce `walls_with_openings`, the sequence `extrude_walls` → `cut_openings` is required.  
**Applicability:** This rule applies when the target deliverable is `walls_with_openings` and the inventory lacks this output.  
**Unresolved Cases:** The trajectory failed at `trace_rooms`, but this may be unrelated to the missing `extrude_walls`/`cut_openings` steps. The failure to trace rooms could stem from other dependencies (e.g., missing `room_boundaries`).  

### Observations:  
- **Supported by Trajectory R08:**  
  - The trajectory completed steps up to `weld_endpoints`, producing `wall_network`, but did not execute `extrude_walls` or `cut_openings`.  
  - The required output `walls_with_openings` was absent from the final inventory.  
- **Eliminated Possibility:**  
  - The failure at `trace_rooms` (step 6) does not directly invalidate the need for `extrude_walls`/`cut_openings`, as the task failure occurred after missing critical steps for the deliverable.  
- **Alternative Explanations:**  
  - The `trace_rooms` step might have failed due to incomplete wall data (e.g., missing `wall_solids`), which could be resolved by first extruding walls.  
  - The absence of `walls_with_openings` confirms that `cut_openings` was not executed, but the reason for omitting it remains untested.  

### Citation:  
Trajectory ID: `R08` (failure at step 6). The inventory lacked `walls_with_openings`, and `extrude_walls`/`cut_openings` were not performed.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: **Necessity of `cut_openings` Before Publication**

#### **Established Observations**  
The trajectory for instance `R09` (FP06) failed to complete the work order due to a rejected publication. Key observations:  
1. **Missing Output**: The `walls_with_openings` artifact was absent from the inventory at the time of publication. This is critical because the `complete_model` deliverable explicitly requires scheduled door openings in walls.  
2. **Sequence of Actions**: The trajectory included `resolve_door_positions` (producing `door_positions`) but skipped `cut_openings` (which generates `walls_with_openings`). This step is explicitly required to apply door positions to wall solids.  
3. **Inventory State**: Before publication, the inventory contained `floor_slabs`, `room_boundaries`, `wall_network`, and other components, but not `walls_with_openings`.  

#### **Ruled-Out Possibilities**  
- **Unnecessary Steps**: The trajectory did not require redundant operations (e.g., recalibrating sheets or re-extruding walls) because all starting_stock and intermediate outputs were already present.  
- **Misordered Dependencies**: The absence of `walls_with_openings` definitively rules out the possibility that the publication could succeed without this artifact.  

#### **Untested Possibilities**  
- **Alternative Paths**: It is untested whether `walls_with_openings` could be generated through other means (e.g., combining `door_positions` with `wall_solids` without `cut_openings`). However, the tool `cut_openings` is explicitly designed for this purpose, and its absence in the trajectory suggests it is the correct dependency.  
- **Resource Constraints**: The failure might also relate to work units or calls, but the remaining resources (6 work units, 7 calls) were sufficient for the final step, ruling out resource exhaustion as the cause.  

#### **Applicability and Caution**  
This skill applies to workflows requiring door openings in walls:  
- **Rule**: `cut_openings` must be executed after `resolve_door_positions` to produce `walls_with_openings`, which is mandatory for `complete_model`.  
- **Exception**: If `walls_with_openings` is already present via alternative methods (e.g., pre-existing data), this step may be skipped. However, the evidence here confirms its necessity in the standard workflow.  

#### **Citation**  
Trajectory `R09` (FP06) demonstrates that omitting `cut_openings` leads to publication rejection, establishing the dependency.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Door Position Resolution Precedes Wall Openings:** `resolve_door_positions` must precede `cut_openings` to ensure openings are accurately placed in wall solids.  
2. **Room Boundaries Require Tracing:** `trace_rooms` must occur after `cut_openings` to define room boundaries using updated wall configurations.  
3. **Floor Slabs Depend on Room Boundaries:** `build_floor_slabs` requires `trace_rooms` to generate floors aligned with room boundaries.  
4. **Final Publication Depends on All Artifacts:** `publish` is valid only when `floor_slabs`, `walls_with_openings`, and `room_boundaries` are present.  

**Observations:**  
- Trajectory R10 successfully completes the workflow by ordering `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish`, with each step’s output enabling the next.  
- Starting_stock already includes `assembled_plan`, `metric_mosaic`, and `wall_network`, but missing components (e.g., `room_boundaries`, `floor_slabs`) are generated sequentially.  

**Unresolved Cases:**  
- **Alternative Order for `trace_rooms` and `build_floor_slabs`:** While this trajectory traces rooms before building floors, other workflows might prioritize floor slabs first. This possibility remains untested.  
- **Dependency on `metric_mosaic`:** The role of `metric_mosaic` in calibration is implied but not explicitly validated against other tools like `calibrate_east_sheet` or `calibrate_west_sheet`.  

**Applicability:**  
This sequence applies to instances where the starting_stock includes `assembled_plan`, `metric_mosaic`, and foundational wall data (e.g., `wall_solids`). It assumes door positions and room boundaries are critical for finalizing the model.  

**Caveats:**  
A single trajectory cannot confirm this sequence as universally mandatory. Variations in starting_stock or deliverable requirements may necessitate different orders.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill:  
**Sequence for Producing `walls_with_openings`**  
To generate `walls_with_openings`, the following steps must be executed in order:  
1. **Extrude walls** (`extrude_walls`) to produce `wall_solids`.  
2. **Resolve door positions** (`resolve_door_positions`) to determine opening locations.  
3. **Cut openings** (`cut_openings`) using `wall_solids` and `door_positions` as inputs.  

**Observations Establish:**  
- The trajectory (R11) confirms that `walls_with_openings` is only achievable after `wall_solids` and `door_positions` are available.  
- The successful completion of `cut_openings` (step 6) depends on prior steps producing `wall_solids` (step 4) and `door_positions` (step 5).  

**Untested Possibility vs. Ruled Out Cases:**  
- **Untested:** Could `cut_openings` work without `door_positions`?  
  - **Evidence Rules Out:** The trajectory explicitly requires `door_positions` (step 5) before `cut_openings` (step 6), and omitting this step would void the candidate (per tool rules).  
- **Alternative Explanation:** Could `door_positions` be derived from other tools (e.g., `split_intersections`)?  
  - **Not Proven:** The trajectory uses `resolve_door_positions` directly, but no evidence confirms or denies other methods.  

**Applicability:**  
This sequence applies when the target is `walls_with_openings` and the starting inventory includes `wall_axes` (or derived outputs like `wall_network`).  

**Citation:**  
Trajectory R11 (steps 4–6) demonstrates the validated sequence.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Floor Slab Construction Workflow  
**Supported Rules:**  
1. **Sequence Dependency:** To produce `floor_slabs`, the following steps must occur in order:  
   - `weld_endpoints` (to create `wall_network`)  
   - `build_wall_footprints` (to generate `wall_footprints`)  
   - `trace_rooms` (to identify `room_boundaries`)  
   - `build_floor_slabs` (to deliver `floor_slabs`).  
   **Applicability:** Valid in cases where `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes` are present in starting_stock.  

2. **Exclusion of Unnecessary Steps:** Tools like `calibrate_east_sheet`, `resolve_door_positions`, or `extrude_walls` are not required in this trajectory, suggesting they are irrelevant to the current deliverable.  

**Unresolved Cases:**  
- **Alternative Pathways:** The absence of `room_boundaries` in starting_stock implies `trace_rooms` is critical here, but other workflows might bypass it (e.g., using `wall_network` directly).  
- **Tool Redundancy:** `split_intersections` or `stitch_sheets` are not used, but their absence does not invalidate their potential role in other configurations.  

**Citations:**  
- Trajectory `R12` (steps 1–5) confirms the sequence produces `floor_slabs` without irreparable failures.  
- Observations in steps 1–4 validate intermediate outputs (`wall_network`, `wall_footprints`, `room_boundaries`) as prerequisites for `build_floor_slabs`.  

**Note:** This skill applies to the specific instance `FP06` and does not generalize to all scenarios.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Door Position Resolution Dependency  
**Supported Rule**: To deliver the required `door_positions` output, the `resolve_door_positions` tool must be executed after generating `wall_solids`.  
**Applicability**: This rule applies when the target deliverable requires model-coordinate door placements and `wall_solids` exist in the inventory.  
**Observations**:  
- Trajectory R13 failed to produce `door_positions`, despite completing `wall_solids` (step 3).  
- The `resolve_door_positions` tool (which produces `door_positions`) was absent from the steps, indicating a missing dependency.  
- The publication rejection (step 4) confirms `door_positions` was not available in the final inventory.  

**Unresolved Case**:  
- **Alternative Explanation**: Could `door_positions` be derived from an unlisted tool or intermediate output (e.g., `split_axes` or `metric_mosaic`)? The evidence does not rule this out, as the trajectory did not test this possibility.  
- **Tested Possibility**: The absence of `resolve_door_positions` in the steps directly rules out its omission as the cause of the failure.  

**Actionable Insight**: Future workflows must include `resolve_door_positions` after `extrude_walls` to ensure `door_positions` is available for submission.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Constructing a Complete Floor-Plan Model  
**Supported Rules:**  
1. **Sequential Processing:** The workflow requires sequential application of tools to build the complete model, starting with `weld_endpoints` to form a wall network, followed by `build_wall_footprints`, `extrude_walls`, and `resolve_door_positions` to create wall solids with openings.  
2. **Dependency Chain:** Intermediate outputs (e.g., `wall_network`, `wall_solids`, `walls_with_openings`) must be generated before subsequent steps like `trace_rooms` and `build_floor_slabs` can complete the model.  
3. **Final Assembly:** The `publish` tool is valid only when all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) are in the inventory.  

**Applicability:**  
This sequence applies to work orders with starting_stock including `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`. It assumes the `metric_mosaic` already integrates calibrated fragments, eliminating the need for `calibrate_east_sheet` or `calibrate_west_sheet`.  

**Unresolved Cases:**  
- **Alternative Order:** Could `trace_rooms` or `build_floor_slabs` be reordered without breaking dependencies? The trajectory shows no evidence of alternative valid sequences.  
- **Calibration Omission:** The absence of east/west calibration steps may not apply to all instances (e.g., if `metric_mosaic` requires explicit calibration).  

**Cited Evidence:**  
- Trajectory `R14` successfully completes the task by following the above steps, confirming the validity of the dependency chain.  
- No irreversible failures or voided candidates indicate the sequence is robust for this instance.  

**Note:** This skill does not establish a universal rule but reflects the observed workflow for the given instance.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Floor Slab Construction Dependency

**Supported Rule:**  
To deliver floor slabs for enclosed rooms (`floor_slabs`), the `build_floor_slabs` tool must be executed **after** `extrude_walls` and `cut_openings` to ensure wall solids with openings are ready. This sequence is critical for aligning floor slab creation with structural wall preparation.

**Applicability:**  
This rule applies when the starting inventory includes `wall_footprints`, `split_axes`, and `assembled_plan` (as in `FP06`), and the target requires `floor_slabs`. The trajectory **R15** demonstrates that omitting `build_floor_slabs` leads to a publication rejection, confirming its necessity.

**Unresolved Cases:**  
- **Untested Possibility:** Could `build_floor_slabs` require additional inputs (e.g., room boundaries or calibration data) not explicitly listed in the starting stock?  
- **Evidence Rules Out:** The failure in `R15` confirms that `floor_slabs` cannot be generated without prior wall solids and openings, as these were present in the inventory at step 3.  

**Alternative Explanations:**  
- The `metric_mosaic` or `calibrate_*` tools might indirectly influence floor slab dimensions, but the trajectory does not test this.  
- The `trace_rooms` tool could define room boundaries, but its absence in `R15` does not invalidate the dependency on `build_floor_slabs` for the deliverable.  

**Citation:**  
Trajectory `R15` (step 4) rejects publication due to missing `floor_slabs`, confirming the necessity of `build_floor_slabs` after wall preparation.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Completing a Floor-Plan Model  
**Supported Rules:**  
1. **Extrude walls first** to generate `wall_solids` (required for subsequent operations like `cut_openings`).  
   - Observations from trajectory R16 confirm that `extrude_walls` (step 1) produces `wall_solids`, which is a prerequisite for `cut_openings` (step 3).  
   - **Ruled out**: Skipping `extrude_walls` would leave no wall solids to cut openings into.  

2. **Resolve door positions** before cutting openings.  
   - `resolve_door_positions` (step 2) produces `door_positions`, which are used by `cut_openings` (step 3) to create `walls_with_openings`.  
   - **Ruled out**: Cutting openings without resolved door positions would result in unaligned openings.  

3. **Trace rooms** after walls with openings are created.  
   - `trace_rooms` (step 4) generates `room_boundaries`, which are needed for `build_floor_slabs` (step 5) to define floor slab extents.  
   - **Untested possibility**: Could `trace_rooms` be done earlier? The trajectory shows it is performed after `walls_with_openings`, but alternative workflows might exist if room boundaries are inferred from other data.  

4. **Build floor slabs** last to finalize the model.  
   - `build_floor_slabs` (step 5) produces `floor_slabs`, which, along with `walls_with_openings`, completes the `complete_model` deliverable.  
   - **Ruled out**: Building floor slabs before walls would risk misalignment with openings.  

**Unresolved Cases:**  
- The sequence of `split_intersections` or `weld_endpoints` (from starting_stock) is not explicitly tested in this trajectory. While these tools are in the inventory, their absence from the steps does not invalidate their potential use in alternative workflows.  
- The role of `calibrate_east_sheet`/`calibrate_west_sheet` (from starting_stock) is untested here, as the trajectory relies on `assembled_plan` and `metric_mosaic` directly.  

**Applicability:** This skill applies to instances where the starting_stock includes `assembled_plan`, `metric_mosaic`, `wall_footprints`, and `wall_network`, and the target deliverable requires walls with openings and floor slabs.  
**Caveat:** The trajectory does not test all permutations (e.g., reordering `trace_rooms` or omitting `split_intersections`), so alternative paths may exist.
</trajectory_skill>

<trajectory_skill id="R17">


### Skill: **Mandatory Floor Slab Construction Before Publication**  
**Supported Rule**: The `build_floor_slabs` tool must be executed prior to `publish` to fulfill the deliverable requirement of "room floors and walls with all scheduled door openings."  
**Applicability**: This rule applies when the `starting_stock` lacks `floor_slabs` and the target output `complete_model` explicitly requires floor structures.  
**Unresolved Cases**: If `floor_slabs` are already present in `starting_stock`, this step is redundant. However, the evidence here rules out omitting `build_floor_slabs` as a valid alternative.  
**Cited Trajectory**: Trajectory `R17` failed due to `publication_rejected` despite having `walls_with_openings`; the missing `floor_slabs` (not generated by any step) invalidated the deliverable.  
**Alternative Explanations**: The failure could also stem from unaccounted missing outputs (e.g., `room_boundaries` or `wall_solids`), but the explicit mention of "room floors" in the task necessitates `build_floor_slabs` as a critical prerequisite.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: Wall Openings Preparation Sequence  
**Supported Rule**: To produce `walls_with_openings`, the sequence `build_wall_footprints` → `extrude_walls` → `cut_openings` is required when `door_positions` and `wall_solids` are available.  
**Applicability**: Valid in cases where `wall_footprints` are not pre-existing and `wall_solids` must be generated from them.  
**Observations**:  
- Trajectory **R18** confirms that `walls_with_openings` was successfully generated by first building `wall_footprints`, extruding them into `wall_solids`, and then cutting openings using `door_positions` (already in starting_stock).  
- The workflow adheres to the rule that `cut_openings` depends on both `wall_solids` and `door_positions`.  
**Unresolved Cases**:  
- If `wall_solids` are pre-existing (e.g., from prior steps), `build_wall_footprints` may be skipped. However, this scenario is untested in the provided evidence.  
- Alternative paths (e.g., using `wall_network` directly) are not validated here.  
**Caveat**: This sequence is not a universal rule but a valid path under the recorded conditions.
</trajectory_skill>

<trajectory_skill id="R19">


### Skill: Building Floor Slabs After Room Boundaries  
**Supported Rule**: When the target output is `floor_slabs`, and `room_boundaries` is available in the inventory, the missing processing step is `build_floor_slabs`.  
**Applicability**: This rule applies to work orders requiring `floor_slabs` as the final deliverable, provided `room_boundaries` (from `trace_rooms`) is present.  
**Observations**:  
- Trajectory **R19** failed because `floor_slabs` was never generated. The steps traced rooms (producing `room_boundaries`) but skipped `build_floor_slabs`, leading to a rejected publication.  
- The inventory after step 4 included `room_boundaries`, which is a prerequisite for `build_floor_slabs` (as implied by tool dependencies).  
**Unresolved Cases**:  
- **Alternative**: Could `floor_slabs` be generated without `room_boundaries` in other contexts? The evidence here rules this out for this instance, but it remains untested.  
- **Untested Possibility**: If `room_boundaries` are absent, might other tools (e.g., `wall_network`) suffice? This requires further validation.  
**Caveat**: This rule is provisional and derived from a single trajectory. It does not establish an absolute "always" or "never" requirement.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Constructing a Complete Floor-Plan Model  
**Supported Rules**:  
1. **Sequential Processing**: To achieve a complete model, the following steps must be executed in this order:  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish`.  
   - This sequence ensures walls are solidified before openings are cut, rooms are traced, and floors are added last.  
2. **Dependency Chain**: Outputs from prior steps (e.g., `wall_solids`, `walls_with_openings`, `room_boundaries`, `floor_slabs`) are prerequisites for subsequent tools.  

**Applicability**:  
- Valid for cases where starting_stock includes `assembled_plan`, `door_positions`, `metric_mosaic`, `split_axes`, `wall_axes`, and `wall_network`.  
- Requires `publish` as the final step only when all artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are confirmed in inventory.  

**Unresolved Cases**:  
- **Alternative Order**: Could `build_floor_slabs` be executed earlier? The evidence does not rule this out, but the observed trajectory prioritizes walls and openings first.  
- **Tool Redundancy**: Could `trace_rooms` or `split_intersections` be omitted? The trajectory includes `trace_rooms`, but `split_intersections` is absent, suggesting it may not be required in this instance.  

**Cited Observations**:  
- Trajectory R20 (FP06) confirms successful execution of the sequence without irreversible failures.  
- The final `publish` action was accepted, validating the completeness of the output inventory.  

**Note**: This sequence is provisional and applies to the recorded conditions. Variations may exist in other instances.
</trajectory_skill>