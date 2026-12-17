<trajectory_skill id="R01">


### Provisional Skill: **Resolving Door Positions Requires Wall Network and Room Boundaries**

**Supported Rules:**  
In the observed trajectory (R01), the successful resolution of door positions (`resolve_door_positions`) occurred after completing `weld_endpoints`, `build_wall_footprints`, and `trace_rooms`. This implies that the tool `resolve_door_positions` depends on the existence of a coherent wall network (`wall_network`) and room boundaries (`room_boundaries`) to determine model coordinates for openings. The absence of prior steps like `extrude_walls` or `cut_openings` suggests that this instance did not require explicit wall solids or openings to locate doors, but rather relied on structural relationships between walls and rooms.

**Applicability:**  
This workflow is valid when the following outputs are available:  
- `wall_network` (from `weld_endpoints`)  
- `wall_footprints` (from `build_wall_footprints`)  
- `room_boundaries` (from `trace_rooms`)  
These artifacts provide the spatial and structural context necessary for associating door positions with the model.  

**Unresolved Cases:**  
- **Alternative Path:** If `extrude_walls` or `cut_openings` were used, would `resolve_door_positions` still function? This trajectory does not test this possibility.  
- **Generalization:** The skill assumes that wall footprints and room boundaries suffice for door positioning, but other configurations (e.g., fragmented plans, non-standard layouts) may require additional steps like calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or stitching sheets (`stitch_sheets`).  

**Citation:**  
Trajectory R01 demonstrates that `resolve_door_positions` can be executed after `build_wall_footprints` and `trace_rooms`, confirming its viability under these conditions. However, this does not preclude other valid workflows.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: **Floor Slab Construction via Wall Network and Room Boundaries**

**Supported Rules:**  
1. **Dependent Processing Sequence:**  
   - To produce `floor_slabs`, the following steps must be completed in order:  
     `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs`.  
   - This sequence ensures wall axes are structured, endpoints are joined into a network, footprints are generated, rooms are identified, and finally slabs are built.  

2. **Inventory Sufficiency:**  
   - The starting stock (`assembled_plan`, `metric_mosaic`, `source_sheets`) and intermediate outputs (`split_axes`, `wall_network`, `room_boundaries`) are sufficient to fulfill the target output `floor_slabs` without requiring additional tools like `extrude_walls` or `calibrate_east_sheet`.  

**Untested Possibilities:**  
- **Alternative Order:** Could `trace_rooms` or `build_wall_footprints` be reordered without breaking the chain? This remains untested in this instance.  
- **Tool Redundancy:** Could `split_intersections` or `weld_endpoints` be omitted if walls are already aligned? Not ruled out here.  

**Evidence-Ruled Out:**  
- **Extrusion Step:** The absence of `extrude_walls` in the trajectory (despite `wall_solids` being a tool) suggests it is not required for this task, as `wall_footprints` alone suffice for slab construction.  
- **Calibration Steps:** `calibrate_east_sheet`/`calibrate_west_sheet` are unnecessary here, as `assembled_plan` and `metric_mosaic` already provide alignment.  

**Alternative Explanations:**  
- The success of this trajectory might depend on pre-existing `assembled_plan` and `metric_mosaic` being fully calibrated, which could vary in other instances.  
- `trace_rooms` could theoretically be bypassed if room boundaries are inferred from `wall_network`, but this was not tested.  

**Applicability:**  
This skill applies to tasks requiring floor slab generation from planar drawings with pre-aligned wall data. It does not generalize to cases needing 3D wall extrusion or fragmented calibration steps.  

**Citation:** Trajectory `R02` (FP08) demonstrates this sequence leading to a successful publication of `floor_slabs`.
</trajectory_skill>

<trajectory_skill id="R03">


### Skill: **Floor Slabs Construction as a Required Precondition for Publication**

**Supported Rules:**  
1. **Floor Slabs Must Be Built Before Publication**: The trajectory's failed publication (step 6) indicates that the `complete_model` deliverable requires the `floor_slabs` output, which was never generated. The `build_floor_slabs` tool is explicitly needed to produce this artifact, as it is a prerequisite for the final deliverable.  
   - *Applicability*: This rule applies when the target deliverable includes "room floors" (as stated in the work order).  
   - *Observation*: The trajectory's `available_outputs` after step 5 lack `floor_slabs`, and publication was rejected, confirming its absence invalidates the candidate.  

2. **Order of Operations**: The `build_floor_slabs` tool should be executed **after** `extrude_walls` (to ensure wall solids exist) but **before** `cut_openings` or `resolve_door_positions` (to align floor slabs with wall openings).  
   - *Applicability*: This sequence ensures structural coherence between floors and walls.  
   - *Observation*: The trajectory omitted `build_floor_slabs`, leading to incomplete artifacts.  

**Untested Possibility**:  
- Could `floor_slabs` be optional in some configurations?  
  - *Evidence Rules It Out*: The work order explicitly requires "room floors" in the target, and the rejection of publication confirms `floor_slabs` is mandatory.  

**Alternative Explanations**:  
- Missing tools (e.g., `build_floor_slabs`) are the only unresolved case. Other steps (e.g., `trace_rooms`, `cut_openings`) were completed, so their absence is not the root cause.  

**Trajectory ID Reference**:  
- **R03** (FP08): The failed publication in step 6 directly links to the absence of `floor_slabs` in `available_outputs`.  

**Conclusion**:  
This skill emphasizes that `floor_slabs` are critical for the `complete_model` deliverable. Future tasks must include `build_floor_slabs` after `extrude_walls` but before final steps.
</trajectory_skill>

<trajectory_skill id="R04">


### Skill: Wall Openings Require Extrusion and Cutting  
**Supported Rule**: To produce `walls_with_openings`, the intermediate outputs `wall_solids` (via `extrude_walls`) and `door_positions` (via `resolve_door_positions`) must be used as inputs for `cut_openings`.  
**Applicability**: This rule applies when the target output is `walls_with_openings` and the starting inventory includes `wall_footprints`, `split_axes`, and `metric_mosaic` (as in this instance).  
**Unresolved Case**: The trajectory failed to execute `extrude_walls` or `cut_openings`, bypassing the required steps. This does not establish a universal rule but highlights a critical missing link in this instance.  
**Alternative Explanation**: If `walls_with_openings` were already present in the starting stock, the steps would differ. However, the observed failure rules out this possibility here.  
**Cited Evidence**: Trajectory R04’s submission failed due to absence of `walls_with_openings` in `available_outputs`, confirming the necessity of `extrude_walls` → `cut_openings` sequence.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Sequential Processing for Wall Openings  
**Supported Rules**:  
1. **Dependent Processing Order**: To produce `walls_with_openings`, the following steps must be executed in sequence:  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `resolve_door_positions` → `cut_openings`.  
   This order ensures all prerequisites (e.g., wall network, door positions) are available for `cut_openings`.  

2. **Inventory Completeness**: The `publish` tool requires `walls_with_openings` and all intermediate outputs (`assembled_plan`, `metric_mosaic`, etc.) from the starting stock. Missing steps (e.g., skipping `trace_rooms`) would void the candidate.  

**Unresolved Cases**:  
- **Alternative Paths**: Could `resolve_door_positions` be omitted if door placements are inferred from `wall_solids`? The trajectory rules this out, as `door_positions` is explicitly needed for `cut_openings`.  
- **Tool Redundancy**: Is `split_intersections` always required? The trajectory’s success depends on it, but other workflows might bypass it if axes are pre-split.  

**Observations**:  
- Trajectory R05’s success validates the sequence but does not generalize to all cases (e.g., workflows with pre-split axes).  
- `cut_openings` is the terminal step for the target output, confirming its position in the skill’s dependency chain.  

**Caveat**: This skill applies to the instance’s specific conditions; variations in starting stock or tool availability may require adjustments.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill: Wall Openings Workflow  
**Supported Rule**: After generating a wall network (`wall_network`), resolve door positions (`resolve_door_positions`) to locate openings, then cut openings in wall solids using `cut_openings` to produce `walls_with_openings`.  
**Applicability**: This sequence is required when the target deliverable is `walls_with_openings` and the inventory includes `wall_network`.  
**Unresolved Case**: If `resolve_door_positions` fails or is missing, alternative steps (e.g., manual opening placement) may be needed, but this trajectory rules out tracing rooms (`trace_rooms`) as a valid predecessor to `cut_openings`.  
**Cited Evidence**:  
- Trajectory `R06` failed at `trace_rooms`, which was unnecessary for the target output.  
- `cut_openings` was never executed, implying the workflow diverged from the required sequence.  
- `wall_network` was present, suggesting the correct path would proceed to `resolve_door_positions` instead of `trace_rooms`.  

**Alternative Explanation**: If `resolve_door_positions` is unavailable, the task might require external data to define openings, but this instance’s feedback confirms `trace_rooms` is invalid for the deliverable.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: Resolving Door Positions Requires Wall Solids  
**Supported Rule**: To generate `door_positions`, the `resolve_door_positions` tool must be applied after `extrude_walls` has produced `wall_solids`.  
**Applicability**: This rule applies when the target deliverable is `door_positions` and the inventory includes `wall_solids` but not `door_positions`.  
**Unresolved Case**: The trajectory omitted `resolve_door_positions`, leading to a failed publication. This does not definitively prove `resolve_door_positions` is always required, but the evidence rules out alternative paths in this instance.  
**Citation**: Trajectory `R07` (FP08) shows `wall_solids` was created but `door_positions` was absent at submission. The `publish` step failed due to missing required output.  

**Alternative Explanations**:  
- If `door_positions` could be inferred from `assembled_plan` or `metric_mosaic`, this step might be redundant. However, no tool in the context produces `door_positions` directly from these outputs.  
- The absence of `resolve_door_positions` in the trajectory confirms it is a critical missing step for this task.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: Floor Slab Construction Dependency  
**Supported Rule**: The `build_floor_slabs` tool is required to produce the deliverable `floor_slabs`, which is explicitly mandated by the work order. This tool must be executed after wall-related operations (e.g., `weld_endpoints`, `build_wall_footprints`) to ensure structural context for floor slabs.  

**Applicability**:  
- **Confirmed**: The trajectory failed because `floor_slabs` was never generated. The `build_floor_slabs` tool was not invoked, despite the availability of intermediate outputs like `wall_network` and `wall_footprints`.  
- **Unresolved**: The exact prerequisites for `build_floor_slabs` remain ambiguous. While wall network completion (`weld_endpoints`) was achieved, the absence of `room_boundaries` (from `trace_rooms`) might be a missing dependency.  

**Untested Possibility**:  
- `trace_rooms` could be a prerequisite for `build_floor_slabs`, as room boundaries define slab extents. This is not ruled out by the current evidence, as the trajectory omitted this step.  

**Evidence-Ruled Out**:  
- The `floor_slabs` output cannot be generated without explicitly invoking `build_floor_slabs`. The trajectory’s failure confirms that omitting this tool results in a rejected publication, even if other steps are completed.  

**Alternative Explanations**:  
1. `build_floor_slabs` might require `metric_mosaic` or `assembled_plan` for alignment, though these were available.  
2. Resource constraints (e.g., work units) might have prevented its execution, but the remaining work units (9) suggest this is unlikely.  

**Citation**: Trajectory `R08` (instance `FP08`) demonstrates that `floor_slabs` was never produced, directly linking the absence of `build_floor_slabs` to the publication rejection.
</trajectory_skill>

<trajectory_skill id="R09">


### Skill: Wall Extrusion and Opening Cuts are Sequential Dependencies  
**Supported Rules**:  
1. **Extrude Walls Before Cutting Openings**: To produce `walls_with_openings`, the intermediate output `wall_solids` (from `extrude_walls`) must exist. The trajectory omitted `extrude_walls`, leaving `wall_solids` ungenerated, which invalidated the subsequent `cut_openings` step (though `resolve_door_positions` was executed).  
2. **Wall Footprints Are Not Sufficient**: The `build_wall_footprints` step alone does not produce `wall_solids`, which are required for `cut_openings`. The trajectory’s reliance on `wall_footprints` and `trace_rooms` was insufficient for the deliverable.  

**Unresolved Cases**:  
- **Alternative Path**: Could `wall_network` (from `weld_endpoints`) or `split_axes` (from `split_intersections`) have indirectly enabled `wall_solids`? The evidence does not confirm this; `extrude_walls` remains the explicit prerequisite.  
- **Tool Order Flexibility**: The trajectory’s order (e.g., `build_wall_footprints` before `extrude_walls`) may not be the only valid sequence, but the missing `extrude_walls` step definitively rules out completing the deliverable.  

**Observations**:  
- Trajectory R09’s publication rejection confirms `walls_with_openings` was missing, tied to the absence of `wall_solids`.  
- `resolve_door_positions` was executed, but without `cut_openings`, door openings could not be applied to walls.  

**Applicability**: This rule applies to instances requiring walls with openings, where `extrude_walls` must precede `cut_openings`.
</trajectory_skill>

<trajectory_skill id="R10">


### Skill: Sequential Processing for Floor-Plan Completion  
**Supported Rules**:  
1. **Room Boundaries First**: `trace_rooms` must precede `build_floor_slabs` to define floor slab boundaries.  
2. **Door Positioning Before Openings**: `resolve_door_positions` must occur before `cut_openings` to locate openings accurately.  
3. **Wall Solids Availability**: If `wall_solids` is in starting_stock, skip `extrude_walls` (as in this case).  
4. **Final Publication**: `publish` requires all outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`, etc.) to be present.  

**Applicability**:  
Valid for instances where `wall_solids` is already in starting_stock, ensuring `cut_openings` can proceed without `extrude_walls`.  

**Unresolved Cases**:  
- If `wall_solids` is absent, `extrude_walls` may be required (not tested here).  
- Calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`) were unused; their necessity depends on missing `assembled_plan` or `metric_mosaic`.  

**Citations**:  
- Trajectory `R10` confirms success with `wall_solids` in starting_stock.  
- Steps 1–5 demonstrate the required sequence without extruding walls.  

**Alternative Explanations**:  
- The absence of `calibrate_mosaic` suggests the `metric_mosaic` in starting_stock was sufficient for alignment.  
- `split_intersections` or `extract_wall_axes` were not used, implying their outputs were redundant or already satisfied by prior steps.
</trajectory_skill>

<trajectory_skill id="R11">


### Skill: Resolving Door Positions Requires Walls with Openings  
**Supported Rule**: The `resolve_door_positions` tool requires the `walls_with_openings` output to function successfully. This dependency is inferred from the failure of `resolve_door_positions` in trajectory R11, where `walls_with_openings` was absent from the inventory.  

**Applicability**: This rule applies when the target deliverable is `door_positions`, and the workflow includes `resolve_door_positions` as a step. It mandates that `cut_openings` must be executed prior to `resolve_door_positions` to generate `walls_with_openings`.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `resolve_door_positions` operate with alternative inputs (e.g., `wall_solids` and `split_axes`)? The evidence rules this out in this instance, as the failure occurred despite these outputs being present.  
- **Alternative Explanation**: If `walls_with_openings` is not explicitly required, the failure might stem from missing intermediate steps (e.g., `trace_rooms` or `extract_wall_axes`). However, the trajectory’s failure directly correlates with the absence of `walls_with_openings`, making this the most plausible explanation.  

**Citation**: Trajectory R11 (step 4) shows `resolve_door_positions` failing with `candidate_void` when `walls_with_openings` was not in the inventory. This establishes the necessity of `walls_with_openings` for the tool’s success.  

**Note**: This rule is provisional and applies to the instance’s context. Other workflows may require different dependencies.
</trajectory_skill>

<trajectory_skill id="R12">


### Skill: Room Boundary Tracing Precedes Floor Slab Construction  
**Supported Rule**: To produce `floor_slabs`, the operation `trace_rooms` (which generates `room_boundaries`) must be completed prior to `build_floor_slabs`.  
**Applicability**: This sequence is required when the starting inventory lacks explicit room boundaries, as observed in trajectory R12. The `trace_rooms` step ensures enclosed room definitions are available to guide slab creation.  
**Unresolved Case**: If room boundaries are already defined externally (e.g., via `assembled_plan`), this rule may not apply. The evidence does not confirm whether `room_boundaries` could be derived from other outputs like `metric_mosaic` or `split_axes`.  
**Cited Evidence**: Trajectory R12 shows `trace_rooms` (step 3) produces `room_boundaries` before `build_floor_slabs` (step 4) generates `floor_slabs`. The success of this sequence validates the dependency, but alternative paths (e.g., using `assembled_plan` directly) remain untested.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Wall Network Foundation:** `weld_endpoints` must precede wall-related operations (e.g., `extrude_walls`, `build_wall_footprints`) to ensure a unified wall network.  
2. **Wall Extrusion Dependency:** `extrude_walls` requires `wall_footprints` and `wall_network` as inputs, establishing full-height wall solids.  
3. **Room Boundaries After Walls:** `trace_rooms` depends on `wall_solids` to identify enclosed spaces.  
4. **Door Openings Integration:** `cut_openings` necessitates both `walls_with_openings` (from `resolve_door_positions`) and `wall_solids` to finalize wall openings.  
5. **Final Publication Condition:** `publish` is valid only when `floor_slabs`, `walls_with_openings`, and `room_boundaries` are present.  

**Applicability:**  
This sequence applies to cases where the starting_stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`.  

**Unresolved Cases:**  
- Alternative orderings (e.g., building floors before walls) may fail due to missing dependencies.  
- If `wall_footprints` or `wall_network` are absent, subsequent steps like `extrude_walls` cannot proceed.  

**Cited Evidence:**  
Trajectory R13 successfully completed the task by following this sequence, validating the dependency chain. No irreversible failures occurred, confirming the rules hold for this instance.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: **Prerequisite Ordering for Wall Openings**

**Supported Rule:**  
To generate `walls_with_openings`, the operation `resolve_door_positions` must be completed before `cut_openings`. This is inferred from trajectory **R14**, where `resolve_door_positions` (step 2) precedes `cut_openings` (step 3), and both are required to produce the final deliverable. The inventory in step 3 explicitly includes `door_positions` as a prerequisite for `cut_openings`.

**Observations:**  
- **R14, step 3** confirms `cut_openings` produces `walls_with_openings` only after `door_positions` is available.  
- **R14, step 2** shows `resolve_door_positions` generates the necessary input for `cut_openings`.  
- The starting_stock already includes `wall_solids`, so `cut_openings` does not require prior wall extrusion in this case.  

**Unresolved Cases:**  
- This rule applies to this instance but **does not establish a universal dependency** (e.g., scenarios with pre-defined openings might bypass `resolve_door_positions`).  
- The order of `trace_rooms` (step 1) and `resolve_door_positions` (step 2) is not explicitly tested here, though it aligns with logical workflow.  

**Alternative Explanations:**  
- If `door_positions` were derived from `room_boundaries` (via another tool not shown), the dependency chain might differ.  
- The success of `cut_openings` in R14 could depend on pre-existing `wall_solids` from starting_stock, not requiring `extrude_walls`.  

**Applicability:**  
Valid for workflows where door positions are model-coordinate-dependent and require explicit resolution before cutting. Not applicable if openings are defined externally or via alternative methods.
</trajectory_skill>

<trajectory_skill id="R15">


### Skill: Floor Slab Generation Dependency  
**Supported Rule**: To fulfill the target of delivering floor slabs (`floor_slabs`), the `build_floor_slabs` tool must be executed **after** `wall_solids` are generated.  
**Applicability**: This rule applies when the required output `floor_slabs` is missing from the inventory, and `wall_solids` exists but `build_floor_slabs` has not been applied.  
**Unresolved Case**: The trajectory (R15) failed because `floor_slabs` was never produced, despite `wall_solids` being available. This rules out the possibility that `wall_solids` alone satisfies the target.  
**Alternative Explanation**: If `floor_slabs` were implicitly generated by an unlisted tool or a prior step, the failure would not occur. However, the evidence confirms `build_floor_slabs` is the sole tool producing this output.  
**Citation**: Trajectory R15’s `available_outputs` after Step 4 includes `wall_solids` but not `floor_slabs`, and `publish` was called before `build_floor_slabs` (Step 5). The rejection confirms `floor_slabs` was missing.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Extrude Walls First**: `extrude_walls` must precede `cut_openings` to generate `wall_solids`, which are required for openings.  
2. **Room Boundaries Before Floors**: `trace_rooms` (producing `room_boundaries`) must occur before `build_floor_slabs` to define floor slab extents.  
3. **Door Positions Dependency**: `resolve_door_positions` must precede `cut_openings` to provide coordinates for openings.  
4. **Final Publication**: `publish` requires all artifacts (`assembled_plan`, `floor_slabs`, `walls_with_openings`, etc.) to be present.  

**Observations**:  
- Trajectory **R16** successfully completes the task by following this sequence, with no irreversible failures.  
- `cut_openings` depends on `resolve_door_positions` and `wall_solids` (from `extrude_walls`), confirming dependencies.  
- `build_floor_slabs` is applied after `trace_rooms`, aligning with room-boundary-defined floor areas.  

**Unresolved Cases**:  
- **Alternative Order**: Could `stitch_sheets` or `calibrate_mosaic` be inserted earlier? The evidence does not rule this out, as starting_stock includes `assembled_plan` and `metric_mosaic` pre-emptively.  
- **Parallel Processing**: Might `calibrate_east_sheet`/`calibrate_west_sheet` be executed in parallel? The trajectory does not test this, so it remains untested.  

**Applicability**: Valid for instances with starting_stock including `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, `wall_footprints`, and `wall_network`. Not universally applicable without further testing.
</trajectory_skill>

<trajectory_skill id="R17">


### Skill: **Cut Openings After Extruding Walls**
**Supported Rule**: To produce `walls_with_openings`, the `cut_openings` tool must be applied after `extrude_walls` to ensure wall solids are modified with scheduled openings.  
**Applicability**: This rule applies when the target deliverable explicitly requires walls with openings (e.g., `walls_with_openings`), and `extrude_walls` has already generated `wall_solids`.  
**Unresolved Case**: The trajectory (R17) failed to include `cut_openings`, leading to a rejected submission. This confirms that omitting this step invalidates the deliverable, but it does not rule out alternative paths (e.g., using `resolve_door_positions` first).  
**Observations**:  
- Step 5 produced `wall_solids` (extruded walls).  
- Step 7 attempted `publish` without `walls_with_openings`, which was missing from the inventory.  
- The absence of `cut_openings` in the trajectory directly correlates with the publication rejection.  
**Alternative Explanation**: If `resolve_door_positions` had been used before `cut_openings`, it might have influenced opening placement, but this was not tested in the instance.  

**Citation**: Trajectory R17 (steps 1–7) demonstrates that `cut_openings` is a required step for the deliverable, as its absence caused the submission to fail.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Wall Extrusion and Door Openings  
**Supported Rule:**  
To achieve the required deliverable (`complete_model`), wall extrusion (`extrude_walls`) must be followed by `cut_openings` and `resolve_door_positions` to incorporate scheduled door openings.  

**Applicability:**  
This rule applies in cases where the target deliverable explicitly requires door openings (e.g., `complete_model` in this instance). The trajectory `R18` failed because `cut_openings` and `resolve_door_positions` were omitted, leaving walls without openings.  

**Unresolved Cases:**  
- If the deliverable does not require door openings (e.g., a non-residential structure), this step may be unnecessary.  
- Alternative workflows might use `stitch_sheets` or `calibrate_mosaic` to address gaps, but this trajectory’s failure rules out such substitutions for this instance.  

**Citation:**  
Trajectory `R18` (step 6) failed publication due to missing door openings, despite `wall_solids` being present. This confirms that `cut_openings` and `resolve_door_positions` are prerequisites for `complete_model` in this context.  

**Note:** This rule is provisional and applies only to the observed conditions in `FP08`.
</trajectory_skill>

<trajectory_skill id="R19">


### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `extrude_walls → resolve_door_positions → cut_openings` is required.  
**Applicability**: Valid when `wall_solids` (from `extrude_walls`) and door positions (from `resolve_door_positions`) are available.  
**Unresolved Cases**:  
- **Alternative Path**: Could `cut_openings` operate without `resolve_door_positions` if openings are pre-defined?  
- **Dependency Gaps**: If `wall_solids` is missing, `cut_openings` fails (observed in R19).  
**Evidence**: Trajectory R19 confirms success via this sequence, but no other paths are tested.  
**Excluded Possibility**: `stitch_sheets` or `calibrate_*` tools are irrelevant here, as the workflow bypasses fragment registration/metric calibration.  

**Caveat**: This sequence works for FP08 but may vary in other instances.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rules:**  
1. **Floor Slabs and Walls Must Be Constructed First:**  
   - `build_floor_slabs` and `extrude_walls` are prerequisites for the final model. Observations in trajectory R20 confirm that `floor_slabs` and `wall_solids` are generated before resolving door positions or cutting openings.  
   - **Applicability:** Required for any instance with a "complete_model" target.  
   - **Unresolved Case:** If floor slabs or walls are missing from starting_stock, this step would fail, but the trajectory assumes these are available.  

2. **Door Openings Require Intermediate Steps:**  
   - `resolve_door_positions` must precede `cut_openings` to produce `walls_with_openings`. Trajectory R20 validates this dependency.  
   - **Applicability:** Mandatory for models with scheduled door openings.  
   - **Untested Possibility:** Could door positions be inferred without explicit resolution? The evidence rules this out here, as `door_positions` is a required input for `cut_openings`.  

3. **Final Publication Depends on All Artifacts:**  
   - `publish` requires `floor_slabs`, `wall_solids`, `walls_with_openings`, and other components (e.g., `assembled_plan`, `room_boundaries`). Trajectory R20’s successful publication confirms this.  
   - **Applicability:** General rule for deliverables requiring full model integration.  
   - **Alternative Explanation:** If `walls_with_openings` is missing, publication would fail. This aligns with the trajectory’s success.  

**Citations:**  
- Trajectory R20 (steps 1–5) demonstrates the sequence and dependencies.  
- Observations in steps 1–4 show incremental output creation.  
- The final `publish` step in step 5 confirms all required outputs are present.  

**Limitation:** This sequence is validated for FP08 but may not apply universally (e.g., if starting_stock differs).
</trajectory_skill>