<trajectory_skill id="R05">


### Provisional Skill: Wall Openings Workflow  
**Rule:** To deliver walls with scheduled openings, perform the sequence:  
1. **Build wall footprints** (`build_wall_footprints`) to establish foundational wall geometry.  
2. **Extrude walls** (`extrude_walls`) into full-height solids using the footprints.  
3. **Resolve door positions** (`resolve_door_positions`) to determine opening locations.  
4. **Cut openings** (`cut_openings`) into wall solids using resolved door positions.  
5. **Publish** the result (`publish`) once `walls_with_openings` is confirmed.  

**Applicability:** This sequence is valid when the starting inventory includes `assembled_plan`, `wall_network`, and calibration outputs like `east_metric`/`west_metric`, but lacks `walls_with_openings`.  

**Observations:**  
- The trajectory (R05) confirms that `walls_with_openings` is achieved by sequentially applying these steps, with each intermediate output (e.g., `wall_solids`, `door_positions`) being required for the next.  
- The process score increases linearly, validating each step’s necessity.  

**Unresolved Cases:**  
- **Alternative paths:** Could `cut_openings` be applied without `resolve_door_positions`? The evidence rules this out, as `door_positions` is explicitly required for `cut_openings` (step 3 → step 4).  
- **Redundant steps:** The starting inventory includes `wall_network` and `split_axes`, but they are not used in this workflow, leaving their role unresolved.  

**Caveat:** This sequence is provisional and assumes the presence of calibration outputs (`east_metric`, `west_metric`) and an assembled plan (`assembled_plan`). Variations in starting stock may require adjustments.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill:  
**Provisional Rule:** If the required output is `walls_with_openings`, then extrude walls to produce `wall_solids` before cutting openings, rather than building wall footprints.  

### Observations:  
- The trajectory failed at `build_wall_footprints` (step 7), which was attempted after creating `wall_network` but before extruding walls. This suggests that `build_wall_footprints` is not a prerequisite for `walls_with_openings`.  
- The required output `walls_with_openings` depends on `cut_openings`, which requires `wall_solids` (produced by `extrude_walls`). However, `extrude_walls` was never executed in this trajectory.  
- The failure to execute `extrude_walls` and the attempt to use `build_wall_footprints` (which was voided) indicate that the correct sequence involves extruding walls first, not building footprints.  

### Untested Possibility vs. Rules Out:  
- **Untested possibility:** `build_wall_footprints` might be optional in some workflows, but this case rules it out for the target output `walls_with_openings`.  
- **Evidence rules out:** The attempt to use `build_wall_footprints` led to a voided candidate, confirming it is not part of the required sequence for this task.  

### Alternative Explanations:  
- The failure could stem from missing dependencies (e.g., `extrude_walls` was not executed), but the trajectory does not include this step.  
- The workflow might require additional steps (e.g., `resolve_door_positions`) to produce `door_positions` before `cut_openings`, but this is not observed in the provided data.  

### Applicability:  
This rule applies when the target output is `walls_with_openings` and the inventory includes `wall_network` or `wall_axes` but lacks `wall_solids`. It does not apply to workflows requiring `wall_footprints` as an intermediate step.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill:  
**"After assembling the plan and extracting wall axes, split intersections, and welding endpoints into a wall network, the next logical step is to build floor slabs. However, resolving door positions may be an untested alternative if wall openings are required, though this step failed in this instance due to missing dependencies."**

---

### Observations and Applicability:  
1. **Confirmed Dependencies**:  
   - The trajectory successfully completed `stitch_sheets`, `extract_wall_axes`, `split_intersections`, and `weld_endpoints`, producing `assembled_plan`, `wall_axes`, `split_axes`, and `wall_network`. These steps align with standard workflows for preparing wall structures.  
   - The required output `floor_slabs` was never generated, indicating the missing step `build_floor_slabs` was not executed.  

2. **Ruled-Out Possibility**:  
   - Attempting `resolve_door_positions` (step 5) failed irreversibly, suggesting it is not a prerequisite for the target output `floor_slabs` in this context. The failure may stem from missing inputs (e.g., `door_positions` or `walls_with_openings`) or an incorrect sequence.  

3. **Untested Possibility**:  
   - The untested alternative is whether `resolve_door_positions` could precede `cut_openings` and `extrude_walls` to create `walls_with_openings`, which might then enable `build_floor_slabs`. However, this path was not explored in the trajectory.  

4. **Unresolved Cases**:  
   - The failure of `resolve_door_positions` does not definitively rule out its use in other instances where door data is explicitly required.  
   - The absence of `floor_slabs` in the final inventory confirms that `build_floor_slabs` is a critical missing step, but its dependencies (e.g., room boundaries or wall solids) were not explicitly addressed.  

---

### Skill Constraints:  
- **Applicability**: Valid if `build_floor_slabs` is the final step after wall network creation.  
- **Limitations**: Cannot assume `resolve_door_positions` is unnecessary in all cases; its failure here may depend on unobserved inputs.  
- **Alternative**: If `walls_with_openings` is required, `resolve_door_positions` must precede `cut_openings`, but this was not tested in this trajectory.  

**Citation**: Trajectory `R11` (steps 1–5), where `resolve_door_positions` failed irreversibly, and `floor_slabs` remained unproduced.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Wall Openings Require Explicit Cutting**
**Applicability**: When the target deliverable is *walls_with_openings*, the sequence must include the `cut_openings` tool after establishing wall solids and door positions.  
**Observations**:  
- The trajectory (R17) completes steps up to `trace_rooms` and `build_floor_slabs` but never invokes `cut_openings`, which produces the required output.  
- The final `publish` fails because `walls_with_openings` is missing from the inventory.  
- Earlier steps like `weld_endpoints` and `trace_rooms` are unnecessary for the target, suggesting redundant processing.  

**Untested Possibility**:  
- The absence of `cut_openings` in the trajectory does not confirm it is always required (e.g., if openings are inferred from door positions).  
- The `build_floor_slabs` step may be irrelevant to the target, but its inclusion here does not invalidate its potential use in other contexts.  

**Rule**:  
If `walls_with_openings` is the required output, the missing step `cut_openings` must be executed after `resolve_door_positions` and `extrude_walls`.  
**Caveat**: This rule is provisional and untested in cases where openings are implicitly defined by other steps (e.g., `resolve_door_positions` alone).  

**Cited Trajectory**: R17 (publication rejected due to missing `walls_with_openings`).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Sequential Processing for Complete Floor-Plan Model  
**Supported Rules:**  
1. **Build Floor Slabs and Wall Footprints First:** `build_floor_slabs` and `build_wall_footprints` must precede wall extrusion to establish foundational geometry.  
2. **Extrude Walls to Create Solids:** `extrude_walls` requires `wall_footprints` (from step 2) to generate `wall_solids` (step 3).  
3. **Resolve Door Positions Before Cutting Openings:** `resolve_door_positions` (step 4) provides coordinates for `cut_openings` (step 5), ensuring accurate openings.  
4. **Publish Only After All Components Are Ready:** `publish` (step 6) depends on `walls_with_openings` (step 5) and other prerequisites in `starting_stock`.  

**Applicability:** Valid for instances with `assembled_plan`, `room_boundaries`, `wall_network`, and `split_axes` in starting_stock.  

**Unresolved Cases:**  
- **Alternative Order:** Could `split_intersections` or `extract_wall_axes` be reordered? The evidence does not rule out dependencies here.  
- **Missing Steps:** If `wall_solids` are missing, `cut_openings` would fail, but this trajectory assumes prior completion.  

**Citation:** Trajectory `R18` (FP11) demonstrates this sequence successfully, with `process_score` reaching 1.0 upon publication.
</trajectory_skill>