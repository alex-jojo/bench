<trajectory_skill id="R01">


### Provisional Skill: **Sequential Calibration and Structural Derivation for Floor Slabs**  
**Supported Rules**:  
1. **Calibration of Fragments**: To assemble a coherent plan, calibrate both east and west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) before stitching (`stitch_sheets`).  
2. **Wall Network Construction**: Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to form a unified wall network (`wall_network`).  
3. **Room Boundaries**: Trace enclosed rooms (`trace_rooms`) to derive room boundaries, which are prerequisites for building floor slabs (`build_floor_slabs`).  
4. **Publication Dependency**: The final deliverable (`floor_slabs`) requires all prior steps to be completed, validated by the `publish` tool.  

**Observations**:  
- The trajectory confirms that calibrating both fragments and stitching them (`stitch_sheets`) is necessary to create the `assembled_plan`, which is a prerequisite for subsequent wall and room processing.  
- The sequence `extract_wall_axes → split_intersections → weld_endpoints` is critical for generating a valid `wall_network`, which is required for `trace_rooms` to produce `room_boundaries`.  
- `build_floor_slabs` depends explicitly on `room_boundaries`, and its successful execution (reward 1) validates the chain of dependencies.  

**Untested Possibilities**:  
- Alternative paths (e.g., skipping `stitch_sheets` and using `assembled_plan` directly) may exist but are not validated here.  
- The necessity of `split_intersections` versus direct use of `wall_axes` for `weld_endpoints` remains untested.  

**Evidence Rules Out**:  
- Reordering steps (e.g., building floor slabs before tracing rooms) would fail, as `room_boundaries` is a strict prerequisite for `build_floor_slabs`.  
- Missing calibration steps (e.g., omitting `calibrate_west_sheet`) would void the `assembled_plan`, blocking downstream operations.  

**Applicability**: This skill applies to tasks requiring floor slab generation from fragmented plans, assuming the same toolset and output dependencies.  
**Unresolved Cases**: Variability in fragment calibration methods or alternative wall-network construction techniques may exist but are not addressed in this instance.  

**Citation**: Trajectory `R01` (FP03) demonstrates the skill’s validity, with all steps contributing to the accepted publication (`task_success`: true).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: **Floor Slabs Construction as a Required Precondition for Model Completeness**

#### **Established Observations**  
The trajectory demonstrates that the sequence of operations (welding endpoints, building wall footprints, extruding walls, tracing rooms, resolving door positions, and cutting openings) produces intermediate outputs such as `wall_solids`, `room_boundaries`, and `walls_with_openings`. However, the final `publish` action was rejected, indicating the `complete_model` deliverable was not fully satisfied. The starting_stock did not include `floor_slabs`, and no step in the trajectory invoked `build_floor_slabs`, which is explicitly required to produce this output.  

#### **Ruled-Out Possibility**  
The evidence rules out the possibility that the trajectory’s steps alone (without `build_floor_slabs`) could satisfy the `complete_model` requirement. The rejection of the final publication confirms that critical components (e.g., floor slabs) were absent from the inventory at submission.  

#### **Untested Possibility**  
An untested possibility is that other steps (e.g., `calibrate_mosaic`, `stitch_sheets`, or `build_floor_slabs`) might be required depending on the specific model configuration. However, this trajectory does not provide evidence for or against such dependencies.  

#### **Alternative Explanations**  
1. **Missing `build_floor_slabs`**: The absence of this step directly correlates with the publication rejection, as floor slabs are explicitly listed in the target deliverable.  
2. **Incomplete Calibration**: The `metric_mosaic` or `assembled_plan` might require additional calibration steps not executed in this trajectory.  
3. **Resource Constraints**: The remaining work units (6) and calls (7) might have been insufficient to execute additional steps, but this is speculative without explicit resource limits in the task.  

#### **Applicability and Caution**  
This skill applies to cases where `complete_model` requires explicit floor slab construction. However, a single trajectory cannot establish an "always" rule; other instances may involve alternative workflows (e.g., using `source_sheets` instead of `floor_slabs`). The skill emphasizes that `build_floor_slabs` is a critical missing step in this case, but further validation is needed to generalize.  

**Citation**: Trajectory `R02` (FP03 instance) shows `build_floor_slabs` was omitted, leading to publication rejection.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Door Position Resolution Dependency  
**Supported Rule**: Resolving door positions (`resolve_door_positions`) requires prior completion of wall axis extraction (`extract_wall_axes`), intersection splitting (`split_intersections`), endpoint welding (`weld_endpoints`), and room tracing (`trace_rooms`). These steps establish the geometric framework for aligning openings with model coordinates.  

**Applicability**: This sequence is validated in trajectory R03, where `resolve_door_positions` (step 7) is executed only after `split_intersections` (step 4), `weld_endpoints` (step 5), and `trace_rooms` (step 6). The availability of `door_positions` in the inventory post-step 7 confirms its dependency on these prior operations.  

**Unresolved Cases**:  
- **Alternative Path**: If `wall_solids` or `wall_network` were already present, could `resolve_door_positions` bypass `trace_rooms`? The evidence does not test this, so it remains unconfirmed.  
- **Tool Order Flexibility**: Could `calibrate_east_sheet` or `stitch_sheets` be reordered without affecting the final outcome? Trajectory R03’s success does not rule out alternative sequences for these steps.  

**Observation**: The trajectory’s success (task_success: true) validates the dependency chain but does not generalize to all scenarios. Subsequent tasks must test whether this sequence is universally required or context-specific.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill:  
**Sequence Requirement for Wall Openings**  
To deliver "walls_with_openings," the trajectory must include **resolve_door_positions** followed by **cut_openings**. The evidence rules out skipping **cut_openings**, as its absence caused publication rejection (trajectory R04, step 6).  

### Observations:  
- **resolve_door_positions** (step 5) produces "door_positions," a prerequisite for **cut_openings**.  
- **cut_openings** (missing in R04) is the sole tool generating "walls_with_openings," the required deliverable.  
- Publishing before **cut_openings** (step 6) failed, confirming that "walls_with_openings" is mandatory.  

### Unresolved Cases:  
- **Alternative Path**: Could "walls_with_openings" be derived indirectly (e.g., via calibrating sheets or stitching)? The tools list no such pathway, so this remains untested.  
- **Dependency Order**: While **split_intersections** and **weld_endpoints** precede **cut_openings** in R04, their necessity for **cut_openings** is not explicitly validated.  

### Applicability:  
This skill applies when the target is "walls_with_openings" and starting_stock includes "door_positions" or its prerequisites. It does not generalize to cases where openings are pre-defined or derived from other tools.  

### Citation:  
Trajectory R04 (FP03) demonstrates that omitting **cut_openings** after **resolve_door_positions** results in publication rejection, confirming the sequence as critical.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Sequential Processing for Wall Openings  
**Rule**: To produce `walls_with_openings`, first extrude walls (`extrude_walls`) to generate `wall_solids`, then resolve door positions (`resolve_door_positions`) to obtain `door_positions`, and finally cut openings (`cut_openings`).  

**Applicability**:  
- **Required Inputs**: `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) are mandatory for `cut_openings`.  
- **Dependencies**: The trajectory demonstrates that `resolve_door_positions` must precede `cut_openings`, as `door_positions` is a prerequisite.  
- **Unresolved Case**: The inclusion of `trace_rooms` (producing `room_boundaries`) in the trajectory is untested as a necessity. While it may aid in defining room boundaries, the successful outcome does not confirm or refute its requirement for the final deliverable.  

**Excluded Possibility**:  
- The evidence rules out skipping `resolve_door_positions` before `cut_openings`, as the trajectory’s success relies on this sequence.  

**Alternative Explanation**:  
- `trace_rooms` might be an optional step in other workflows, but this instance’s success does not establish its universal necessity.  

**Citation**: Trajectory `R05` (FP03) confirms the sequence `extrude_walls → resolve_door_positions → cut_openings` as valid, with `trace_rooms` as an additional, untested step.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Door Position Resolution Dependency**

**Supported Rules:**  
1. **Required Output Absence:** The trajectory failed to produce `door_positions`, the deliverable target, despite completing steps that generated `assembled_plan`, `wall_axes`, and calibrated sheets. This establishes that **`resolve_door_positions` is a mandatory step** for the task, as its absence directly caused the publication rejection.  
2. **Order of Operations:** The sequence `calibrate_west_sheet → stitch_sheets → extract_wall_axes` is valid for assembling geometry but **does not inherently trigger door-position resolution**. Thus, `resolve_door_positions` must be explicitly called after wall-related operations (e.g., `extrude_walls` or `split_intersections`) to locate openings.  

**Untested Possibilities:**  
- **Alternative Predecessors:** It is untested whether `resolve_door_positions` could depend on outputs like `walls_with_openings` (from `cut_openings`) or `split_axes` (from `split_intersections`) instead of `wall_axes`.  
- **Tool Reusability:** The tool `resolve_door_positions` might require additional inputs (e.g., `door_schedule` or `model_coordinates`) not tracked in this trajectory.  

**Ruled Out Cases:**  
- **Redundant Steps:** The trajectory’s steps (calibration, stitching, axis extraction) are insufficient alone to satisfy the task, proving that **`resolve_door_positions` cannot be omitted**.  
- **Premature Publication:** Publishing before `door_positions` was generated (step 4) was invalid, confirming that **all required outputs must be present** for submission.  

**Preserved Alternatives:**  
- The exact dependencies of `resolve_door_positions` (e.g., whether `wall_solids` or `wall_network` is required) remain unresolved.  
- The role of `calibrate_mosaic` or `metric_mosaic` in aligning door positions is unexplored in this context.  

**Applicability:** This skill applies to tasks requiring door-position tables, emphasizing the necessity of explicitly invoking `resolve_door_positions` after wall geometry is fully defined.  

**Citations:** Trajectory R06 (FP03) observes the failure to produce `door_positions`, rejecting publication. The absence of `resolve_door_positions` in the workflow directly correlates with task failure.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Floor Slab Construction Dependency  
**Supported Rule**: To deliver floor slabs (`floor_slabs`), the `build_floor_slabs` tool must be executed **after** `stitch_sheets` and `extract_wall_axes` to ensure wall axes and assembled plans are available.  
**Applicability**: This rule applies when the required output `floor_slabs` is missing from the inventory, and the trajectory includes `stitch_sheets` and `extract_wall_axes` but not `build_floor_slabs`.  
**Unresolved Case**: The trajectory (R07) failed to produce `floor_slabs`, rejecting publication. While `build_floor_slabs` is logically necessary, its dependency on prior steps (e.g., `extrude_walls` or `resolve_door_positions`) remains untested here.  
**Observations**:  
- Trajectory R07 completed `stitch_sheets` (step 2) and `extract_wall_axes` (step 3) but skipped `build_floor_slabs`.  
- The final `publish` action failed due to absence of `floor_slabs` (confirmed by `available_outputs` in step 4).  
**Alternative Explanations**:  
1. Missing intermediate steps (e.g., `extrude_walls` to generate wall solids).  
2. Incorrect ordering of operations (e.g., `build_floor_slabs` might require `weld_endpoints` or `split_intersections` first).  
**Citation**: Trajectory R07 (FP03) demonstrates that `build_floor_slabs` is required but untested for dependency on other tools.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Floor-Plan Assembly Workflow  
**Supported Rules**:  
1. **Sequential Processing**: Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), weld endpoints (`weld_endpoints`), trace rooms (`trace_rooms`), build floor slabs (`build_floor_slabs`), and resolve door positions (`resolve_door_positions`) are required in this order to prepare foundational elements of the model.  
2. **Missing Dependencies**: The workflow omits critical steps (`extrude_walls`, `cut_openings`) to generate `wall_solids` and `walls_with_openings`, which are necessary for the `complete_model` deliverable.  
3. **Publication Condition**: The `publish` tool requires all artifacts in the `starting_stock` plus `walls_with_openings` (derived from `wall_solids` and `door_positions`).  

**Observations**:  
- The trajectory successfully generated `wall_network`, `room_boundaries`, `floor_slabs`, and `door_positions` but lacked `wall_solids` and `walls_with_openings`.  
- The final `publish` action failed, confirming that `walls_with_openings` is a mandatory output for acceptance.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `walls_with_openings` be derived indirectly from existing outputs (e.g., `door_positions` and `wall_network`)?  
- **Evidence Rules Out**: The absence of `wall_solids` (from `extrude_walls`) and `walls_with_openings` (from `cut_openings`) directly caused the publication rejection, indicating these steps are non-optional.  

**Applicability**: This skill applies to workflows where floor slabs, room boundaries, and door positions are prioritized but wall extrusion and opening cuts are omitted, leading to incomplete deliverables.  

**Trajectory Reference**: `R08` (FP03) highlights the necessity of `extrude_walls` and `cut_openings` for successful publication.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Extrude walls before tracing rooms**: The trajectory shows `extrude_walls` (producing `wall_solids`) must precede `trace_rooms` (producing `room_boundaries`), as wall solids are required to define room boundaries.  
2. **Resolve door positions before cutting openings**: `resolve_door_positions` (generating `door_positions`) is a prerequisite for `cut_openings` (producing `walls_with_openings`), as door positions determine where openings are made.  
3. **Build floor slabs after extruding walls**: `build_floor_slabs` (producing `floor_slabs`) follows `extrude_walls`, implying floor slabs are constructed after wall structures are complete.  
4. **Dependence on starting stock**: The initial inventory included `assembled_plan`, `wall_network`, and calibrated sheets (`east_metric`, `west_metric`), which were reused without additional processing, suggesting these are foundational artifacts.  

**Applicability:**  
This sequence applies to work orders requiring wall extrusion, room boundary tracing, floor slab construction, and door opening integration. The order of operations is critical to avoid voiding the candidate model (e.g., cutting openings without resolved door positions).  

**Unresolved Cases:**  
- **Alternative paths**: The trajectory does not use `stitch_sheets` or `calibrate_mosaic`, which might be required for other configurations (e.g., non-assembled plans).  
- **Calibration dependency**: The starting stock includes `east_metric` and `west_metric`, but their role in the successful trajectory is untested; they may or may not be necessary depending on the initial plan state.  
- **Tool redundancy**: `split_intersections` and `weld_endpoints` are not used here, but their absence does not invalidate the sequence, as the existing `wall_network` and `split_axes` may suffice.  

**Caveats:**  
This skill is derived from a single successful trajectory (R09) and cannot establish universal rules. For example, `calibrate_mosaic` might be required in cases where fragments are not pre-assembled. Always verify dependencies based on the starting stock and required output.  

**Cited Evidence:**  
- Trajectory R09: `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish` achieved task success.  
- Observations confirm irreversible progress and no voided candidates, validating the sequence.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: **Floor Slab Construction Dependency**

**Supported Rule:**  
To fulfill the target of delivering floor slabs for every enclosed room, the `build_floor_slabs` tool must be executed **after** wall network formation (`wall_network`) and **before** submission. This step is critical for generating the required output `floor_slabs`.

**Applicability:**  
This rule applies when the starting_stock includes `source_sheets`, and the trajectory involves wall-related operations (e.g., `stitch_sheets`, `extract_wall_axes`, `split_intersections`, `weld_endpoints`). The absence of `floor_slabs` in the final inventory confirms this step was omitted.

**Observations:**  
- **Trajectory R10** failed because `floor_slabs` were never produced.  
- Steps 1–5 focused on wall axes, intersections, and door positions, but skipped `build_floor_slabs`.  
- The failed `resolve_door_positions` (step 5) indirectly highlights missing wall solids (`wall_solids`) or misaligned coordinates, which could have been resolved with proper floor slab integration.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `floor_slabs` be derived from earlier outputs like `assembled_plan` or `wall_network` without explicit construction?  
- **Evidence Rules Out:** The absence of `floor_slabs` in the final inventory (and the task's failure) confirms `build_floor_slabs` was necessary but unexecuted.  

**Alternative Explanations:**  
- The workflow might require `extrude_walls` (`wall_solids`) before `build_floor_slabs`, which was not tested in this trajectory.  
- Resource constraints (e.g., work units) might have prevented completing all steps, but the trajectory used only 7 work units out of 12, leaving room for additional operations.  

**Conclusion:**  
This instance demonstrates that `build_floor_slabs` is a mandatory step for success. Future tasks must include it after wall network formation to ensure compliance with the target deliverable.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Sequential Wall Network Preparation for Door Position Resolution  
**Supported Rules:**  
1. **Dependent Processing Order:**  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `resolve_door_positions` is required to derive `door_positions`.  
   - This sequence ensures wall axes are split, endpoints are welded into a network, rooms are traced, and openings are resolved in model coordinates.  

2. **Inventory Prerequisites:**  
   - Starting with `assembled_plan`, `east_metric`, and `west_metric` (from `source_sheets`), calibration and axis processing are mandatory before resolving door positions.  

**Applicability:**  
Valid for work orders requiring `door_positions` as the deliverable, where wall networks and room boundaries are explicitly needed.  

**Unresolved Cases:**  
- **Alternative Path:** Could `trace_rooms` or `split_intersections` be omitted in other contexts? The evidence here rules this out for this instance, as missing steps would void the chain (e.g., `split_intersections` is required for `weld_endpoints`).  
- **Parallel Processing:** Could steps like `calibrate_east_sheet` or `calibrate_west_sheet` be interleaved? The trajectory does not test this, so it remains unverified.  

**Citation:** Trajectory `R11` (FP03) demonstrates this sequence as successful, with `door_positions` achieved via incremental dependencies. The process score (1.0) confirms acceptance.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill:  
**Sequence of Operations for Floor Slab Generation**  
To produce `floor_slabs` for the required deliverable, the following steps must be executed in sequence:  
1. **Split intersections** (`split_intersections`) to generate `split_axes`.  
2. **Weld endpoints** (`weld_endpoints`) using `split_axes` to form `wall_network`.  
3. **Trace rooms** (`trace_rooms`) with `wall_network` to derive `room_boundaries`.  
4. **Build floor slabs** (`build_floor_slabs`) using `room_boundaries` to create `floor_slabs`.  
5. **Publish** (`publish`) the final output.  

**Observations Establishing Applicability**:  
- The trajectory confirms that each step’s output (`split_axes`, `wall_network`, `room_boundaries`) is a prerequisite for the subsequent step.  
- The `floor_slabs` output is only generated after `room_boundaries` is available, validating the dependency chain.  
- The publication of `floor_slabs` is accepted (`task_success: true`), confirming the sequence meets the deliverable requirements.  

**Untested Possibility vs. Evidence-Ruled Out Cases**:  
- **Untested**: Alternative ordering of `split_intersections` and `weld_endpoints` might work in other contexts (e.g., if `wall_axes` from starting stock suffices for `weld_endpoints`).  
- **Ruled Out**: Replacing `trace_rooms` with direct slab construction is invalid, as `room_boundaries` is explicitly required for `build_floor_slabs` (observed in the trajectory).  

**Alternative Explanations**:  
- The reliance on `split_intersections` could vary if starting stock included pre-split axes, but the trajectory’s starting stock includes `wall_axes` (not `split_axes`), necessitating the split step.  
- The sequence assumes no missing intermediate outputs (e.g., `wall_network` is explicitly generated, not inferred from starting stock).  

This skill is applicable when `assembled_plan`, `east_metric`, `west_metric`, and `wall_axes` are present, but requires validation in cases where starting stock differs.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: **Wall Openings Require Sequential Wall Construction and Door Positioning**

**Supported Rules:**  
1. **Dependency Chain:** To produce `walls_with_openings`, the following must be completed in sequence:  
   - `extrude_walls` (to generate `wall_solids`)  
   - `resolve_door_positions` (to generate `door_positions`)  
   - `cut_openings` (to apply openings to `wall_solids`).  

2. **Publication Timing:** The `publish` tool can only be used when `walls_with_openings` is in the confirmed inventory.  

**Applicability:**  
This rule applies to tasks requiring walls with scheduled openings. The trajectory demonstrates that omitting steps beyond sheet calibration and stitching (e.g., wall extrusion, door resolution, and cutting) prevents the required output from being available for publication.  

**Unresolved Cases:**  
- **Alternative Pathways:** Could `walls_with_openings` be generated without explicitly resolving door positions (e.g., via implicit geometric rules)? The evidence does not confirm or refute this.  
- **Tool Order Flexibility:** Might `split_intersections` or `extract_wall_axes` precede `extrude_walls` in some workflows? The trajectory does not test this.  

**Citations:**  
- **Trajectory R13** (FP03) shows `publish` failed due to absence of `walls_with_openings`, confirming that steps beyond sheet calibration are required.  
- **Observations** from steps 1–3 highlight that `assembled_plan` alone is insufficient for the target deliverable.  

**Note:** This skill is provisional and applies only to the observed case. Other workflows may involve additional steps or dependencies.
</trajectory_skill>

<trajectory_skill id="R14">


### Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Wall Foundation First**: `build_wall_footprints` → `extrude_walls` → `cut_openings` (walls_with_openings) is required to create structurally valid walls with openings.  
2. **Room Boundaries and Floors**: `trace_rooms` → `build_floor_slabs` ensures rooms are defined before floors are constructed.  
3. **Door Integration**: `resolve_door_positions` must precede `cut_openings` to align openings with door placements.  
4. **Final Publication**: `publish` depends on all artifacts (`walls_with_openings`, `floor_slabs`, `room_boundaries`, `assembled_plan`) being present.  

**Observations Establish**:  
- The trajectory validates that the sequence of operations in R14 (steps 1–7) satisfies the required output `complete_model` for the target deliverable.  
- `cut_openings` (step 6) depends on `resolve_door_positions` (step 5) and `wall_solids` (step 2), confirming dependency chains.  
- `publish` (step 7) is only valid when all required artifacts are in `available_outputs`, as evidenced by the terminal `publication_accepted` status.  

**Untested Possibilities**:  
- Alternative ordering of `trace_rooms` and `build_floor_slabs` might still yield valid results, though this trajectory confirms their current sequence.  
- Replacing `cut_openings` with direct wall modification tools (not in the toolset) could be viable but is untested here.  

**Ruled Out**:  
- Skipping `resolve_door_positions` would prevent `cut_openings` from functioning, as evidenced by the dependency in step 6.  
- Reusing incomplete outputs (e.g., `wall_footprints` without `extrude_walls`) would void the candidate, as seen in the irreversible failure rule.  

**Applicability**: This skill applies to instances with similar starting_stock (e.g., `assembled_plan`, `split_axes`, `wall_network`) and target deliverables requiring walls, rooms, and openings. Alternative explanations (e.g., different calibration steps) are preserved but untested.  

**Citation**: Trajectory R14 (FP03) demonstrates the validated sequence, with `process_score` reaching 1.0 upon successful publication.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Door Position Resolution Dependency  
**Supported Rule**: To deliver the required `door_positions`, the tool `resolve_door_positions` must be executed after obtaining `walls_with_openings` or `wall_solids`.  
**Applicability**: This rule applies when the target output is `door_positions` and the inventory lacks this artifact.  
**Observations**:  
- The trajectory failed to produce `door_positions`, as it was absent from `available_outputs` at publication.  
- The steps included `split_intersections`, `weld_endpoints`, and `build_wall_footprints`, but not `resolve_door_positions` or `cut_openings` (which produces `walls_with_openings`).  
- The rejection of `publish` confirms the absence of the required output.  

**Unresolved Cases**:  
- The exact prerequisites for `resolve_door_positions` (e.g., `walls_with_openings` vs. `wall_solids`) remain untested.  
- The sequence of operations (e.g., extruding walls before resolving door positions) is not validated here.  

**Caveat**: A single trajectory cannot confirm whether `resolve_door_positions` requires `walls_with_openings` or other inputs. The evidence rules out `build_wall_footprints` alone as sufficient.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Wall Openings Workflow  
**Rule:** To produce `walls_with_openings`, first build wall footprints (`build_wall_footprints`), extrude walls into solids (`extrude_walls`), resolve door positions (`resolve_door_positions`), then cut openings (`cut_openings`). This sequence is required when the starting inventory lacks `wall_solids` or `door_positions`.  

**Applicability:**  
- **Established by observations:** In trajectory R16, the workflow succeeded because intermediate outputs (`wall_footprints`, `wall_solids`, `door_positions`) were generated in order, enabling `cut_openings` to complete.  
- **Untested possibility:** Could `resolve_door_positions` be skipped if openings are defined elsewhere? The evidence rules this out here, as `door_positions` was a required input for `cut_openings`.  
- **Alternative explanation:** If `wall_solids` were already present, `build_wall_footprints` might be redundant. However, the starting stock in R16 included `wall_network` but not `wall_footprints`, necessitating its inclusion.  

**Resolution:** This skill applies when `walls_with_openings` is the target and the inventory lacks critical intermediates. Reordering steps or omitting tools risks failure, as seen in R16’s dependency chain.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Cut Openings After Extruding Walls**  
**Applicability**: When the target deliverable requires `walls_with_openings`, and `wall_solids` are already produced via `extrude_walls`, the missing step is `cut_openings` to create openings.  
**Observations**:  
- Trajectory R17 failed publication because `walls_with_openings` was absent from the inventory.  
- The sequence `extrude_walls` → `cut_openings` is critical, but `cut_openings` was omitted in the steps.  
- `resolve_door_positions` (which produces `door_positions`) is unrelated to openings in wall solids.  

**Untested Possibility**: Could `split_intersections` or `weld_endpoints` indirectly enable openings?  
**Evidence Rules Out**: No tool other than `cut_openings` produces `walls_with_openings`. The trajectory’s omission of this step directly caused the failure.  

**Alternative Explanations**:  
- If `door_positions` were used to infer openings, but `cut_openings` is explicitly required to execute the operation.  
- The `calibrate_mosaic` tool (producing `metric_mosaic`) is unused here and unrelated to the target.  

**Rule**: If `wall_solids` exist and `walls_with_openings` is required, `cut_openings` must be executed next.  
**Limitation**: This rule applies only when the workflow explicitly requires openings in walls, not for other tasks like floor slabs or room boundaries.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Floor-Plan Completion Sequence  
**Applicability:** When starting_stock includes `assembled_plan`, `east_metric`, `room_boundaries`, `source_sheets`, `split_axes`, `wall_axes`, `wall_network`, and `west_metric`, and the target is to deliver a `complete_model` with scheduled door openings.  

**Supported Rules:**  
1. **Sequential Dependency:**  
   - `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish` is a validated sequence for achieving the required output.  
   - Each step’s output is a prerequisite for the next (e.g., `wall_solids` from `extrude_walls` is needed for `cut_openings`).  

2. **Critical Path:**  
   - The workflow prioritizes structural elements (`floor_slabs`, `wall_solids`) before addressing openings (`door_positions`, `walls_with_openings`).  

**Untested Possibilities:**  
- Alternative orderings (e.g., resolving door positions before extruding walls) may work in different contexts but are not validated here.  
- The role of `calibrate_mosaic` or `stitch_sheets` in this instance was bypassed, leaving their necessity unresolved.  

**Evidence-Ruled Out:**  
- Repeating steps (e.g., `build_wall_footprints` after `wall_solids` is created) would void the candidate, as confirmed by the irreversible failure mechanism.  
- Skipping `resolve_door_positions` would leave `cut_openings` incomplete, as observed in the trajectory’s step 4.  

**Reservations:**  
- This sequence assumes the starting_stock includes all non-processed artifacts (e.g., `assembled_plan`). Variations with missing inputs may require adjustments.  
- The `publish` tool’s acceptance depends on all required outputs being present, as demonstrated in the terminal step.  

**Citation:** Trajectory R18 (FP03) confirms the sequence’s validity under the given conditions.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Wall Network Completion and Floor Slab Integration**

**Supported Rules:**  
1. **Sequential Dependency:** After assembling the plan (`assembled_plan`) and creating the wall network (`wall_network`), **`build_floor_slabs`** must be executed to generate `floor_slabs` before final publication.  
2. **Door Opening Integration:** The `cut_openings` tool (producing `walls_with_openings`) and `resolve_door_positions` (producing `door_positions`) are required to satisfy the target deliverable of "walls with all scheduled door openings."  
3. **Room Boundaries:** The `trace_rooms` tool (producing `room_boundaries`) is necessary to fully define the complete model, as it identifies enclosed rooms.  

**Applicability:**  
This sequence applies to work orders requiring a complete model with floors, walls, and door openings. The trajectory **R19** failed because these steps were omitted, leaving critical outputs missing.  

**Unresolved Cases:**  
- **Alternative Explanation:** If the target deliverable explicitly excludes door openings (e.g., a "walls-only" model), `cut_openings` and `resolve_door_positions` might be unnecessary. However, the task explicitly mandates "walls with all scheduled door openings," ruling this out in this instance.  
- **Untested Possibility:** The `calibrate_mosaic` tool (producing `metric_mosaic`) could theoretically replace `calibrate_east_sheet` and `calibrate_west_sheet`, but the trajectory’s success depends on the existing calibration steps.  

**Observations:**  
- **Confirmed:** The trajectory’s failure (publication rejection) directly correlates with missing outputs (`floor_slabs`, `walls_with_openings`, `door_positions`, `room_boundaries`).  
- **Ruled Out:** The absence of `build_floor_slabs` and related tools invalidates the complete model, confirming their necessity for the target deliverable.  

**Citation:** Trajectory `R19` (FP03) demonstrates that omitting these steps leads to rejection, establishing their critical role in the workflow.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill:  
**Sequence for Floor Slab Generation**  
To produce `floor_slabs`, first execute `weld_endpoints` to create `wall_network`, then `trace_rooms` to derive `room_boundaries`, and finally invoke `build_floor_slabs`. Publication is valid once `floor_slabs` is in the inventory.  

### Observations & Applicability:  
- **Supported by Trajectory R20**: The steps `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish` directly produced the required output `floor_slabs` with a successful task outcome (`task_success`: true).  
- **Dependencies Established**:  
  - `weld_endpoints` (produces `wall_network`) and `trace_rooms` (produces `room_boundaries`) are prerequisites for `build_floor_slabs`.  
  - `floor_slabs` is only generated after these intermediate steps.  
- **Rules Out Alternatives**:  
  - No other tool in the inventory (e.g., `calibrate_mosaic`, `cut_openings`, etc.) produces `floor_slabs` directly.  
  - Reordering steps (e.g., skipping `trace_rooms`) would leave `room_boundaries` missing, invalidating `build_floor_slabs`.  

### Unresolved Cases:  
- **Alternative Path**: If `room_boundaries` were derived from a different tool (e.g., `extract_wall_axes`), could `build_floor_slabs` still succeed? The evidence does not address this, so it remains untested.  
- **Edge Case**: If `wall_network` is missing, `build_floor_slabs` would fail, but this is already ruled out by the trajectory’s success.  

This skill applies to instances where `floor_slabs` is the target output and the starting inventory includes `assembled_plan`, `split_axes`, `wall_axes`, and calibrated fragments (`east_metric`, `west_metric`).
</trajectory_skill>