<trajectory_skill id="R01">


### Skill: Sequential Processing for Floor Slab Construction  
**Supported Rules**:  
1. **Dependency Chain**: To produce `floor_slabs`, the following steps must be completed in order:  
   - Calibrate both fragments (`calibrate_west_sheet`, `calibrate_east_sheet`) to generate `west_metric` and `east_metric`.  
   - Stitch fragments into an assembled plan (`stitch_sheets` → `assembled_plan`).  
   - Extract wall axes (`extract_wall_axes` → `wall_axes`).  
   - Split axes at intersections (`split_intersections` → `split_axes`).  
   - Weld endpoints into a wall network (`weld_endpoints` → `wall_network`).  
   - Trace enclosed rooms (`trace_rooms` → `room_boundaries`).  
   - Build floor slabs using room boundaries (`build_floor_slabs` → `floor_slabs`).  
   - Publish the final deliverable (`publish`).  

2. **Inventory Validation**: Each step relies on outputs from prior operations. For example, `stitch_sheets` requires `east_metric` and `west_metric` (from step 1), and `trace_rooms` depends on `assembled_plan` (from step 2).  

**Applicability**:  
- Valid for work orders requiring `floor_slabs` as the target output, with starting stock including at least one fragment calibration (`east_metric` or `west_metric`).  
- Assumes no missing intermediate steps (e.g., `calibrate_east_sheet` is implicitly assumed to be completed via starting stock).  

**Unresolved Cases**:  
- **Alternative Path**: Could `calibrate_mosaic` replace `stitch_sheets` in some workflows? The evidence rules this out here, as `assembled_plan` is explicitly required for `trace_rooms`.  
- **Missing Inputs**: If `room_boundaries` were absent, `build_floor_slabs` would fail, but this trajectory shows it is always preceded by `trace_rooms`.  

**Citations**:  
- Trajectory `R01` demonstrates the full dependency chain with `process_score` increasing incrementally (0.125 → 1.0), confirming each step’s necessity.  
- Terminal `task_success`: True, validating the sequence’s correctness for this instance.  

**Note**: This skill does not generalize to all scenarios (e.g., workflows without fragment calibration). Always verify inventory completeness before proceeding.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Completion Workflow  
**Rules:**  
1. **Sequence Dependency:** Split intersections (`split_intersections`), weld endpoints (`weld_endpoints`), trace rooms (`trace_rooms`), build floor slabs (`build_floor_slabs`), and resolve door positions (`resolve_door_positions`) are required in this order to generate intermediate outputs (e.g., `split_axes`, `wall_network`, `room_boundaries`, `floor_slabs`, `door_positions`).  
2. **Publication Prerequisite:** The `publish` tool requires all outputs from the above steps **plus** `wall_solids` or `metric_mosaic` (untested in this case).  
3. **Failure Mitigation:** If `publish` is rejected, check for missing outputs like `wall_solids` (from `extrude_walls`) or `metric_mosaic` (from `calibrate_mosaic`), which are not explicitly confirmed in this trajectory.  

**Observations:**  
- The trajectory successfully completed steps 1–5, achieving a `process_score` of 0.55 (5/9) but failed to publish due to an unspecified rejection.  
- Starting stock included `assembled_plan`, `wall_axes`, and `source_sheets`, but no `wall_solids` or `metric_mosaic` (critical for complete_model).  
- The untested possibility of requiring `extrude_walls` or `calibrate_mosaic` is not ruled out, as the rejection could stem from missing artifacts.  

**Unresolved Cases:**  
- The exact reason for publication rejection remains ambiguous.  
- Whether `wall_solids` or `metric_mosaic` are mandatory for `complete_model` depends on external rules not explicitly stated in the trajectory.  

**Applicability:**  
This skill applies to instances where the target deliverable requires floor slabs, door openings, and wall networks, but may need additional steps (e.g., wall extrusion or calibration) to meet publication criteria.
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

<trajectory_skill id="R20">


### Provisional Skill: Floor Slab Construction Sequence  
**Supported Rule**: To produce `floor_slabs`, the sequence `split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` is required, given starting stock including `assembled_plan`, `east_metric`, `source_sheets`, `wall_axes`, and `west_metric`.  
**Applicability**: Valid in cases where the starting inventory includes the listed artifacts and the target output is `floor_slabs`.  
**Unresolved Cases**:  
- **Alternative Path**: Could `trace_rooms` be omitted if `room_boundaries` were pre-existing? The evidence here rules out this possibility, as `room_boundaries` is generated by `trace_rooms` (observed in `available_outputs` after step 3).  
- **Untested Possibility**: Could `split_intersections` or `weld_endpoints` be skipped if `wall_network` were already present? This remains untested in this instance, as the trajectory explicitly includes these steps.  
**Observation Basis**: Trajectory R20 (FP11) demonstrates that `split_intersections`, `weld_endpoints`, and `trace_rooms` are prerequisites for `build_floor_slabs`, culminating in successful publication.  
**Caveat**: This sequence is tied to the specific starting stock and deliverable in this instance; generalization requires further validation.
</trajectory_skill>