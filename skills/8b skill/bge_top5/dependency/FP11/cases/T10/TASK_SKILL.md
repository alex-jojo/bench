<trajectory_skill id="R03">


### Skill: Door Position Resolution Dependency  
**Supported Rule**: To deliver `door_positions`, the sequence `calibrate_east_sheet → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → resolve_door_positions` is required.  
**Applicability**: Valid for trajectories where `starting_stock` includes `source_sheets` and at least one calibrated fragment (`east_metric` or `west_metric`).  
**Observations**:  
- Trajectory `R03` (FP11) confirms that resolving door positions (`door_positions`) depends on prior steps creating a coherent wall network (`wall_network`) and room boundaries (`room_boundaries`).  
- The `process_score` increments only after each step, indicating all predecessors are necessary.  
- The final `publish` action succeeds only after `door_positions` is available.  

**Untested Possibility**: Could `resolve_door_positions` bypass `trace_rooms` in alternative workflows?  
**Evidence Rules Out**: In `R03`, `trace_rooms` produces `room_boundaries`, which is a prerequisite for `resolve_door_positions` (implied by the step order and output dependencies).  

**Alternative Explanation**: If `wall_network` alone suffices for door positioning, `trace_rooms` might be optional. However, `R03`’s success depends on both `wall_network` and `room_boundaries`, suggesting both are required.  

**Caveat**: This rule applies to the specific instance `FP11` and may not generalize to all workflows.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Sequential Wall and Door Processing for Complete Model  
**Supported Rules:**  
1. **Wall Construction Hierarchy:**  
   - `build_wall_footprints` → `extrude_walls` (wall solids must precede door positioning).  
   - **Observation:** Trajectory R10 completes `build_wall_footprints` (step 1) and `extrude_walls` (step 2) before resolving door positions (step 3). This establishes that wall footprints must be extruded into solids to define the geometry for door openings.  

2. **Door Integration Dependency:**  
   - `resolve_door_positions` → `cut_openings` (door placements require wall solids as input).  
   - **Observation:** Step 3 (`resolve_door_positions`) produces `door_positions`, which is consumed by step 4 (`cut_openings`) to generate `walls_with_openings`. This confirms door openings depend on pre-existing wall solids.  

3. **Final Publication Condition:**  
   - `publish` requires `walls_with_openings` and `floor_slabs` (from starting_stock).  
   - **Observation:** Trajectory R10 successfully publishes after `cut_openings` (step 5), validating that all required outputs (`walls_with_openings`, `floor_slabs`, and `assembled_plan`) are present.  

**Unresolved Cases:**  
- **Alternative Order:** Could `resolve_door_positions` be applied to wall footprints (not solids)? The evidence rules this out, as `cut_openings` fails without `wall_solids` (step 4’s output).  
- **Missing Inputs:** If `wall_solids` were absent, `resolve_door_positions` would be invalid. This trajectory assumes `extrude_walls` is always required before door processing.  

**Applicability:** This skill applies to work orders with starting_stock including `assembled_plan`, `wall_network`, and `floor_slabs`, and requiring `complete_model` as the target.  

**Caveat:** A single trajectory cannot confirm this sequence works universally. For example, if wall footprints are already solids (e.g., from prior steps), `extrude_walls` might be redundant. However, in this case, the observed success validates the sequence.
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

<trajectory_skill id="R12">


### Skill: Door Position Resolution Dependency  
**Supported Rule**: To produce `door_positions`, the sequence `extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → resolve_door_positions` is required. This chain ensures wall network coherence and room boundaries before locating door positions.  
**Applicability**: Valid in cases where `assembled_plan`, `east_metric`, and `west_metric` are present in starting_stock.  
**Unresolved Cases**: Alternative paths (e.g., bypassing `trace_rooms`) may exist but are untested. This trajectory rules out skipping `trace_rooms` or `weld_endpoints` for door position resolution.  
**Citation**: Trajectory R12 (FP11) demonstrates success via this sequence, with `resolve_door_positions` as the final step before publication.  

**Observations**:  
- `resolve_door_positions` (Step 5) succeeded only after prior wall/room processing.  
- Missing any prior step (e.g., omitting `trace_rooms`) would void the candidate, as seen in the irreversible failure rule.  
- `door_positions` was the sole required output for publication, confirming its critical role.  

**Note**: This sequence is instance-specific; other workflows may vary based on starting_stock or task requirements.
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