<trajectory_skill id="R01">


### Skill: Resolving Door Positions Requires Wall Network and Split Axes  
**Supported Rules**:  
- **Sequence Dependency**: `resolve_door_positions` requires prior completion of `split_intersections` and `weld_endpoints` to establish a valid wall network.  
- **Calibration Prerequisite**: `calibrate_mosaic` must precede wall-axis extraction to align fragments into a unified metric framework.  
- **Inventory Sufficiency**: Starting with `assembled_plan` and `source_sheets` allows bypassing east/west calibration steps, as the mosaic is already aligned.  

**Observations**:  
- Trajectory **R01** successfully resolved `door_positions` after `split_intersections`, `weld_endpoints`, and `extract_wall_axes`, confirming these steps are necessary.  
- The absence of failed steps or voided candidates in R01 rules out irreparable errors in this sequence.  

**Unresolved Cases**:  
- **Alternative Path**: Could `resolve_door_positions` be applied directly to `wall_solids` without axis splitting? The evidence does not test this, so it remains unproven.  
- **Tool Redundancy**: The role of `calibrate_east_sheet`/`calibrate_west_sheet` is untested here, as the trajectory used `calibrate_mosaic` instead.  

**Applicability**: Valid for workflows where `assembled_plan` and `source_sheets` are preexisting, avoiding fragment-specific calibration.
</trajectory_skill>

<trajectory_skill id="R02">


### Skill: **Cut Openings After Door Position Resolution and Wall Extrusion**

**Supported Rules:**  
1. **Dependency Chain:** To produce `walls_with_openings`, the steps `resolve_door_positions` (to generate `door_positions`) and `extrude_walls` (to generate `wall_solids`) must precede `cut_openings`.  
   - **Applicability:** This sequence is required when the target deliverable is `walls_with_openings`, as evidenced by the trajectory's failure to include `cut_openings` despite having `door_positions` and `wall_solids` in the inventory.  
   - **Observation:** In trajectory `R02`, `cut_openings` was omitted, leading to a rejected publication. The inventory at step 7 included `wall_solids` and `door_positions`, which are prerequisites for `cut_openings`.  

2. **Single-Missing-Step Failure:** The absence of `cut_openings` directly invalidated the deliverable, confirming its necessity.  
   - **Applicability:** This rule applies when `walls_with_openings` is the target, and `cut_openings` is not executed after resolving door positions and extruding walls.  
   - **Observation:** The trajectory’s final step (`publish`) failed because `walls_with_openings` was missing, despite all other required outputs (e.g., `wall_solids`, `door_positions`) being present.  

**Unresolved Cases:**  
- **Alternative Path:** Could `cut_openings` be bypassed if door positions were derived differently? The evidence does not rule this out, as the trajectory’s failure could stem from missing steps rather than incorrect order.  
- **Tool Reusability:** The `cut_openings` tool is single-use, so its omission in this instance does not preclude its necessity in other workflows.  

**Citations:**  
- Trajectory `R02` (steps 1–8) demonstrates the absence of `cut_openings` and the presence of prerequisites (`door_positions`, `wall_solids`).  
- The rejected publication confirms that `walls_with_openings` was not in the inventory, validating the necessity of `cut_openings` for the target deliverable.
</trajectory_skill>

<trajectory_skill id="R03">


### Skill: Sequential Processing for Floor Slab Generation  
**Supported Rules:**  
1. **Dependent Processing Order:** Building floor slabs (`build_floor_slabs`) requires prior completion of `trace_rooms` to identify room boundaries, `split_intersections` to prepare wall axes, and `weld_endpoints` to form a coherent wall network. This sequence was critical in trajectory R03, where `floor_slabs` was produced after these steps.  
2. **Inventory Dependency:** The starting stock (`assembled_plan`, `metric_mosaic`, `source_sheets`, `wall_axes`) enabled the workflow by providing foundational data, but additional steps (e.g., splitting intersections, welding endpoints) were necessary to derive room boundaries and wall networks.  

**Applicability:**  
This sequence applies when the target deliverable is `floor_slabs` and the starting inventory includes `assembled_plan`, `metric_mosaic`, and `wall_axes`. It assumes that room boundaries and wall networks must be explicitly derived from the plan, rather than relying on pre-existing data.  

**Unresolved Cases:**  
- **Alternative Path:** If room boundaries are already defined in the starting inventory (e.g., via a different tool), `trace_rooms` might be skipped. However, trajectory R03’s success depends on this step, so its necessity is context-specific.  
- **Tool Redundancy:** The role of `split_intersections` and `weld_endpoints` could vary; for example, `weld_endpoints` might be optional if wall networks are already complete. Trajectory R03’s steps suggest these tools are required, but this is not universally confirmed.  

**Citations:**  
- Trajectory R03 (steps 1–5) demonstrates that `build_floor_slabs` succeeds only after `split_intersections`, `weld_endpoints`, and `trace_rooms`.  
- The final `publish` action confirms `floor_slabs` as the deliverable, validating the sequence’s efficacy in this case.  

**Note:** This skill is provisional and applies only to scenarios with similar starting inventories and target outputs. Other workflows may require different steps or omit certain tools.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: **Floor Slab Construction as a Required Precondition for Model Completion**

#### **Established Observations**  
In trajectory **R04**, the work order failed at publication despite completing steps like `cut_openings`, `extrude_walls`, and `resolve_door_positions`. The required deliverable, `complete_model`, was not accepted, indicating missing components. The starting_stock included `assembled_plan`, `metric_mosaic`, and other intermediate outputs but **did not include `floor_slabs`**. The `build_floor_slabs` tool, which produces `floor_slabs`, was **never invoked** in the trajectory.  

#### **Distinguished Possibilities**  
- **Untested Possibility**: The failure might stem from an untested dependency, such as the need to calibrate fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or stitch sheets (`stitch_sheets`) before finalizing the model. However, the trajectory already included `assembled_plan` (implying `stitch_sheets` was completed).  
- **Evidence-Ruled-Out**: The absence of `floor_slabs` in the final inventory directly correlates with the publication rejection. Since `build_floor_slabs` was not executed, the model lacked a critical component (`floor_slabs`), which the target explicitly requires ("Deliver the room floors and walls...").  

#### **Applicability and Alternatives**  
This skill applies when the target explicitly includes "room floors" (e.g., `complete_model`). The evidence supports that `build_floor_slabs` must precede `publish` in such cases. However, **alternative explanations** remain:  
1. The `metric_mosaic` or `assembled_plan` might implicitly include floor data, but the trajectory’s failure suggests otherwise.  
2. The `floor_slabs` could be derived from other outputs (e.g., `wall_solids`), but no tool in the context explicitly links these.  

#### **Rule Summary**  
- **Rule**: If the target requires "room floors," invoke `build_floor_slabs` before `publish`.  
- **Applicability**: Valid for work orders with `complete_model` as the deliverable and `floor_slabs` absent from starting_stock.  
- **Unresolved**: Whether `floor_slabs` are redundant if `wall_solids` or `assembled_plan` already encode floor geometry.  

#### **Citation**  
Trajectory **R04** (FP10) demonstrates that omitting `build_floor_slabs` led to publication rejection, confirming its necessity.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Openings via Extrusion and Calibration  
**Supported Rule**:  
If `wall_solids` and `door_positions` are present in the inventory, apply `cut_openings` to produce `walls_with_openings`. This sequence is valid when the starting stock includes `door_positions` (as in this instance).  

**Applicability**:  
- **Required Inputs**: `wall_solids` (generated by `extrude_walls`) and `door_positions` (from starting stock).  
- **Sequence**: `build_wall_footprints` → `extrude_walls` → `cut_openings` → `publish`.  
- **Outcome**: Achieves the target deliverable `walls_with_openings` in trajectory R05.  

**Unresolved Cases**:  
- If `door_positions` are absent, `cut_openings` cannot proceed. Alternative tools (e.g., manual positioning) may be required, but this is untested.  
- The role of `wall_network` or `split_axes` in this workflow remains unspecified; their absence did not hinder success in this instance.  

**Observations**:  
- Trajectory R05 confirms that `cut_openings` succeeds when `door_positions` are pre-existing.  
- The order of operations (extrusion before openings) is critical; reversing steps would void the candidate (per tool rules).  

**Caveats**:  
- This rule is instance-specific. Other workflows may require additional steps (e.g., `resolve_door_positions` if `door_positions` are not in starting stock).  
- The absence of `inspect` calls in this trajectory does not invalidate the process, as all required outputs were confirmed in `available_outputs`.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill:  
**Rule:** To deliver floor slabs for enclosed rooms, the `build_floor_slabs` tool must be executed **after** constructing the wall network (`wall_network`) and **before** submission.  

**Applicability:**  
- **Supported by Observations:** The trajectory failed to produce `floor_slabs`, which is the required output for the work order. The available outputs after step 3 included `wall_network` but not `floor_slabs`, directly linking the missing step to the publication rejection.  
- **Untested Possibility:** The sequence might require additional steps (e.g., `trace_rooms` or `extrude_walls`) to define room boundaries or wall solids before floor slabs can be built. However, the evidence rules out the current trajectory’s steps (wall axes, splitting, welding) as sufficient for the deliverable.  
- **Alternative Explanation:** The `build_floor_slabs` tool might depend on unlisted inputs (e.g., room boundaries or elevation data) not captured in the trajectory, leaving its exact prerequisites unresolved.  

**Citation:**  
- Trajectory `R06` (FP10) failed due to missing `floor_slabs` at submission. The last confirmed inventory lacked this output, confirming the necessity of `build_floor_slabs` for task completion.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: Resolve Door Positions via `resolve_door_positions`  
**Supported Rule**: To deliver the required output `door_positions`, the tool `resolve_door_positions` must be executed **before** `publish`. This step locates scheduled openings in model coordinates, which is explicitly required by the work order's target.  

**Observations**:  
- The trajectory **R07** failed at `publish` because `door_positions` was absent from the inventory.  
- The steps executed (`split_intersections`, `weld_endpoints`, `trace_rooms`, `build_floor_slabs`) do not produce `door_positions`.  
- The tool `resolve_door_positions` (which generates `door_positions`) was **not called** in the sequence.  

**Untested Possibility**:  
- Could `door_positions` be derived from an alternative output (e.g., `walls_with_openings`)?  
  - **Evidence Rules Out**: `walls_with_openings` requires `cut_openings` (not in the trajectory), and the work order’s starting stock does not include it.  

**Applicability**:  
- This rule applies when the target deliverable explicitly requires `door_positions` (as in this instance).  
- **Unresolved Case**: If `resolve_door_positions` depends on unlisted inputs (e.g., `door_schedules`), further steps may be needed.  

**Citation**: Trajectory `R07` (outcome: `publication_rejected`) confirms the necessity of `resolve_door_positions` for success.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: Wall Footprint Construction and Its Prerequisites  
**Supported Rules:**  
- **Necessity of Wall Footprints:** `build_wall_footprints` is required to generate wall footprints, which are prerequisites for extruding walls (`extrude_walls`) and subsequent opening cuts (`cut_openings`).  
- **Dependency Chain:** `weld_endpoints` (producing `wall_network`) must precede `build_wall_footprints`, as the latter relies on a coherent wall network.  
- **Failure Indication:** In this instance, `build_wall_footprints` failed irreversibly, suggesting either incomplete prerequisites (e.g., unmet geometric conditions in `wall_network`) or tool-specific constraints not observed in prior steps.  

**Observations from Trajectory R08:**  
- Steps 1–5 successfully produced `wall_network` (via `weld_endpoints`) and other intermediates (`split_axes`, `wall_axes`).  
- Step 6 attempted `build_wall_footprints` but resulted in a `candidate_void`, ending the task. This rules out the possibility that `wall_network` alone suffices for wall footprints, implying additional unmet conditions (e.g., alignment, scale, or data completeness).  

**Unresolved Cases:**  
- **Alternative Prerequisites:** Could `assembled_plan` or `metric_mosaic` (calibration outputs) be implicit prerequisites for `build_wall_footprints`? The failure here does not confirm or deny this.  
- **Tool-Specific Failures:** The irreversible failure might stem from tool-specific errors (e.g., corrupted inputs) rather than missing steps, leaving ambiguity about whether the sequence is valid in other contexts.  

**Applicability:**  
This skill applies to workflows requiring wall footprints but should be used cautiously in cases where calibration (`calibrate_mosaic`) or assembly (`stitch_sheets`) outputs may influence downstream steps. Always verify intermediate outputs like `wall_network` before invoking `build_wall_footprints`.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Wall Extrusion and Opening Preparation Are Critical for Complete Model

**Supported Rules:**  
1. **Extrude Walls Before Openings:** To generate wall solids (`wall_solids`), the `extrude_walls` tool must be used prior to `cut_openings` to create `walls_with_openings`.  
   - **Applicability:** Required for any deliverable needing full-height walls with scheduled openings.  
   - **Evidence:** Trajectory R09 failed publication because `wall_solids` and `walls_with_openings` were missing from the inventory. These outputs are prerequisites for the `complete_model` deliverable.  

2. **Order of Operations Matters:** Tools like `trace_rooms` (`room_boundaries`) and `build_floor_slabs` (`floor_slabs`) can proceed independently but are insufficient without wall solids and openings.  
   - **Applicability:** Valid in cases where floor slabs and room boundaries are finalized but walls remain unextruded.  
   - **Evidence:** R09 included `floor_slabs` and `room_boundaries` but lacked wall solids, leading to rejection.  

**Unresolved Cases:**  
- **Alternative Explanation:** Could `metric_mosaic` or `assembled_plan` implicitly account for wall solids?  
  - **Rule Out:** The `metric_mosaic` (calibration of fragments) and `assembled_plan` (stitched sheets) do not replace the need for explicit wall solids (`wall_solids`) or openings (`walls_with_openings`).  
- **Untested Possibility:** Could `resolve_door_positions` (door_positions) suffice for openings without `cut_openings`?  
  - **Evidence Rules Out:** `door_positions` alone does not modify wall solids; `cut_openings` is required to create `walls_with_openings`.  

**Observations from R09:**  
- The trajectory successfully generated non-wall-related outputs (e.g., `room_boundaries`, `floor_slabs`) but omitted `extrude_walls` and `cut_openings`.  
- The publication rejection confirms that `wall_solids` and `walls_with_openings` are mandatory for the `complete_model` deliverable.  

**Conclusion:**  
This instance establishes that wall extrusion and opening preparation are indispensable steps. Future tasks must include `extrude_walls` followed by `cut_openings` to avoid publication failures.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rule**:  
To complete a floor-plan model, the following steps must be executed in this order:  
1. Resolve door positions (`resolve_door_positions`) to determine openings.  
2. Trace room boundaries (`trace_rooms`) to identify enclosed spaces.  
3. Build floor slabs (`build_floor_slabs`) and wall footprints (`build_wall_footprints`) for structural bases.  
4. Extrude walls into solids (`extrude_walls`) and cut openings (`cut_openings`) using resolved door positions.  
5. Publish the complete model (`publish`) once all components (floor slabs, walls with openings, room boundaries, and calibrated assemblies) are present.  

**Applicability**:  
This sequence applies when the starting inventory includes `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, and `wall_network`, and the target deliverable requires full-height walls with door openings.  

**Unresolved Cases**:  
- **Alternative Order**: The trajectory assumes `build_floor_slabs` precedes `build_wall_footprints`. While this works here, the evidence does not rule out swapping these steps in other instances (e.g., prioritizing walls first).  
- **Calibration Steps**: Tools like `calibrate_east_sheet` or `calibrate_west_sheet` are absent in this trajectory, suggesting they may not be required for this specific instance or could be redundant if `metric_mosaic` is already available.  

**Cited Observations**:  
- Trajectory R10 successfully completes the task by following this sequence, with all required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, `room_boundaries`) accumulating step-by-step.  
- The final `publish` action is valid only after all components are in the inventory, confirming the necessity of prior steps.  

**Note**: This rule is provisional and derived from a single successful trajectory. Variations in starting stock or deliverable requirements may necessitate adjustments.
</trajectory_skill>

<trajectory_skill id="R11">


### Skill: Floor Slab Construction Workflow  
**Supported Rules:**  
1. **Wall Network Formation:** `weld_endpoints` must precede `trace_rooms` to create a coherent wall network (`wall_network`) required for room boundary detection.  
2. **Room Boundary Identification:** `trace_rooms` depends on `wall_network` and produces `room_boundaries`, which are prerequisites for `build_floor_slabs`.  
3. **Floor Slab Generation:** `build_floor_slabs` requires `room_boundaries` and is the final step before submission.  
4. **Submission Condition:** `publish` can only be executed once `floor_slabs` is in the inventory.  

**Applicability:**  
This workflow applies when the starting stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`. The sequence ensures all intermediate outputs (e.g., `wall_network`, `room_boundaries`) are generated to fulfill the target deliverable (`floor_slabs`).  

**Unresolved Cases:**  
- **Alternative Path:** If `room_boundaries` were available independently (e.g., from `split_axes`), could `trace_rooms` be skipped? The evidence rules this out, as `split_axes` alone does not provide room enclosures.  
- **Tool Reordering:** Could `build_floor_slabs` be executed before `trace_rooms`? No, as `room_boundaries` is a required input for `build_floor_slabs`, and the trajectory confirms failure without it.  

**Cited Evidence:**  
- Trajectory `R11` confirms successful execution via `weld_endpoints → trace_rooms → build_floor_slabs → publish`.  
- Observations show `wall_network` and `room_boundaries` are critical intermediates.  
- No irreparable failures occurred, validating the sequence.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Sequential Processing for Wall Openings  
**Supported Rule:** To deliver *walls_with_openings*, the sequence **trace_rooms → build_wall_footprints → extrude_walls → cut_openings → publish** is valid under the recorded conditions. This chain leverages starting_stock artifacts like *assembled_plan*, *door_positions*, *wall_network*, and *wall_axes* to produce the required output.  

**Observations:**  
- **Step 1 (trace_rooms):** Produces *room_boundaries*, confirming room identification is prerequisite to wall modeling.  
- **Step 2 (build_wall_footprints):** Requires *wall_network* (from starting_stock) to generate *wall_footprints*, establishing dependency on prior wall connectivity.  
- **Step 3 (extrude_walls):** Uses *wall_footprints* to create *wall_solids*, linking 2D footprints to 3D solids.  
- **Step 4 (cut_openings):** Depends on *door_positions* (from starting_stock) and *wall_solids* to produce *walls_with_openings*, validating that openings are resolved after wall extrusion.  
- **Step 5 (publish):** Completes the order once all artifacts are available.  

**Unresolved Cases:**  
- Alternative sequences (e.g., using *split_axes* before *trace_rooms*) are untested but not ruled out.  
- The role of *metric_mosaic* and *source_sheets* in this trajectory remains unspecified.  

**Caveat:** This sequence works for FP10-R12 but does not guarantee success in all instances (e.g., cases with missing *wall_network* or altered dependencies).
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: Door Position Generation Dependency  
**Supported Rule**: To produce `door_positions`, the sequence `cut_openings` → `resolve_door_positions` is required.  
**Applicability**: This rule applies when the target output is `door_positions` and the inventory lacks `walls_with_openings` or `door_positions`.  
**Unresolved Cases**: If `walls_with_openings` is already present (e.g., via alternative workflows), `cut_openings` may be skipped, but this trajectory rules out such a scenario.  
**Evidence**:  
- Trajectory R13 failed to generate `door_positions` despite having `wall_solids` (step 5).  
- `cut_openings` and `resolve_door_positions` were omitted, confirming their necessity in this context.  
- The rejection of `publish` (step 6) directly links to the absence of `door_positions`.  
**Alternative Explanations**:  
- If `walls_with_openings` were pre-existing (not tested here), `resolve_door_positions` might suffice alone.  
- The absence of `door_positions` could also stem from missing `wall_solids` or calibration steps (e.g., `calibrate_east_sheet`), but this trajectory’s inventory includes `metric_mosaic` and `assembled_plan`, suggesting those are not the root cause.  

This skill highlights a conditional dependency but does not establish an absolute rule due to the single-case limitation.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Floor-Plan Completion Workflow  
**Supported Rules:**  
1. **Trace Rooms First:** `trace_rooms` must precede `build_floor_slabs` and `build_wall_footprints` to establish room boundaries and wall footprints.  
   - *Observation (R14, Step 1):* `room_boundaries` is generated before `floor_slabs` and `wall_footprints`, confirming room tracing as a prerequisite.  
2. **Sequential Wall Construction:** `build_wall_footprints` → `extrude_walls` → `cut_openings` is required to create wall solids with openings.  
   - *Observation (R14, Steps 3–5):* `wall_footprints` (Step 3) → `wall_solids` (Step 4) → `walls_with_openings` (Step 5) follows this sequence.  
3. **Final Publication Depends on All Artifacts:** `publish` requires `floor_slabs`, `walls_with_openings`, and `metric_mosaic` (from starting stock).  
   - *Observation (R14, Step 6):* `publish` succeeds only after all components are available.  

**Unresolved Cases:**  
- **Alternative Order for Floor Slabs:** Could `build_floor_slabs` be delayed until after walls? The evidence does not rule this out, as the trajectory assumes `floor_slabs` is built early.  
- **Dependency on `metric_mosaic`:** The starting stock includes `metric_mosaic`, but its role in the workflow is untested. It may or may not be critical for subsequent steps.  

**Caveats:**  
- This trajectory does not validate parallelism or reordering of independent steps (e.g., `split_intersections` or `calibrate_east_sheet`).  
- The success of `publish` does not confirm that all steps are strictly necessary; missing steps could still yield an incomplete model.  

**Applicability:**  
Use this workflow when starting stock includes `assembled_plan`, `door_positions`, `metric_mosaic`, `split_axes`, `wall_axes`, and `wall_network`. Avoid if any of these are absent or if alternative calibration steps (e.g., `calibrate_east_sheet`) are required.
</trajectory_skill>

<trajectory_skill id="R15">


### Skill: Floor Slab Construction Dependency  
**Supported Rule**: To satisfy the deliverable "floor_slabs," the `build_floor_slabs` tool must be executed **after** `extrude_walls` and **before** `publish`.  
- **Applicability**: This rule applies when the starting inventory lacks `floor_slabs` and the target requires them (e.g., "Deliver the floor slab for every enclosed room").  
- **Observations**:  
  - Trajectory `R15` failed because `floor_slabs` were absent from the inventory at submission.  
  - The sequence `trace_rooms → build_wall_footprints → extrude_walls` was completed, but `build_floor_slabs` was omitted.  
  - The `publish` tool explicitly requires `floor_slabs` as a prerequisite (implied by the rejection).  
- **Untested Possibility**: Could other tools (e.g., `calibrate_mosaic`) indirectly generate `floor_slabs`?  
  - **Evidence Rules Out**: No tool other than `build_floor_slabs` produces `floor_slabs` (per the tools list).  
- **Alternative Explanation**: If `floor_slabs` were already in the starting stock, this rule would not apply. However, the starting stock explicitly excludes `floor_slabs`.  

**Caveat**: A single trajectory cannot confirm this rule universally; further testing is required to validate edge cases (e.g., pre-existing `floor_slabs`).
</trajectory_skill>

<trajectory_skill id="R16">


### Skill: Wall Openings Workflow  
**Supported Rules**:  
1. **Cut Openings Dependency**: The output `walls_with_openings` requires the `cut_openings` tool, which is not executed in this trajectory. This step must follow `resolve_door_positions` to locate openings in model coordinates.  
2. **Wall Solids Requirement**: The `cut_openings` tool depends on `wall_solids` (produced by `extrude_walls`), which is missing from the trajectory. The existing `wall_footprints` (built via `build_wall_footprints`) are insufficient for this step.  
3. **Publication Condition**: The `publish` tool fails if `walls_with_openings` is not present in the inventory. This trajectory’s rejection confirms the necessity of this output.  

**Unresolved Cases**:  
- **Alternative Path**: Could `wall_footprints` alone suffice for `cut_openings`? The evidence rules this out, as `cut_openings` explicitly requires wall solids.  
- **Order of Operations**: Is `extrude_walls` mandatory before `resolve_door_positions`? The trajectory skips `extrude_walls`, leaving ambiguity about whether wall footprints are adequate for door positioning.  

**Trajectory ID**: R16 (Outcome: `publication_rejected`)  
**Observation**: Steps 1–7 produce `wall_network`, `door_positions`, and `room_boundaries` but omit `extrude_walls` and `cut_openings`, leaving the required output missing.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Cutting Openings is Mandatory After Door Position Resolution**

#### **Supported Rules**  
1. **Rule**: To produce a valid `complete_model`, the `cut_openings` tool must be executed **after** `resolve_door_positions` to generate `walls_with_openings`.  
   - **Applicability**: This rule applies when the target deliverable requires scheduled door openings in wall solids (e.g., `complete_model`).  
   - **Evidence**: In trajectory `R17`, the `publish` step failed because `walls_with_openings` was absent. The steps prior to publication included `resolve_door_positions` (step 3) but skipped `cut_openings`, which produces `walls_with_openings`. This directly links the absence of `walls_with_openings` to the publication rejection.  

2. **Rule**: The `complete_model` requires all intermediate outputs from earlier steps (e.g., `floor_slabs`, `wall_solids`, `room_boundaries`).  
   - **Applicability**: These outputs are prerequisites for the final deliverable, as confirmed by the inventory after step 7 (before publication).  
   - **Evidence**: The inventory at step 7 included `floor_slabs`, `wall_solids`, and `room_boundaries`, but the missing `walls_with_openings` invalidated the model.  

#### **Unresolved Cases**  
- **Untested Possibility**: Could other missing outputs (e.g., `wall_axes`, `split_axes`) have contributed to the rejection?  
  - **Analysis**: The inventory at step 7 included `wall_axes` and `split_axes`, which were already present in the starting stock. These are not required for `complete_model` (as per the trajectory’s success in prior steps). Thus, the rejection is attributable to `walls_with_openings` alone.  

- **Untested Possibility**: Could the `metric_mosaic` or `assembled_plan` have been incomplete?  
  - **Analysis**: The starting stock included `assembled_plan` and `metric_mosaic`, and these were not modified in subsequent steps. Their completeness is assumed, as no tools act on them post-initialization.  

#### **Key Distinction**  
- **Ruled Out**: The publication failure was **not** due to missing foundational outputs (e.g., `floor_slabs`, `wall_solids`). These were present, and the issue was explicitly tied to the absence of `walls_with_openings`.  
- **Untested**: Whether alternative workflows (e.g., using `calibrate_east_sheet`/`calibrate_west_sheet` for alignment) could bypass `cut_openings` is unverified.  

#### **Caveats**  
- A single trajectory (R17) cannot confirm an "always" rule. For example, `cut_openings` might be optional in cases where door openings are pre-defined in `wall_solids`.  
- The skill assumes that `walls_with_openings` is a mandatory artifact for `complete_model`, but this depends on the specific deliverable requirements.  

This skill is applicable to instances where door openings are explicitly required in the final model and where `cut_openings` is not already incorporated into earlier steps.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: Sequential Processing for Walls with Openings  
**Supported Rules**:  
1. **Build Wall Footprints First**: `build_wall_footprints` must precede `extrude_walls` to generate `wall_solids` (observed in trajectory R18, step 1–2).  
2. **Resolve Door Positions Before Cutting**: `resolve_door_positions` (step 3) is required to determine opening locations, which feeds into `cut_openings` (step 4) to produce `walls_with_openings`.  
3. **Dependence on Starting Stock**: The starting_stock includes `wall_network` and `split_axes`, but the trajectory prioritizes `build_wall_footprints` and `extrude_walls`, suggesting these steps are mandatory for this instance.  

**Applicability**:  
- Valid for instances requiring `walls_with_openings` where `wall_footprints` and `door_positions` are not preexisting.  
- Assumes `assembled_plan` and `metric_mosaic` (from starting_stock) are already calibrated for alignment.  

**Unresolved Cases**:  
- **Alternative Path**: Could `wall_solids` be generated without `build_wall_footprints` (e.g., using `wall_network`)? Trajectory R18’s success does not rule this out, as `wall_network` was present but unused.  
- **Order Flexibility**: Could `resolve_door_positions` be reordered before `extrude_walls`? The trajectory’s sequence is validated, but other orders might work in different contexts.  

**Citation**: Trajectory R18 (steps 1–5) confirms the sequence’s validity. A single example cannot establish universal rules, but this instance supports the necessity of `build_wall_footprints` and `resolve_door_positions` in this workflow.
</trajectory_skill>

<trajectory_skill id="R19">


### Skill: Sequential Construction of Floor and Wall Elements with Door Openings  
**Supported Rules:**  
1. **Floor Slabs and Wall Footprints Must Precede Wall Extrusion:**  
   - `build_floor_slabs` and `build_wall_footprints` must be executed before `extrude_walls` to generate `wall_solids`. This is evidenced by the trajectory (R19) where these steps are completed sequentially, and `wall_solids` appears in the inventory after `build_wall_footprints`.  
   - **Applicability:** Required for creating full-height walls (`wall_solids`) from footprints.  

2. **Door Position Resolution and Openings Require Wall Solids:**  
   - `resolve_door_positions` and `cut_openings` depend on `wall_solids` (produced by `extrude_walls`). In trajectory R19, `door_positions` and `walls_with_openings` are generated after `wall_solids` is available.  
   - **Applicability:** Necessary to incorporate door openings into walls.  

3. **Final Publication Requires All Components:**  
   - `publish` is valid only when `floor_slabs`, `wall_solids`, `walls_with_openings`, and other prerequisites (e.g., `assembled_plan`, `room_boundaries`) are present. Trajectory R19 confirms this, as publication succeeds after all required outputs are in the inventory.  

**Unresolved Cases:**  
- **Alternative Order for Wall Construction:** Could `extrude_walls` be executed without `build_wall_footprints`? The trajectory rules this out, but no evidence exists for alternative workflows.  
- **Dependency on Wall Network:** While `wall_network` is in starting_stock, its role in subsequent steps (e.g., `build_wall_footprints`) is not explicitly tested.  

**Citations:**  
- Trajectory R19 steps 1–5 demonstrate the sequence of operations and output dependencies.  
- Observations confirm that missing prerequisites (e.g., `wall_solids`) would block subsequent steps.  

**Limitations:**  
This skill applies to the specific instance (FP10) and assumes the starting_stock includes critical preconditions like `wall_network` and `metric_mosaic`. Other configurations may require adjustments.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill:  
**Sequence of Operations for Complete Model Assembly**  
To deliver a complete model with room floors and walls including scheduled door openings, the following steps are required in this order:  
1. **Build floor slabs** (`build_floor_slabs`) to generate `floor_slabs`.  
2. **Build wall footprints** (`build_wall_footprints`) to produce `wall_footprints`.  
3. **Extrude walls** (`extrude_walls`) to create `wall_solids`.  
4. **Cut openings** (`cut_openings`) using `door_positions` (already present in starting stock) to produce `walls_with_openings`.  
5. **Publish** the final model via `publish` when all artifacts (`floor_slabs`, `wall_solids`, `walls_with_openings`, etc.) are confirmed.  

---

### Observations & Applicability  
- **Established by R20 Trajectory**:  
  - The sequence of steps (steps 1–5 in trajectory R20) successfully produced the required `complete_model` without errors.  
  - Intermediate outputs like `wall_solids` and `walls_with_openings` were generated in order, confirming dependencies between operations.  
  - The presence of `door_positions` in starting stock validates that `cut_openings` can be executed without additional input.  

- **Untested Possibilities**:  
  - Could `build_wall_footprints` be omitted if `wall_network` (already in starting stock) suffices for extrusion?  
  - Could `cut_openings` be skipped if door openings are already modeled?  
  - Might alternative tool orders (e.g., `weld_endpoints` before `extrude_walls`) yield the same result?  

- **Ruled Out Cases**:  
  - Repeating steps (e.g., re-extruding walls) or missing prerequisites (e.g., no `door_positions`) would void the candidate, as seen in the rules.  
  - The trajectory confirms that `build_floor_slabs` and `extrude_walls` are critical for the final model, as their outputs are explicitly required.  

---

### Alternative Explanations  
- **Tool Redundancy**: The presence of `wall_network` in starting stock may imply that `build_wall_footprints` is not strictly necessary, but the trajectory’s success suggests it is part of the intended workflow.  
- **Input Dependency**: `cut_openings` relies on `door_positions`, which are already available, but this does not eliminate the possibility of alternative methods to locate openings.  
- **Order Flexibility**: While the trajectory enforces a specific sequence, the rules allow reordering of independent operations (e.g., `calibrate_east_sheet` or `stitch_sheets`), though these are not directly relevant to the final model.  

This skill is applicable to instances where starting stock includes `assembled_plan`, `door_positions`, `room_boundaries`, and `wall_network`, but further testing is needed to confirm alternative paths.
</trajectory_skill>