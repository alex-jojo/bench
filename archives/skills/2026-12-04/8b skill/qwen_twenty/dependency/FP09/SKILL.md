<trajectory_skill id="R01">


### Skill: Door Position Resolution via Sheet Calibration and Wall Network Construction  
**Supported Rules:**  
1. **Calibration Requirement:** If the starting inventory includes `east_metric` but not `west_metric`, calibrate the west fragment (`calibrate_west_sheet`) to produce `west_metric` before stitching sheets.  
2. **Sheet Stitching:** `stitch_sheets` requires both `east_metric` and `west_metric` to generate `assembled_plan`, which is a prerequisite for subsequent wall analysis.  
3. **Wall Network Dependency:** To resolve door positions (`resolve_door_positions`), the wall network (`wall_network`) must first be created via `extract_wall_axes`, `split_intersections`, and `weld_endpoints`.  

**Applicability:**  
This sequence is valid when the target deliverable is `door_positions`, and the starting inventory includes `east_metric` and `source_sheets` but lacks `west_metric`. The steps ensure alignment of fragments, extraction of wall geometry, and precise door placement.  

**Unresolved Cases:**  
- **Alternative Path:** If both `east_metric` and `west_metric` are already present, `calibrate_west_sheet` may be skipped.  
- **Missing Intermediate Outputs:** If `wall_axes` or `split_axes` are absent, `resolve_door_positions` cannot proceed, though this was not tested in the example.  
- **Non-Standard Fragments:** If the supplied drawing fragments differ in scale or orientation, calibration steps might require adjustment.  

**Citations:**  
- Trajectory `R01` demonstrates successful resolution of `door_positions` via the outlined steps.  
- Observations confirm that `calibrate_west_sheet` and `stitch_sheets` were critical for aligning fragments.  
- The absence of irreversible failures in steps 1–7 validates the sequence as a viable path.  

**Note:** This skill is provisional and applies only to the recorded conditions. Alternative workflows may exist under different starting inventories or constraints.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Floor Slab Construction Workflow  
**Supported Rules**:  
1. **Calibration and Assembly**: To generate `floor_slabs`, the east fragment must first be calibrated (`calibrate_east_sheet`) and stitched with the west fragment (`stitch_sheets`) to produce an `assembled_plan`. This establishes a unified coordinate system for subsequent operations.  
2. **Wall Network Formation**: Extracting wall axes (`extract_wall_axes`), splitting intersections (`split_intersections`), and welding endpoints (`weld_endpoints`) are required to create a coherent `wall_network`, which is prerequisites for identifying room boundaries.  
3. **Room Boundaries and Slab Generation**: Tracing rooms (`trace_rooms`) produces `room_boundaries`, which directly enables `build_floor_slabs` to generate the final deliverable.  

**Applicability**:  
- This sequence is valid for instances where the starting stock includes `source_sheets` and `west_metric`, and the east fragment requires calibration.  
- The `publish` tool can only be used after `floor_slabs` is confirmed in the inventory.  

**Unresolved Cases**:  
- **Alternative Paths**: If the starting stock already includes a calibrated east fragment or an assembled plan, steps like `calibrate_east_sheet` or `stitch_sheets` might be skipped. However, this trajectory rules out such shortcuts for the recorded conditions.  
- **Missing Inputs**: If `west_metric` is absent, the `stitch_sheets` step would fail, but this is not tested in the provided example.  

**Cited Evidence**:  
- Trajectory `R02` (FP09) demonstrates the sequence’s success, with all steps completing without irreversible failures.  
- The final `publish` action confirms `floor_slabs` as the sole required output, validating the workflow’s completeness.  

**Note**: This skill is instance-specific and cannot generalize to all scenarios. Other workflows may exist depending on starting stock or tool availability.
</trajectory_skill>

<trajectory_skill id="R03">


### Skill: **Mandatory Floor Slab Construction for Complete Model**  
**Applicability**: When the target deliverable requires "room floors and walls with scheduled door openings," the output `floor_slabs` must be generated via `build_floor_slabs` before publication.  

**Observations**:  
- The trajectory failed at `publish` despite having `walls_with_openings`, `wall_solids`, and other wall-related outputs.  
- The starting stock and intermediate steps lacked `floor_slabs`, which are explicitly required by the work order's target.  
- The absence of `floor_slabs` in the final inventory (`available_outputs` before publication) directly correlates with the rejected submission.  

**Untested Possibility**:  
- The `complete_model` might require additional steps (e.g., calibrating mosaic or stitching sheets), but the evidence rules out the possibility of success without `floor_slabs`.  

**Alternative Explanations**:  
- The `publish` tool might depend on `metric_mosaic` (from `calibrate_mosaic`) or `assembled_plan` (already present), but the critical missing component is `floor_slabs`.  
- The failure could also stem from unaccounted resource constraints (e.g., work units), but the trajectory’s remaining work units (7) suggest this is unlikely.  

**Trajectory Reference**:  
- **R03** (FP09): The missing `floor_slabs` in `available_outputs` before publication confirms the necessity of `build_floor_slabs` for the deliverable.
</trajectory_skill>

<trajectory_skill id="R04">


### Skill: **Extrude Walls Before Cutting Openings**  
**Supported Rule**: To produce `walls_with_openings`, the intermediate output `wall_solids` (from `extrude_walls`) must be generated before applying `cut_openings`. This is inferred from the failure of trajectory R04, where `walls_with_openings` was absent at publication, despite `door_positions` and other artifacts being present.  

**Observations**:  
- Trajectory R04 failed to produce `walls_with_openings` because `extrude_walls` (which generates `wall_solids`) was not executed.  
- Starting_stock included `wall_network` and `split_axes`, but these are prerequisites for `extrude_walls`, not direct inputs for `cut_openings`.  
- `cut_openings` requires `wall_solids` (not `wall_network`) and `door_positions` as inputs, which were not combined in the workflow.  

**Unresolved Cases**:  
- The absence of `wall_solids` in the trajectory’s available outputs confirms that `extrude_walls` was omitted, but it does not rule out alternative paths (e.g., using `wall_footprints` directly).  
- The failure does not definitively prove `extrude_walls` is always required, as other workflows might bypass it if `wall_solids` is pre-existing.  

**Applicability**: This rule applies when `cut_openings` is needed and `wall_solids` is not already available in the inventory. It does not apply if `wall_solids` is pre-supplied or if the workflow prioritizes alternative methods (e.g., modifying `wall_network` directly).  

**Citation**: Trajectory R04 (FP09) demonstrates the necessity of `extrude_walls` for `walls_with_openings`, as its absence led to publication rejection.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Openings Workflow  
**Supported Rule**: To deliver walls with openings, the sequence `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required. This sequence ensures wall solids are generated, door positions are resolved, and openings are precisely cut.  

**Observations**:  
- **Confirmed**: The trajectory successfully produced `walls_with_openings` by first creating wall footprints (`build_wall_footprints`), extruding them into solids (`extrude_walls`), resolving door positions (`resolve_door_positions`), and cutting openings (`cut_openings`). The final `publish` step accepted the output.  
- **Ruled Out**: Attempting to skip `resolve_door_positions` or `extrude_walls` would fail, as `cut_openings` depends on both wall solids and door coordinates. The trajectory’s success invalidates alternatives like cutting openings before extruding walls.  

**Unresolved Cases**:  
- **Alternative**: Could `split_intersections` or `trace_rooms` be used in parallel? The evidence does not test this, so their applicability remains unconfirmed.  
- **Edge Case**: If door positions were already known, could `resolve_door_positions` be omitted? The trajectory’s success depends on this step, but the rules do not explicitly prohibit skipping it in other contexts.  

**Applicability**: Valid for workflows requiring precise opening cuts in wall models. Not universally applicable to all wall modeling tasks.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill:  
**Rule:** To deliver floor slabs for enclosed rooms, the workflow must include calibrating both fragments (`calibrate_east_sheet`, `calibrate_west_sheet`), stitching sheets into an assembled plan (`stitch_sheets`), extracting wall axes (`extract_wall_axes`), and explicitly building floor slabs (`build_floor_slabs`).  

**Applicability:** This sequence is required when the target deliverable is `floor_slabs` and the starting stock includes fragmented drawings (`east_metric`, `west_metric`).  

**Unresolved Cases:**  
- The trajectory **R06** failed to produce `floor_slabs`, indicating that missing steps (e.g., `build_floor_slabs`) invalidate the workflow.  
- Alternative paths (e.g., using `trace_rooms` to identify boundaries before `build_floor_slabs`) are not tested here.  

**Observations:**  
- Step 4 in **R06** attempted publication without `floor_slabs`, which was a prerequisite.  
- The inventory after step 3 included `wall_axes` but not `floor_slabs`, confirming the missing step.  

**Caveat:** This rule is provisional; other workflows (e.g., using `weld_endpoints` or `cut_openings` prior to `build_floor_slabs`) may also be valid but were not explored in this instance.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: Resolving Door Positions Requires Wall Axes or Split Axes  

**Supported Rules:**  
- **Necessity of `resolve_door_positions`:** The target output `door_positions` is only achievable via the tool `resolve_door_positions`, which is not used in the trajectory. This tool requires prior processing to locate openings, likely dependent on wall axes or split axes.  
- **Dependency on Wall Axes/Split Axes:** The trajectory includes `extract_wall_axes` and `split_intersections`, producing `wall_axes` and `split_axes`. These are probable prerequisites for `resolve_door_positions`, as they define the spatial framework for door placement.  

**Applicability:**  
- **Valid Case:** If `wall_axes` or `split_axes` are present in the inventory, `resolve_door_positions` can be applied to generate `door_positions`.  
- **Unresolved Case:** The trajectory fails to call `resolve_door_positions`, leaving `door_positions` unproduced. This does not confirm a universal rule (e.g., "always require `resolve_door_positions`") but highlights its necessity in this instance.  

**Untested Possibility vs. Evidence:**  
- **Untested Possibility:** Could `door_positions` be derived without `wall_axes`/`split_axes` (e.g., via `assembled_plan` or `source_sheets`)? The evidence rules this out, as the trajectory’s failure to include `resolve_door_positions` directly correlates with the missing output.  
- **Alternative Explanation:** If `door_positions` were available via another tool (e.g., `calibrate_mosaic`), the trajectory might have succeeded. However, no such tool produces `door_positions`, so this remains speculative.  

**Trajectory Reference:**  
- **ID R07:** The absence of `resolve_door_positions` in steps 1–5 directly caused the publication rejection, confirming its critical role in this workflow.  

**Conclusion:**  
This instance establishes that `resolve_door_positions` is essential for the deliverable, contingent on prior wall axis processing. However, its universal applicability across all cases remains unproven.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: Completing the Floor-Plan Model Requires Extruding Walls and Cutting Openings  
**Supported Rules**:  
1. **Extrude Walls Before Cutting Openings**: To create `walls_with_openings`, the intermediate step `extrude_walls` (producing `wall_solids`) must occur before `cut_openings`. This is implied by the tool dependencies in the trajectory.  
2. **Missing Artifact for Publication**: The `publish` tool failed because `walls_with_openings` was absent from the inventory, indicating that the complete model requires this output.  

**Applicability**:  
- The trajectory omitted `extrude_walls` and `cut_openings`, which are critical for generating the final walls with openings.  
- The `resolve_door_positions` step alone does not suffice to create openings in walls; `cut_openings` explicitly requires `wall_solids` as input.  

**Unresolved Cases**:  
- **Alternative Path**: Could `door_positions` be integrated without `walls_with_openings`? The evidence rules this out, as the publication rejection explicitly requires `walls_with_openings` for the deliverable.  
- **Tool Order Flexibility**: While the trajectory reordered steps, the failure suggests that `extrude_walls` and `cut_openings` must precede `publish`.  

**Citation**:  
- Trajectory `R08` (step 8) failed due to missing `walls_with_openings` (observed in `available_outputs` before publication).  
- The absence of `wall_solids` (from `extrude_walls`) and `walls_with_openings` (from `cut_openings`) confirms the necessity of these steps.  

**Provisional Rule**:  
If `walls_with_openings` is required for the deliverable, then `extrude_walls` and `cut_openings` must be executed before `publish`. This rule is validated by the failure of trajectory `R08` but remains conditional on the specific deliverable requirements.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Constructing a Complete Floor-Plan Model

**Supported Rules:**  
1. **Sequence Dependency:**  
   - To produce a `complete_model`, the following steps must be executed in order:  
     - **Trace rooms** (`trace_rooms`) to generate `room_boundaries`.  
     - **Build floor slabs** (`build_floor_slabs`) using `room_boundaries`.  
     - **Construct wall footprints** (`build_wall_footprints`) to enable wall extrusion.  
     - **Extrude walls** (`extrude_walls`) from `wall_footprints` to create `wall_solids`.  
     - **Cut openings** (`cut_openings`) using pre-existing `door_positions` to produce `walls_with_openings`.  
     - **Publish** (`publish`) the final model once all artifacts (`floor_slabs`, `walls_with_openings`, etc.) are available.  

   **Applicability:**  
   This sequence is validated by the trajectory (R09) where each step’s output is explicitly required for the next. For example, `room_boundaries` (from `trace_rooms`) are prerequisites for `build_floor_slabs`, and `wall_footprints` (from `build_wall_footprints`) are needed for `extrude_walls`.  

2. **Pre-Existing Artifacts:**  
   - The `starting_stock` includes `assembled_plan`, `door_positions`, `split_axes`, `wall_axes`, `wall_network`, `east_metric`, and `west_metric`, which are reused without modification.  
   - `door_positions` (required for `cut_openings`) is already present in the initial inventory, eliminating the need to generate it.  

**Unresolved Cases:**  
- **Alternative Order:** Could `build_floor_slabs` and `build_wall_footprints` be reordered? The trajectory assumes wall footprints are built before extrusion, but the evidence does not rule out alternative dependencies (e.g., floor slabs might influence wall placement).  
- **Redundancy:** The presence of `split_axes` and `wall_network` in the initial stock suggests they may be used in unobserved steps (e.g., aligning walls or resolving intersections), but their role in the final model is not explicitly tested.  

**Tested Exclusions:**  
- The trajectory rules out skipping `trace_rooms` or `cut_openings`, as their outputs (`room_boundaries`, `walls_with_openings`) are critical for the final model.  
- Repeating steps (e.g., recalibrating sheets) is invalid, as the tools are single-use.  

**Caveats:**  
This skill applies to cases where `door_positions` is pre-existing and `assembled_plan` is already calibrated. Variations (e.g., missing `door_positions`) would require additional steps not observed here.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Wall Openings Require Extrusion Before Cutting  
**Supported Rules:**  
1. **Extrude Walls First:** To produce `walls_with_openings`, wall solids (`wall_solids`) must be generated via `extrude_walls` before `cut_openings` can be applied.  
2. **Avoid Redundant Wall Footprints:** Building wall footprints (`build_wall_footprints`) is unnecessary if walls are already modeled through other steps (e.g., `stitch_sheets`, `weld_endpoints`).  

**Applicability:**  
- **Required for Success:** The trajectory failed because `build_wall_footprints` was applied after `weld_endpoints`, which created a `wall_network` but not `wall_solids`. This indicates that `extrude_walls` (missing in the sequence) is needed to generate solids for openings.  
- **Untested Possibility:** The failure does not confirm whether `build_wall_footprints` is always irrelevant; it only rules it out in this case.  

**Unresolved Cases:**  
- **Alternative Path:** If `wall_solids` were already available (e.g., from a prior step not shown), `build_wall_footprints` might be unnecessary. However, the evidence here shows that `wall_solids` were not produced, making `cut_openings` impossible.  

**Citations:**  
- Trajectory `R10` failed at step 7 when `build_wall_footprints` was applied, suggesting it was an incorrect step in this workflow.  
- The required output `walls_with_openings` depends on `cut_openings`, which requires `wall_solids` (produced by `extrude_walls`), a step absent in the trajectory.  

**Preserved Alternatives:**  
- If `wall_solids` were pre-existing, `build_wall_footprints` might still be optional.  
- The sequence could have succeeded if `extrude_walls` was used instead of `build_wall_footprints`.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill:  
**"Trace rooms to generate room boundaries, which are prerequisites for building floor slabs."**  

#### **Supported Rules and Applicability**  
1. **Room Boundaries as a Precondition**:  
   - The trajectory demonstrates that `trace_rooms` (producing `room_boundaries`) must occur before `build_floor_slabs` (producing `floor_slabs`). This aligns with the observed sequence in trajectory R11, where `trace_rooms` (step 5) directly precedes `build_floor_slabs` (step 6).  
   - **Applicability**: This rule applies when the target deliverable requires floor slabs for enclosed rooms, and room boundaries are not pre-existing in the starting stock.  

2. **Calibration and Assembly as Enablers**:  
   - The initial steps (`stitch_sheets`, `extract_wall_axes`, `split_intersections`, `weld_endpoints`) establish a coherent wall network (`wall_network`) and assembled plan (`assembled_plan`), which are foundational for identifying rooms.  
   - **Applicability**: These steps are necessary when the input data is fragmented (e.g., `east_metric`, `west_metric`) and requires alignment and structural analysis before room tracing.  

#### **Unresolved Cases**  
- **Alternative Path for Room Boundaries**:  
  - While `trace_rooms` is used here, untested possibilities include whether other tools (e.g., `cut_openings`, `resolve_door_positions`) could indirectly infer room boundaries. However, the evidence rules out this alternative in this instance, as the trajectory explicitly uses `trace_rooms` to generate `room_boundaries`.  
- **Dependency on Starting Stock**:  
  - The starting stock includes `east_metric` and `west_metric`, which were calibrated but not explicitly used in the final steps. This suggests that pre-calibrated fragments may reduce the need for additional calibration steps, but further testing is required to confirm if this is a general rule.  

#### **Citations**  
- **Trajectory R11**: Steps 5–6 confirm that `trace_rooms` → `build_floor_slabs` is a valid sequence.  
- **Observations**: All steps completed without irreversible failures, validating the dependency chain.  

This skill is provisional and applies to instances where room boundaries must be explicitly traced to enable floor slab construction, particularly when starting with fragmented or unaligned data.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Door Position Resolution via Wall Network Integration  
**Supported Rules**:  
1. **Sequence Dependency**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `resolve_door_positions` is required to generate `door_positions`.  
   - *Applicability*: Validated in trajectory R12 (FP09), where these steps produced `door_positions` as the final output.  
   - *Observation*: The trajectory successfully completed these steps without irreversible failures, confirming their necessity for this instance.  

2. **Precondition for Calibration**: `assembled_plan` (from `stitch_sheets`) and metric calibrations (`east_metric`, `west_metric`) are prerequisites for resolving door positions.  
   - *Applicability*: The starting stock in R12 included `assembled_plan`, `east_metric`, and `west_metric`, aligning with the observed workflow.  

**Unresolved Cases**:  
- **Alternative Path**: Could `resolve_door_positions` be applied directly to `wall_solids` (from `extrude_walls`) without wall network processing?  
  - *Evidence Rules Out*: Trajectory R12’s success relies on `wall_network` (via `weld_endpoints`), implying that endpoint welding is critical for accurate door positioning in this context.  
- **Tool Redundancy**: Is `split_intersections` always required, or could `wall_network` suffice?  
  - *Evidence Rules Out*: The trajectory explicitly used `split_intersections` before `weld_endpoints`, suggesting that axis splitting is a necessary intermediate step here.  

**Caveats**:  
- This sequence is provisional; other workflows (e.g., bypassing `split_intersections`) may work in different instances.  
- The success of R12 does not confirm this sequence is universally applicable, as per the instruction that "a single example cannot establish an always or never rule."  

**Citation**: Trajectory R12 (FP09) demonstrates the validity of this skill under the recorded conditions.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: Floor Slab Construction Dependency  
**Supported Rule**: To deliver `floor_slabs`, the `build_floor_slabs` tool must be executed **after** `wall_network` is generated and `door_positions` are resolved.  
**Applicability**: This rule applies when the target output is `floor_slabs` and the inventory includes `wall_network`, `door_positions`, and `assembled_plan` (as in the instance).  
**Unresolved Case**: The trajectory failed to call `build_floor_slabs`, leading to publication rejection (trajectory R13). This does not rule out the possibility that `floor_slabs` could depend on other untested preconditions (e.g., `room_boundaries` or `wall_solids`), but the evidence confirms `build_floor_slabs` is required.  
**Observations**:  
- Step 4’s failed publication confirms `floor_slabs` was absent from `available_outputs`.  
- `build_floor_slabs` is the sole tool producing `floor_slabs` (per tools list).  
- Earlier steps (split_intersections, weld_endpoints, resolve_door_positions) address wall/door logic, not floor slabs.  
**Alternative Explanation**: If `room_boundaries` were present, `trace_rooms` might precede `build_floor_slabs`, but this is untested in the instance.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `split_intersections → weld_endpoints → resolve_door_positions → build_wall_footprints → extrude_walls → cut_openings` is required.  
**Applicability**: This workflow is valid when starting stock includes `assembled_plan`, `wall_axes`, and `source_sheets`, and the target is to deliver `walls_with_openings`.  
**Unresolved Cases**:  
- **Alternative Order**: Could `resolve_door_positions` be performed after `cut_openings`? The evidence rules this out, as `door_positions` is a prerequisite for `cut_openings` (observed in step 7).  
- **Redundant Steps**: Could `split_intersections` or `weld_endpoints` be omitted? The trajectory shows these steps generate `split_axes` and `wall_network`, which are not directly referenced in later steps, but their absence might compromise wall network integrity.  
**Cited Trajectory**: R14 (steps 1–7).  
**Key Observations**:  
- `cut_openings` (step 7) depends on `door_positions` (step 3) and `wall_solids` (step 6).  
- `wall_solids` requires `build_wall_footprints` (step 5) and `extrude_walls` (step 6).  
- No irreversible failures occurred, confirming the sequence’s viability.  
**Note**: This skill applies to the instance’s specific conditions; other workflows may exist but are untested.
</trajectory_skill>

<trajectory_skill id="R15">


### Skill: Door Position Resolution Dependency  
**Supported Rule**: To fulfill the target of delivering door positions in model coordinates, the `resolve_door_positions` tool must be executed before submission.  
**Applicability**: This rule applies when the required output `door_positions` is absent from the inventory at the time of submission.  
**Observations**:  
- Trajectory R15 failed because `door_positions` was never generated (not listed in `available_outputs` at submission).  
- The sequence omitted `resolve_door_positions`, which is the sole tool producing this output.  
**Unresolved Case**: The absence of `door_positions` could stem from missing prior steps (e.g., wall solids or openings) but the evidence confirms the tool was never invoked.  
**Alternative Explanation**: If `wall_solids` or `cut_openings` were missing, `resolve_door_positions` might fail, but the trajectory’s inventory includes `wall_solids` (via `build_wall_footprints` and `extrude_walls`), so the failure is definitively due to unexecuted `resolve_door_positions`.  
**Citation**: Trajectory R15’s `available_outputs` (step 6) excludes `door_positions`, and the tool was never called.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Wall Network Foundation:** `weld_endpoints` must precede `extrude_walls` and `cut_openings` to establish the wall network (`wall_network`) required for generating wall solids and openings.  
2. **Door Position Integration:** `resolve_door_positions` must occur after `weld_endpoints` to ensure door openings are mapped to the wall network.  
3. **Room Boundaries and Floor Slabs:** `trace_rooms` and `build_floor_slabs` must follow `resolve_door_positions` to define room boundaries and floors, ensuring alignment with door placements.  
4. **Wall Extrusion and Openings:** `extrude_walls` and `cut_openings` are sequential steps to create full-height walls (`wall_solids`) and apply openings (`walls_with_openings`).  
5. **Final Assembly:** `publish` requires all components (`floor_slabs`, `wall_solids`, `walls_with_openings`, `room_boundaries`) to be present in the inventory.  

**Applicability:**  
This sequence is valid for workflows where the starting stock includes `assembled_plan`, `split_axes`, and calibrated sheets (`east_metric`, `west_metric`). It assumes the need to resolve door positions relative to the wall network and align room boundaries with floor slabs.  

**Unresolved Cases:**  
- **Alternative Order:** Could `build_wall_footprints` precede `weld_endpoints`? The trajectory shows `build_wall_footprints` occurs after `build_floor_slabs` but before `extrude_walls`, suggesting footprints are foundational but not strictly required before welding.  
- **Calibration Dependency:** The trajectory skips `stitch_sheets` and `calibrate_mosaic`, implying assembled_plan already integrates fragments. This may not apply to all instances.  

**Citations:**  
Trajectory `R16` confirms this sequence produces a valid `complete_model` without irreversible failures. Observations show each step’s output is critical for subsequent operations.
</trajectory_skill>

<trajectory_skill id="R17">


### Skill: Wall Openings Require Extrusion and Door Positioning  
**Supported Rule**: To produce `walls_with_openings`, the sequence `extrude_walls` → `resolve_door_positions` → `cut_openings` is necessary.  
**Applicability**: This rule applies when the target output is `walls_with_openings` and the inventory lacks `wall_solids`, `door_positions`, or `walls_with_openings`.  
**Unresolved Case**: The trajectory failed to execute `extrude_walls` or `resolve_door_positions`, leaving `wall_solids` and `door_positions` absent. The rejection of `publish` confirms `walls_with_openings` was unattained.  
**Alternative Explanation**: If `wall_solids` or `door_positions` were present, `cut_openings` might have succeeded, but the evidence shows these prerequisites were unmet.  
**Cited Trajectory**: R17 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
1. **Floor and Wall Construction Precedes Openings:** Building floor slabs (`build_floor_slabs`) and extruding walls (`extrude_walls`) must occur before resolving door positions (`resolve_door_positions`) and cutting openings (`cut_openings`). This ensures structural foundations are in place before modifying walls for door placements.  
   - *Observation:* Trajectory R18 successfully completes the task by following this order, with `floor_slabs` and `wall_solids` added to the inventory before `door_positions` and `walls_with_openings`.  

2. **Door Position Resolution is Required for Openings:** Resolving door positions (`resolve_door_positions`) is a prerequisite for cutting openings (`cut_openings`). Without precise door locations, openings cannot be scheduled.  
   - *Observation:* Step 4 in R18 produces `door_positions`, which is then used in step 5 to generate `walls_with_openings`. Removing this step would invalidate the workflow.  

**Unresolved Cases:**  
- **Alternative Order of Wall Construction:** While the trajectory builds wall footprints (`build_wall_footprints`) before extruding walls (`extrude_walls`), it is untested whether extruding walls could occur first. The evidence does not rule out this possibility.  
- **Dependency on Room Boundaries:** The starting stock includes `room_boundaries`, but their role in `build_floor_slabs` is not explicitly validated. The trajectory assumes this dependency holds, but alternative workflows might bypass it.  

**Evidence-Ruled Out:**  
- **Cutting Openings Without Door Positions:** The trajectory’s success confirms that `cut_openings` requires prior `door_positions`. Attempting `cut_openings` without resolving door positions would fail, as observed in failed episodes (not shown here).  

**Applicability:**  
This skill applies to instances where the target deliverable requires structured floor/wall construction followed by precise opening modifications. It assumes the availability of `assembled_plan`, `room_boundaries`, and metric calibrations (e.g., `east_metric`, `west_metric`) from the starting stock.  

**Caveats:**  
- The sequence may not generalize to all floor plans (e.g., those with non-standard openings or missing room boundaries).  
- The role of `split_axes` and `wall_network` in this trajectory is untested, as they are not used in the final deliverable.
</trajectory_skill>

<trajectory_skill id="R19">


### Skill: Completing a Floor-Plan Model Requires Extruding Walls, Cutting Openings, and Building Floors

**Supported Rules:**  
1. **Extrude walls** (`extrude_walls`) to generate full-height wall solids (`wall_solids`) is a prerequisite for creating walls with openings.  
2. **Cut openings** (`cut_openings`) requires `wall_solids` and `door_positions` to produce `walls_with_openings`.  
3. **Build floor slabs** (`build_floor_slabs`) is necessary to complete the `complete_model` deliverable.  

**Applicability:**  
These steps are critical for the final deliverable. The trajectory failed because the `publish` step was rejected, indicating missing artifacts like `wall_solids`, `walls_with_openings`, and `floor_slabs`.  

**Unresolved Cases:**  
- The trajectory did not include `resolve_door_positions` or `build_floor_slabs`, leaving uncertainty about whether these steps are always required or if alternative workflows (e.g., using pre-existing data) could suffice.  
- The rejection of `publish` could stem from missing outputs or incorrect ordering, but the evidence rules out the possibility that the existing steps (e.g., `stitch_sheets`, `split_intersections`) alone suffice.  

**Citations:**  
- Trajectory `R19` failed at `publish`, confirming that `wall_solids`, `walls_with_openings`, and `floor_slabs` were absent.  
- The absence of `extrude_walls` and `build_floor_slabs` in the trajectory directly correlates with the incomplete model.  

**Alternative Explanations:**  
- If `door_positions` were already available from external data, `resolve_door_positions` might be skipped, but this is untested.  
- The `calibrate_mosaic` tool was not used, which could affect alignment, but the trajectory’s rejection suggests this is not the primary issue.
</trajectory_skill>

<trajectory_skill id="R20">


### Skill:  
**Provisional Rule**: To generate `floor_slabs`, the sequence `weld_endpoints` → `trace_rooms` → `build_floor_slabs` is required. This establishes that wall networks (`wall_network`) and room boundaries (`room_boundaries`) are prerequisites for floor slab construction.  

**Observations**:  
- In trajectory `R20`, `weld_endpoints` (step 1) produced `wall_network`, enabling `trace_rooms` (step 2) to generate `room_boundaries`.  
- `build_floor_slabs` (step 3) directly used `room_boundaries` (from step 2) to create `floor_slabs`, confirming the dependency chain.  
- The success of this sequence rules out alternative paths (e.g., bypassing `trace_rooms`) in this instance, though other workflows might exist under different conditions.  

**Unresolved Cases**:  
- If `room_boundaries` were already available from external data (e.g., pre-existing models), `trace_rooms` might be optional. However, this scenario is untested here.  
- The role of `assembled_plan` and calibration tools (`calibrate_east_sheet`, etc.) in this workflow remains unspecified, leaving their applicability open.  

**Applicability**:  
Valid for cases where `wall_network` and `room_boundaries` must be explicitly derived from spatial data. Not universally applicable if room boundaries are externally defined.
</trajectory_skill>