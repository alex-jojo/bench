<trajectory_skill id="R09">


### Provisional Skill: **Wall Extrusion and Opening Cuts are Required for Complete Model**

**Supported Rules:**  
1. **Extrude Walls Before Cutting Openings:**  
   - The trajectory failed to publish because `wall_solids` (produced by `extrude_walls`) and `walls_with_openings` (produced by `cut_openings`) were missing. These outputs are prerequisites for a complete model, as they define the full-height walls and scheduled door openings.  
   - **Applicability:** This rule applies when the target deliverable requires both wall solids and openings.  

2. **Order of Operations:**  
   - `extrude_walls` must precede `cut_openings` to ensure wall solids exist before openings are cut.  
   - **Applicability:** Critical for workflows involving wall assembly and door scheduling.  

**Unresolved Cases:**  
- **Missing Calibration Steps:** The trajectory did not use `calibrate_mosaic` or `stitch_sheets`, but these were already in the starting stock (`assembled_plan`). This suggests calibration might not be required here, but it remains untested.  
- **Alternative Outputs:** The absence of `metric_mosaic` (from `calibrate_mosaic`) or `room_boundaries` (from `trace_rooms`) might not affect the outcome, as `room_boundaries` was already produced.  

**Evidence Rules Out:**  
- Resolving door positions (`resolve_door_positions`) alone is insufficient. The trajectory’s rejection confirms that `walls_with_openings` (requiring `cut_openings`) is mandatory.  

**Untested Possibility:**  
- Could `wall_network` (from `weld_endpoints`) or `split_intersections` (from `split_intersections`) be required for the complete model? The trajectory omitted these, but the starting stock included `wall_network`, so their absence may not impact the outcome.  

**Trajectory Reference:**  
- **ID:** R09 (FP07)  
- **Observation:** Publication failed due to missing `wall_solids` and `walls_with_openings`.  

This skill emphasizes the necessity of extruding walls and cutting openings in sequence, while preserving ambiguity around calibration and network splitting.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
1. **Extrude walls first** to generate `wall_solids` (required for `cut_openings`).  
2. **Trace rooms** to produce `room_boundaries` (necessary for `build_floor_slabs`).  
3. **Resolve door positions** before cutting openings to ensure accurate `walls_with_openings`.  
4. **Build floor slabs** after room boundaries are defined.  
5. **Publish** only when all artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`, etc.) are available.  

**Applicability:**  
This sequence is valid for work orders requiring a `complete_model` deliverable, given starting stock including `assembled_plan`, `wall_network`, and metric calibrations.  

**Unresolved Cases:**  
- **Alternative order:** Could `split_intersections` or `weld_endpoints` be interleaved? The evidence does not test this.  
- **Dependency gaps:** If `wall_solids` were missing, `cut_openings` would fail, but this trajectory assumes prior steps are complete.  

**Cited Evidence:**  
Trajectory R10 (FP07) successfully completes the task by strictly following this order, with each step’s output directly enabling the next. The terminal `publish` accepts the deliverable, confirming the sequence’s validity for this instance.  

**Note:** This rule is provisional and applies only to the observed conditions. Other workflows may require adjustments.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill:  
**Sequence for Generating Walls with Openings**  
To produce `walls_with_openings`, the following steps must be executed in order:  
1. **Trace rooms** to identify room boundaries (`room_boundaries`).  
2. **Resolve door positions** to determine opening locations (`door_positions`).  
3. **Cut openings** using `door_positions` on existing wall solids (`wall_solids`) to generate `walls_with_openings`.  

**Applicability**:  
This sequence is valid when `wall_solids` and `door_positions` are already available. The `room_boundaries` from `trace_rooms` may indirectly inform door placement but are not directly required for the `cut_openings` operation in this case.  

**Observations**:  
- The trajectory confirms that `walls_with_openings` is created after `resolve_door_positions` (Step 3).  
- The `process_score` increments by 0.25 per step, indicating each operation is a required dependency.  
- The final `publish` action succeeds, validating the sequence.  

**Unresolved Cases**:  
- Alternative explanations exist (e.g., `trace_rooms` might not be strictly necessary if door positions are derived from other sources).  
- If `wall_solids` were missing, `extrude_walls` would need to be executed prior to `cut_openings`.  

**Cited Trajectory**:  
- **ID**: R14 (FP07)  
- **Key Evidence**: `walls_with_openings` appears in `available_outputs` only after `cut_openings` (Step 3), confirming its dependency on prior steps.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Floor-Plan Completion Sequence

**Supported Rules:**  
1. **Trace Rooms First:** `trace_rooms` must precede `build_floor_slabs` to establish room boundaries for slab construction.  
2. **Door Position Resolution:** `resolve_door_positions` must occur before `cut_openings` to ensure openings are correctly located.  
3. **Final Publication:** `publish` requires all intermediate outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) to be present.  

**Applicability:**  
This sequence applies when starting stock includes `assembled_plan`, `wall_solids`, `wall_network`, and `split_axes`, and when the target deliverable is a complete model with door openings.  

**Unresolved Cases:**  
- **Alternative Orders:** Could `build_floor_slabs` be performed after `cut_openings`? The evidence does not rule this out, but the trajectory’s success relies on the tested sequence.  
- **Missing Dependencies:** If `wall_solids` are absent, `extrude_walls` would be required, but this case assumes starting stock includes them.  

**Evidence Rules Out:**  
- Cutting openings without resolved door positions (`door_positions`) is invalid. The trajectory’s `cut_openings` step depends on prior `resolve_door_positions`.  

**Citation:** Trajectory `R16` (FP07) demonstrates this sequence’s validity, but generalization requires further testing.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill:  
**Rule:** To deliver "walls_with_openings," the sequence **extrude_walls → cut_openings** must be executed, and **wall_solids** must be present as an input to **cut_openings**.  

### Observations:  
1. **Established:**  
   - The trajectory failed to produce **walls_with_openings** (the required output), as it was not in the final inventory.  
   - **cut_openings** (which produces **walls_with_openings**) was never executed.  
   - **extrude_walls** (which generates **wall_solids**) was also not performed, meaning **wall_solids** was absent from the inventory.  

2. **Ruled Out:**  
   - The attempt to publish prematurely (before **walls_with_openings**) was rejected, confirming that the deliverable was incomplete.  
   - **wall_solids** was not generated, making **cut_openings** inapplicable.  

3. **Untested Possibilities:**  
   - Could **cut_openings** be executed without **extrude_walls**? The evidence rules this out, as **cut_openings** requires **wall_solids** as an input (per the tool’s description).  
   - Could alternative steps (e.g., **resolve_door_positions**) bypass the need for **extrude_walls**? No evidence supports this; the required output **walls_with_openings** depends on wall solids.  

### Applicability:  
This rule applies to instances where **walls_with_openings** is the target deliverable. It is invalid to assume this sequence is always required, as other workflows might exist, but the evidence here confirms it is necessary in this context.  

### Resolved Cases:  
- **Publication failure** in trajectory R17 directly validates the necessity of **extrude_walls → cut_openings**.  
- **wall_solids** absence confirms **cut_openings** could not proceed.  

### Unresolved Cases:  
- Whether **wall_solids** could be derived from other outputs (e.g., **assembled_plan** or **wall_axes**) is untested.  
- Alternative paths to **walls_with_openings** (e.g., modifying **source_sheets** directly) remain unexplored.
</trajectory_skill>