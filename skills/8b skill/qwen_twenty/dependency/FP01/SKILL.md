<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution Dependency Chain  
**Supported Rule**: To deliver `door_positions`, the sequence `calibrate_west_sheet → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions` is required. This chain ensures wall network alignment and fragment calibration before door placement.  

**Applicability**: Valid for trajectories with starting_stock including `east_metric` and `source_sheets`, and requiring `door_positions` as the target.  

**Unresolved Cases**:  
- **Alternative Path**: If `wall_solids` or `wall_footprints` are present, could `cut_openings` precede `resolve_door_positions`? (Not tested here.)  
- **Excluded Possibility**: `build_floor_slabs` or `trace_rooms` are unused; their inclusion would not affect door position resolution in this context.  

**Citation**: Trajectory `R01` (FP01) confirms this sequence works under the given conditions. A single success does not validate universal applicability, but rules out alternative tool usage (e.g., `cut_openings`) for this deliverable.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Building Floor Slabs Requires Sequential Wall and Room Analysis  
**Supported Rules**:  
1. **Calibration and Assembly**: To produce `floor_slabs`, the east and west fragments must first be calibrated (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitched into an assembled plan (`stitch_sheets`).  
2. **Wall Network Construction**: Wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and welded endpoints (`weld_endpoints`) are prerequisites for forming a coherent wall network (`wall_network`).  
3. **Room Boundaries**: Tracing rooms (`trace_rooms`) generates `room_boundaries`, which are required to build floor slabs (`build_floor_slabs`).  

**Observations**:  
- The trajectory successfully completes the task by following this sequence, confirming the necessity of each step.  
- The `floor_slabs` output is only produced after `room_boundaries` are traced, establishing a dependency.  

**Untested Possibilities**:  
- Could `trace_rooms` be omitted if room boundaries are inferred from other data? The evidence here rules this out, as `room_boundaries` is explicitly required.  
- Could wall network steps be skipped? The trajectory shows `wall_network` is a prerequisite for `floor_slabs`, but this may depend on specific instance rules.  

**Reservations**:  
- This sequence works for `FP01`, but alternative workflows (e.g., using `extrude_walls` before `trace_rooms`) might exist in other instances.  
- The role of `calibrate_mosaic` or `resolve_door_positions` is unresolved in this trajectory.  

**Applicability**: Valid for cases where `starting_stock` includes `source_sheets` and at least one metric fragment (e.g., `west_metric`).
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: **Floor Slabs Construction as a Required Precondition for Model Completion**

**Supported Rules:**  
1. **Mandatory Step:** The `build_floor_slabs` tool must be executed before attempting publication.  
   - *Applicability:* When the target deliverable requires "room floors and walls with all scheduled door openings," the absence of `floor_slabs` in the inventory invalidates the completeness of the model.  
   - *Evidence:* In trajectory R03, the `publish` step failed despite having `walls_with_openings` and other components, but `floor_slabs` was missing from the starting stock and not processed.  

2. **Order Dependency:** Certain operations (e.g., `cut_openings`, `extrude_walls`) depend on prior steps like `build_wall_footprints` and `weld_endpoints`, but **floor slabs are independent** and must be explicitly added.  
   - *Unresolved Case:* The trajectory did not test whether `floor_slabs` could be omitted in scenarios where floors are not required (e.g., non-residential structures).  

**Untested Possibility:**  
- The `build_floor_slabs` step might be optional in cases where the deliverable explicitly excludes floor components (e.g., "walls only"). However, the current instance’s target explicitly includes "room floors," making this possibility **context-specific**.  

**Evidence Rules Out:**  
- The failure of `publish` in R03 was directly tied to the absence of `floor_slabs`, not other missing steps (e.g., `calibrate_mosaic` or `trace_rooms`). This confirms that **floor slabs are a critical artifact** for the deliverable’s acceptance criteria.  

**Alternative Explanations:**  
- The `assembled_plan` or `metric_mosaic` might have been insufficient for validation, but the trajectory’s rejection occurred after all other required outputs (e.g., `walls_with_openings`) were present. This isolates `floor_slabs` as the sole missing component.  

**Caveat:** This rule applies to the instance’s specific target ("room floors and walls") and cannot be generalized to all cases.
</trajectory_skill>

<trajectory_skill id="R04">


### Skill: Wall Openings Require Extrusion and Door Positioning  
**Supported Rules:**  
1. **Extrusion is mandatory**: To produce `walls_with_openings`, the wall solids (`wall_solids`) must first be generated via `extrude_walls` from `wall_footprints`. The absence of `wall_solids` in the trajectory’s inventory (starting_stock includes `wall_footprints` but not `wall_solids`) rules out skipping extrusion.  
2. **Door positions are prerequisites**: `resolve_door_positions` (producing `door_positions`) is a required precursor to `cut_openings`, as openings depend on modeled door locations. The trajectory correctly included this step, but it was insufficient without extrusion.  
3. **Publication dependency**: `publish` requires all deliverable artifacts (`walls_with_openings`) to be present. The trajectory failed because `walls_with_openings` was never generated.  

**Unresolved Cases:**  
- **Alternative path**: Could `cut_openings` operate on `wall_network` instead of `wall_solids`? The evidence does not confirm or deny this, as the trajectory did not test it.  
- **Tool order ambiguity**: Could `trace_rooms` or `split_intersections` influence the outcome? The trajectory’s steps do not isolate these dependencies.  

**Observations from Trajectory R04:**  
- The trajectory included `resolve_door_positions` and `build_floor_slabs` but omitted `extrude_walls` and `cut_openings`.  
- The `publish` step failed because `walls_with_openings` was absent, confirming that extrusion and cutting are critical.  

**Applicability:** This skill applies to instances where `wall_footprints` are present but `wall_solids` are not, and the target output is `walls_with_openings`.
</trajectory_skill>

<trajectory_skill id="R05">


### Skill: Wall Openings Workflow  
**Supported Rule:** To produce `walls_with_openings`, the sequence `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` is required. This order ensures wall solids are generated before openings are scheduled (via door positions) and cut.  

**Applicability:** Valid for instances where `walls_with_openings` is the target output and starting_stock includes `assembled_plan`, `wall_axes`, `split_axes`, and `room_boundaries` (as in trajectory R05).  

**Unresolved Cases:**  
- **Alternative Path:** If `door_positions` are pre-existing or derived from other methods (e.g., `wall_network`), could `resolve_door_positions` be skipped? **Evidence Rules Out:** Trajectory R05 explicitly uses `resolve_door_positions` after `extrude_walls`, implying dependency on scheduled openings derived from door data.  
- **Order Flexibility:** Could `build_wall_footprints` be omitted if `wall_solids` are already available? **Evidence Rules Out:** Starting_stock in R05 includes `wall_network` but not `wall_solids`, requiring `extrude_walls` to generate them.  

**Caveat:** This sequence is provisional and derived from a single successful trajectory. Other workflows may exist under different conditions (e.g., pre-existing `wall_solids` or alternative opening definitions).
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Floor Slab Construction Dependency**

**Supported Rule:**  
To fulfill the deliverable "floor_slabs," the tool `build_floor_slabs` must be executed **after** obtaining valid room boundaries or wall networks. This step is critical and cannot be omitted, as evidenced by the rejection of the final publication in trajectory R06.

**Applicability:**  
This rule applies when the target output `floor_slabs` is required, and the inventory lacks this artifact. The trajectory demonstrates that prior steps (e.g., calibrating sheets, stitching, extracting axes) do not inherently produce `floor_slabs`, necessitating explicit use of `build_floor_slabs`.

**Unresolved Cases:**  
- **Alternative Path:** Could `floor_slabs` be derived indirectly (e.g., via `wall_solids` or `room_boundaries`)? The evidence rules this out, as no tool in the workflow produces `floor_slabs` without explicitly invoking `build_floor_slabs`.  
- **Missing Precondition:** The trajectory does not include `trace_rooms` or `weld_endpoints`, which might generate prerequisites for `build_floor_slabs`. However, the failure in R06 is attributed to the absence of `floor_slabs`, not missing inputs, implying these steps may be optional or redundant in this context.  

**Citation:**  
Trajectory R06's publication rejection (step 4) confirms that `floor_slabs` was absent from the inventory, despite completing steps involving `stitch_sheets`, `extract_wall_axes`, and `calibrate_west_sheet`. This establishes that `build_floor_slabs` is a mandatory step not executed in this instance.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: Resolving Door Positions Requires Wall Openings Data  
**Supported Rule**: To produce `door_positions`, the tool `resolve_door_positions` must be applied after obtaining `walls_with_openings` (or equivalent wall data with openings).  
**Applicability**: This rule applies when the target output is `door_positions` and the inventory lacks `walls_with_openings`.  
**Unresolved Case**: The trajectory omitted `cut_openings` or `extrude_walls`, which are prerequisites for `walls_with_openings`. Without these, `resolve_door_positions` cannot execute.  
**Evidence**:  
- Trajectory `R07` failed to generate `door_positions` because `resolve_door_positions` was never called (Step 5 used `publish` directly).  
- `walls_with_openings` was not in the final inventory, indicating missing prior steps.  
**Alternative Explanation**: If `walls_with_openings` were already present via an unlogged step or starting stock, `resolve_door_positions` might have succeeded. However, the recorded inventory does not include it.  
**Citation**: Trajectory `R07` (steps 1–5), where `door_positions` was absent at submission.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: Wall Extrusion and Opening Cuts Are Required for Complete Model  
**Supported Rules**:  
1. **Extrude Walls First**: To generate `wall_solids` (required for `cut_openings`), the `extrude_walls` tool must be used before `cut_openings`.  
   - **Applicability**: Missing in trajectory R08 (steps 1–7 omitted `extrude_walls`).  
   - **Observation**: Trajectory R08 failed publication without `wall_solids` or `walls_with_openings` (outputs not listed in final inventory).  

2. **Door Position Resolution Depends on Wall Solids**: `resolve_door_positions` (step 5) requires `wall_solids` to map openings.  
   - **Applicability**: Valid only if `wall_solids` exists.  
   - **Observation**: Trajectory R08 used `resolve_door_positions` before `extrude_walls`, violating dependency.  

**Unresolved Cases**:  
- **Alternative Path**: Could `stitch_sheets` or `calibrate_mosaic` substitute for `extrude_walls`?  
  - **Evidence Rules Out**: No tool besides `extrude_walls` produces `wall_solids` (required for `cut_openings`).  
- **Floor Slabs Alone**: `build_floor_slabs` (step 7) is insufficient without walls.  
  - **Evidence Rules Out**: Final inventory lacked `walls_with_openings`, a prerequisite for `complete_model`.  

**Provisional Conclusion**:  
Trajectory R08 failed due to omitted `extrude_walls` and `cut_openings`, not due to floor slab construction. A valid workflow must include:  
1. `stitch_sheets` → 2. `extract_wall_axes` → 3. `split_intersections` → 4. `weld_endpoints` → 5. `extrude_walls` → 6. `cut_openings` → 7. `build_floor_slabs` → 8. `publish`.  

**Citation**: Trajectory R08 (steps 1–7), observation of missing `wall_solids` and `walls_with_openings` in final inventory.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rules**:  
1. **Wall Construction Hierarchy**:  
   - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` must occur in sequence to generate `walls_with_openings`.  
   - **Observation**: Trajectory R09 confirms this chain (steps 1–4), producing `walls_with_openings` as a prerequisite for room tracing and floor slabs.  

2. **Room and Floor Integration**:  
   - `trace_rooms` (step 5) and `build_floor_slabs` (step 6) depend on prior wall and door processing.  
   - **Observation**: These steps are executed after `walls_with_openings`, ensuring room boundaries and floor slabs align with structural elements.  

3. **Final Publication Dependency**:  
   - `publish` requires all artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) to be present.  
   - **Observation**: Trajectory R09’s successful publication (step 7) validates this dependency.  

**Unresolved Cases**:  
- **Alternative Order**: Could `build_floor_slabs` precede `trace_rooms`? The trajectory does not test this, but the evidence rules out skipping `trace_rooms` if room boundaries are required for floor slab alignment.  
- **Calibration Omission**: The starting stock includes `east_metric` and `west_metric` but no calibration tools (`calibrate_east_sheet`, etc.). This may indicate pre-calibrated fragments, but the absence of `metric_mosaic` suggests stitching or calibration is not required here.  

**Applicability**: This sequence applies when starting stock includes `assembled_plan`, `split_axes`, `wall_network`, and calibrated fragments (`east_metric`, `west_metric`). If these are absent, additional steps (e.g., `stitch_sheets`, `calibrate_mosaic`) may be needed.  

**Citation**: Trajectory R09 (steps 1–7) establishes this workflow as valid under the given conditions.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill:  
**Sequence of Operations for Complete Model Assembly**  
In this instance, the trajectory establishes that the following steps are sufficient to achieve the target deliverable (`complete_model`):  
1. **Extrude walls** (`extrude_walls`) to generate `wall_solids`.  
2. **Resolve door positions** (`resolve_door_positions`) to produce `door_positions`.  
3. **Cut openings** (`cut_openings`) using `door_positions` to create `walls_with_openings`.  
4. **Trace rooms** (`trace_rooms`) to derive `room_boundaries`.  
5. **Build floor slabs** (`build_floor_slabs`) to produce `floor_slabs`.  
6. **Publish** (`publish`) the final model once all required outputs (`walls_with_openings`, `floor_slabs`, `room_boundaries`, etc.) are confirmed.  

**Observations Establish:**  
- The sequence of operations successfully generates all required outputs without conflicts, as evidenced by the `available_outputs` list after each step.  
- The `assembled_plan` (from `starting_stock`) and pre-existing metrics (`east_metric`, `west_metric`) likely obviate the need for additional calibration steps (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`, `stitch_sheets`), though this remains untested.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** The absence of calibration steps in this trajectory does not confirm that they are always unnecessary. For example, if `assembled_plan` required stitching or metric alignment, those tools might still be needed in other instances.  
- **Ruled Out:** Repeating steps (e.g., `extrude_walls` after `wall_solids` is already present) or omitting critical dependencies (e.g., `wall_solids` for `cut_openings`) would void the candidate, as seen in the irreversible failure rule.  

**Alternative Explanations:**  
- The presence of `wall_network` and `split_axes` in `starting_stock` might allow skipping `extract_wall_axes` or `weld_endpoints`, but their absence in the final `available_outputs` suggests these steps were not required here.  
- The success of this trajectory does not preclude other valid sequences (e.g., using `calibrate_mosaic` instead of `stitch_sheets`), but such alternatives remain unexplored.  

**Applicability:**  
This skill applies specifically to cases where `assembled_plan`, `wall_network`, and pre-calibrated metrics (`east_metric`, `west_metric`) are available in `starting_stock`, reducing the need for additional calibration. It does not generalize to scenarios lacking these artifacts.
</trajectory_skill>

<trajectory_skill id="R11">


### Skill: Wall Openings Require Extrusion and Cutting  
**Supported Rules:**  
1. **Extrusion Precedes Openings:** To produce `walls_with_openings`, the intermediate output `wall_solids` must first be generated via `extrude_walls`.  
2. **Calibration and Stitching Are Independent:** Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching sheets (`stitch_sheets`) are part of plan assembly and do not contribute to wall solids or openings.  

**Applicability:**  
- **Required for Success:** The trajectory failed because `walls_with_openings` was missing. This output depends on `extrude_walls` and `cut_openings`, which were not executed.  
- **Order Matters:** `extrude_walls` must precede `cut_openings` (as `cut_openings` requires `wall_solids` as input).  

**Unresolved Cases:**  
- **Alternative Path:** If `wall_solids` were already present in `starting_stock`, `cut_openings` could be applied directly. However, the evidence shows `wall_solids` was not available.  
- **Untested Possibility:** Could `resolve_door_positions` or `split_intersections` indirectly enable openings? No, as these tools handle door placement or axis splitting, not wall modification.  

**Citation:**  
- Trajectory `R11` (FP01) failed due to missing `walls_with_openings` (step 4). The available outputs after step 3 included only `assembled_plan`, `east_metric`, `source_sheets`, and `west_metric`, excluding `wall_solids` and `cut_openings`.  

**Action Guidance:**  
Ensure `extrude_walls` and `cut_openings` are executed before submission. Verify `wall_solids` exists in inventory before applying `cut_openings`.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Building Floor Slabs Requires Traced Room Boundaries and Valid Wall Network

**Supported Rules:**  
1. **Room Boundaries Dependency:** `build_floor_slabs` requires `room_boundaries` as input, which are generated by `trace_rooms`. This is evidenced by the trajectory where `trace_rooms` (step 5) precedes `build_floor_slabs` (step 6), and both outputs are confirmed in the inventory.  
2. **Wall Network Prerequisite:** A valid `wall_network` (produced by `weld_endpoints` in step 4) is necessary for `trace_rooms` to function. The trajectory confirms `wall_network` is available before `trace_rooms` is executed.  
3. **Sequential Processing Order:** The steps must follow: `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`. Deviating from this order (e.g., skipping `split_intersections`) would void the candidate, as seen in the trajectory's irreversible failure handling.  

**Unresolved Cases:**  
- **Alternative Room Boundary Methods:** While `trace_rooms` is used here, other tools (e.g., `extract_wall_axes` or `split_intersections`) might hypothetically generate room boundaries, but the evidence does not test this.  
- **Direct Floor Slab Construction:** The trajectory does not explore building `floor_slabs` without `room_boundaries`, so this remains an untested possibility.  

**Observations:**  
- The trajectory successfully completes the work order by fulfilling the required `floor_slabs` output, confirming the validity of the established sequence.  
- The absence of calibration steps (`calibrate_east_sheet`, etc.) in the trajectory suggests they are not critical for this instance, though their role in other contexts remains unspecified.  

**Applicability:**  
This skill applies to instances where the starting stock includes `source_sheets` and calibrated fragments (`east_metric`, `west_metric`), and the target is to produce `floor_slabs` via traced room boundaries.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: Door Position Resolution Dependency  
**Supported Rule:**  
To deliver `door_positions`, the tool `resolve_door_positions` must be executed **before** `publish`, as it generates the required output. This is inferred from the trajectory's failure to include this step, resulting in a missing artifact during submission.  

**Applicability:**  
This rule applies when the target deliverable requires `door_positions` and the inventory lacks it despite having intermediate outputs like `wall_network` or `assembled_plan`.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `resolve_door_positions` depend on other outputs (e.g., `wall_solids` or `split_axes`) not present in the starting stock?  
- **Evidence Rules Out:** The trajectory’s failure confirms that omitting `resolve_door_positions` directly causes a publication rejection, independent of other steps.  

**Trajectory Reference:**  
- **ID R13** shows `publish` was called without `door_positions`, leading to rejection.  
- **Observation:** Available outputs after Step 4 included `wall_network` but not `door_positions`, confirming the missing step.  

**Alternative Explanations:**  
- If `resolve_door_positions` were redundant (e.g., derivable from `assembled_plan`), the trajectory might have succeeded without it. However, the explicit requirement for `door_positions` in the work order rules this out.
</trajectory_skill>

<trajectory_skill id="R14">


### Skill: Sequential Processing for Walls with Openings  
**Supported Rules**:  
1. **Dependent Order**: To produce `walls_with_openings`, the following steps must be executed in sequence:  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
   - This sequence ensures wall axes are structured, endpoints are joined into a network, footprints are built, walls are extruded, door positions are resolved, and openings are cut.  

2. **Inventory Dependency**: Starting stock (`assembled_plan`, `east_metric`, `source_sheets`, `west_metric`) enables calibration and assembly but does not directly contribute to `walls_with_openings`. Intermediate outputs (e.g., `wall_network`, `wall_solids`, `door_positions`) are critical for final processing.  

**Unresolved Cases**:  
- **Alternative Paths**: Could `resolve_door_positions` be executed before `extrude_walls`? The evidence rules this out, as `wall_solids` (required for `cut_openings`) depend on `extrude_walls`.  
- **Tool Redundancy**: Is `build_wall_footprints` always necessary? The trajectory assumes it is, but a different workflow might bypass it if footprints are derived elsewhere.  

**Observations**:  
- Trajectory R14 successfully completes all steps, confirming the sequence’s validity.  
- `cut_openings` (step 7) directly produces the target output `walls_with_openings`, confirming it is the final required action.  

**Caveats**:  
- A single successful trajectory does not confirm this sequence is universally optimal. Other workflows might exist under different constraints (e.g., pre-existing wall solids).  
- The reliance on `resolve_door_positions` assumes scheduled openings are defined in the model; alternative scenarios with implicit door placement might differ.
</trajectory_skill>

<trajectory_skill id="R15">


### Skill: Build Floor Slabs When Wall Solids Are Available  
**Supported Rule**: The `build_floor_slabs` tool must be executed after `wall_solids` are generated to produce the required `floor_slabs` output.  
**Applicability**: Valid when `wall_solids` exist in the inventory and `floor_slabs` are not yet present.  
**Observations**:  
- Trajectory R15 failed to include `build_floor_slabs`, despite having `wall_solids` (step 4). The final submission lacked `floor_slabs`, which was the required output.  
- The `publish` tool was called prematurely, as `floor_slabs` were not generated.  
**Unresolved Case**: Whether `floor_slabs` could be derived from other outputs (e.g., `wall_network` or `assembled_plan`) is untested. The evidence rules out alternative pathways in this instance.  
**Citation**: Trajectory R15 (steps 1–6), where `wall_solids` were present but `build_floor_slabs` was omitted.
</trajectory_skill>

<trajectory_skill id="R16">


### Skill: Resolving Door Positions Requires Splitting Wall Axes and Welding Endpoints  
**Supported Rules**:  
1. **Sequence Dependency**: To resolve door positions (`door_positions`), the wall axes must first be split at intersections (`split_intersections`) to create `split_axes`, and coincident endpoints must be welded into a wall network (`weld_endpoints`). This sequence ensures accurate alignment of openings with the wall structure.  
   - **Applicability**: Valid when `wall_axes` and `source_sheets` are in the inventory, and the target output is `door_positions`.  
   - **Evidence**: Trajectory `R16` successfully generated `door_positions` after `split_intersections` (step 1) and `weld_endpoints` (step 2).  

2. **Inventory Prerequisite**: The `assembled_plan` and calibrated fragments (`east_metric`, `west_metric`) must be present to validate the wall network before resolving door positions.  
   - **Applicability**: Required for cross-referencing fragment alignment.  

**Unresolved Cases**:  
- **Alternative Path**: Could `door_positions` be resolved without splitting intersections (e.g., using raw `wall_axes`)? The evidence in `R16` rules this out, as `split_axes` was explicitly used. However, other trajectories might test this possibility.  
- **Missing Inputs**: If `split_axes` or `wall_network` is absent, resolving door positions fails. This is a general rule inferred from the single example.  

**Citations**:  
- Trajectory `R16` (steps 1–3) demonstrates the necessity of `split_intersections` → `weld_endpoints` → `resolve_door_positions`.  
- The terminal `publication_accepted` confirms `door_positions` as the deliverable.  

**Note**: This skill applies to instances with fragmented plans requiring alignment (`assembled_plan`) and calibrated metrics (`east_metric`, `west_metric`).
</trajectory_skill>

<trajectory_skill id="R17">


### Skill: **Necessary Processing Sequence for Wall Openings**  
**Supported Rule**: To produce `walls_with_openings`, the steps `extrude_walls` and `resolve_door_positions` must precede `cut_openings`.  
**Applicability**: This rule applies when the target deliverable requires scheduled openings in wall solids, and the inventory lacks `walls_with_openings` or `door_positions`.  

**Observations**:  
- Trajectory R17 failed to publish because `walls_with_openings` was never generated. The available outputs included `split_axes`, `wall_axes`, and `assembled_plan`, but critical prerequisites like `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) were missing.  
- The `cut_openings` tool, which produces `walls_with_openings`, was not executed in this trajectory.  

**Ruled Out**:  
- Skipping `extrude_walls` and `resolve_door_positions` prevents `cut_openings` from completing, as these steps provide the wall solids and door positions required for openings.  

**Untested Possibility**:  
- Could `resolve_door_positions` be executed before `extrude_walls`? The evidence does not confirm or deny this, as the trajectory did not attempt such an order.  

**Preserved Alternative**:  
- If `wall_solids` were already present from an external source, `resolve_door_positions` and `cut_openings` might proceed without `extrude_walls`. However, this scenario is not validated by the recorded trajectory.  

**Citation**: Trajectory R17 (FP01) demonstrates that omitting `extrude_walls` and `resolve_door_positions` leads to a failed publication, confirming their necessity in the sequence.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Wall Openings Workflow  
**Supported Rules:**  
1. **Dependency Chain for `walls_with_openings`:**  
   - `cut_openings` requires `door_positions` and `wall_solids`.  
   - `door_positions` is resolved via `resolve_door_positions`, which depends on `wall_solids` (produced by `extrude_walls`).  
   - `extrude_walls` requires `wall_footprints` (produced by `build_wall_footprints`), which depends on `wall_network` (produced by `weld_endpoints` and `split_intersections`).  
   - `split_intersections` and `weld_endpoints` are prerequisites for forming `wall_network`, enabling accurate wall extrusion.  

2. **Order Sensitivity:**  
   - `resolve_door_positions` must occur **after** `extrude_walls` to ensure `wall_solids` are available for door placement.  
   - `cut_openings` must be performed **after** `resolve_door_positions` to align openings with door coordinates.  

**Unresolved Cases:**  
- **Alternative Path:** Could `resolve_door_positions` use `wall_axes` (from starting stock) instead of `wall_solids`? The evidence rules this out in this instance, as `wall_solids` were explicitly used.  
- **Tool Redundancy:** Could `split_intersections` or `weld_endpoints` be omitted if `wall_network` is inferred from `wall_axes`? The trajectory shows these steps were critical for forming `wall_network`, so their omission would void the workflow.  

**Observations:**  
- Trajectory `R18` successfully achieved `walls_with_openings` by following the above chain, confirming the dependency rules.  
- No irreversible failures occurred, validating the sequence.  

**Applicability:**  
This skill applies to instances requiring wall openings where `wall_solids` and `door_positions` are prerequisites. It assumes starting stock includes `wall_axes` or similar data for network construction.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Assembling and Structuring the Plan  
**Supported Rules**:  
1. **Stitching Sheets and Calibrating Fragments** is required to create an `assembled_plan` and calibrate metrics (`east_metric`, `west_metric`).  
2. **Extracting Wall Axes** and **Splitting Intersections** are necessary to generate `wall_axes`, `split_axes`, and eventually a `wall_network`.  
3. **Welding Endpoints** produces a `wall_network`, which is a prerequisite for further wall processing (e.g., extrusion or opening cuts).  

**Applicability**:  
- These steps are valid for creating a structured plan but **do not suffice** for the final deliverable (`complete_model`).  
- The workflow assumes that **floor slabs** (`floor_slabs`) and **walls with openings** (`walls_with_openings`) are required but were not generated in this trajectory.  

**Unresolved Cases**:  
- **Untested Possibility**: Whether `build_floor_slabs` and `cut_openings` are mandatory for the target deliverable.  
- **Evidence Rules Out**: The absence of `floor_slabs` or `walls_with_openings` in the final inventory directly caused the publication rejection (step 6).  

**Preserved Alternatives**:  
- The sequence `stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints` is valid but incomplete.  
- The need for `resolve_door_positions` and `extrude_walls` remains unconfirmed but likely required for a complete model.  

**Citation**: Trajectory `R19` (steps 1–6) confirms the necessity of assembling and structuring the plan but fails to include critical downstream steps.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor Slab Construction Workflow  
**Supported Rule**: To deliver `floor_slabs`, the sequence **weld_endpoints → trace_rooms → build_floor_slabs** is required.  
- **Observations from Trajectory R20**:  
  - `weld_endpoints` produces `wall_network`, which is a prerequisite for `trace_rooms` to generate `room_boundaries`.  
  - `build_floor_slabs` depends on `room_boundaries` (from `trace_rooms`) and `wall_network` (from `weld_endpoints`).  
  - The workflow successfully completes with `floor_slabs` as the final output.  

**Untested Possibility**:  
- Could `room_boundaries` be derived without `trace_rooms` (e.g., via `assembled_plan` or `split_axes`)? The evidence does not rule this out, as `assembled_plan` and `split_axes` were available in the starting stock but not utilized in this trajectory.  

**Applicability**:  
- Valid only if `wall_network` and `room_boundaries` are explicitly required for `build_floor_slabs`.  
- Assumes `trace_rooms` is the sole method for generating `room_boundaries` in this instance.  

**Reservations**:  
- Alternative pathways for deriving `room_boundaries` remain unexplored.  
- The role of `assembled_plan`, `east_metric`, and `west_metric` in this workflow is unresolved.  

**Citation**: Trajectory ID `R20` confirms the sequence’s efficacy under the recorded conditions.
</trajectory_skill>