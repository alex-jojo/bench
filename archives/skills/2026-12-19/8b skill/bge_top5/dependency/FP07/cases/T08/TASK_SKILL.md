<trajectory_skill id="R01">


### Provisional Skill: Floor Slab Construction Workflow  
**Supported Rules:**  
1. **Sequence Dependency:** Building floor slabs (`build_floor_slabs`) requires prior completion of room boundary tracing (`trace_rooms`) and wall footprint construction (`build_wall_footprints`). This is evidenced by trajectory R01, where `trace_rooms` (step 6) and `build_wall_footprints` (step 5) precede `build_floor_slabs` (step 7).  
2. **Intermediate Steps:** The workflow necessitates assembling sheets (`stitch_sheets`), extracting wall axes (`extract_wall_axes`), splitting intersections (`split_intersections`), and welding endpoints (`weld_endpoints`) to form a coherent wall network (`wall_network`). These steps are validated in R01, where these tools are executed sequentially to enable subsequent operations.  
3. **Calibration Prerequisite:** The starting stock includes pre-calibrated fragments (`east_metric`, `west_metric`), suggesting that calibration (`calibrate_east_sheet`, `calibrate_west_sheet`) is not required in this instance. However, this does not rule out its necessity in other cases.  

**Unresolved Cases:**  
- **Extrusion Necessity:** The trajectory does not involve `extrude_walls` or `cut_openings`, yet floor slabs are completed. This implies that wall footprints alone may suffice in some scenarios, but alternative workflows involving extruded walls or openings might exist.  
- **Alternative Calibration Paths:** While pre-calibrated sheets are used here, other instances might require explicit calibration steps (e.g., `calibrate_mosaic`) to align fragments.  

**Observations:**  
- Trajectory R01 successfully completes the task without irreversible failures, confirming the validity of the sequence.  
- The `publish` tool is applied only after `floor_slabs` is generated, ensuring all required outputs are present.  

**Applicability:** This workflow applies to instances with pre-calibrated fragments and where wall footprints and room boundaries are directly derivable from the plan. It does not generalize to cases requiring extrusion or additional calibration.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
1. **Extrude walls first** to generate `wall_solids` (required for subsequent operations like `cut_openings`).  
2. **Trace rooms** after extruding walls to define `room_boundaries` (ensures rooms are identified based on solid wall structures).  
3. **Build floor slabs** after tracing rooms to align `floor_slabs` with room boundaries.  
4. **Resolve door positions** before cutting openings to determine precise locations for `walls_with_openings`.  
5. **Cut openings** using resolved door positions and wall solids to create final wall structures.  
6. **Publish** only after all components (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) are available.  

**Applicability:**  
This sequence is valid for cases where the starting stock includes `assembled_plan`, `wall_network`, and fragmented metrics (`east_metric`, `west_metric`). It assumes the need to extrude walls before modifying them (e.g., cutting openings) and that room tracing depends on solid wall geometry.  

**Unresolved Cases:**  
- **Alternative order:** Could `trace_rooms` be performed before `extrude_walls`? The evidence does not test this, so it remains unverified.  
- **Dependency gaps:** If `wall_solids` were missing, `cut_openings` would fail, but this case confirms the sequence works.  

**Cited Observations:**  
- Trajectory R10 successfully completes the task without irreversible failures, confirming the validity of the sequence.  
- All intermediate outputs (e.g., `wall_solids`, `room_boundaries`, `walls_with_openings`) are produced in the correct order.  

**Note:** This skill is context-specific to the given instance and does not generalize to all possible workflows.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Room Boundary Tracing as a Prerequisite for Floor Slab Construction

**Supported Rule:**  
To produce `floor_slabs`, the operation `trace_rooms` (which generates `room_boundaries`) must be completed **before** `build_floor_slabs`. This sequence ensures that enclosed room boundaries are defined prior to slab creation.  

**Observations from Trajectory R13 (FP07):**  
1. **Step 3** explicitly uses `trace_rooms` to generate `room_boundaries`, which becomes an available output.  
2. **Step 4** invokes `build_floor_slabs` immediately after `room_boundaries` is available, confirming its dependency.  
3. The `floor_slabs` output is successfully produced and included in the final inventory, validated by the `publish` tool in **Step 5**.  

**Untested Possibility:**  
Alternative workflows might bypass `trace_rooms` if room boundaries are inferred from other outputs (e.g., `wall_network` or `assembled_plan`). However, this trajectory rules out such a path, as `room_boundaries` is explicitly required for `build_floor_slabs`.  

**Unresolved Case:**  
The dependency of `build_floor_slabs` on `room_boundaries` is established here, but other instances might involve different preconditions (e.g., direct use of `wall_footprints` or `split_axes`). This trajectory does not address those scenarios.  

**Applicability:**  
Valid for workflows where `room_boundaries` are not derivable from existing outputs like `wall_network` or `assembled_plan`. Requires `trace_rooms` to be executed prior to `build_floor_slabs`.  

**Citation:**  
Trajectory R13 (FP07) demonstrates the sequence `trace_rooms → build_floor_slabs` as critical for successful output.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Sequential Processing for Complete Model Assembly**  
**Supported Rules:**  
1. **Room Boundaries Must Precede Floor Slabs:** `trace_rooms` (produces `room_boundaries`) is required before `build_floor_slabs` (produces `floor_slabs`), as `room_boundaries` are a prerequisite for defining floor slab geometry.  
2. **Door Positions Enable Openings:** `resolve_door_positions` (produces `door_positions`) must precede `cut_openings` (produces `walls_with_openings`), as door positions determine where openings are cut in wall solids.  
3. **Integrated Calibration and Assembly:** `stitch_sheets` (produces `assembled_plan`) and calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`) are implicitly required to align fragments, as `assembled_plan` is in the starting stock.  

**Applicability:**  
This sequence applies when the starting inventory includes `assembled_plan`, `wall_axes`, `split_axes`, and wall solids, and the target requires finalizing door openings and floors.  

**Unresolved Cases:**  
- **Alternative Order for Wall Processing:** Could `extrude_walls` (produces `wall_solids`) precede `trace_rooms`? The evidence does not rule this out, as `wall_solids` is in the starting stock.  
- **Dependency on Calibration:** While `assembled_plan` is present, the role of `calibrate_mosaic` (produces `metric_mosaic`) remains untested in this trajectory.  

**Citations:**  
- Trajectory `R16` confirms `trace_rooms → build_floor_slabs → resolve_door_positions → cut_openings → publish` as a valid path.  
- Observations in steps 1–5 validate the necessity of intermediate outputs for subsequent tools.  

**Note:** This skill is instance-specific; other workflows may exist depending on starting stock or tool availability.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: **Room Tracing Precedes Floor Slab Construction**  
**Supported Rule**: To generate `floor_slabs`, the operation `trace_rooms` must be executed after forming a coherent wall network (`wall_network`) via `split_intersections` and `weld_endpoints`, and after constructing wall footprints (`wall_footprints`).  
**Applicability**: This sequence is validated in trajectory R18 (FP07), where `trace_rooms` directly precedes `build_floor_slabs`, and all intermediate steps (splitting axes, welding endpoints, building wall footprints) are completed prior.  
**Unresolved Cases**:  
- **Untested Possibility**: Could `trace_rooms` be skipped if room boundaries are explicitly defined elsewhere?  
- **Ruled Out**: The evidence in R18 confirms that `build_floor_slabs` fails without `trace_rooms` (as `floor_slabs` is only produced after `trace_rooms` completes).  
**Alternative Explanation**: If `room_boundaries` were already available from a different process, `trace_rooms` might be redundant, but this is not tested here. The trajectory assumes `trace_rooms` is required for room identification.  

**Citation**: Trajectory R18 (steps 4–5) confirms `trace_rooms` → `build_floor_slabs` as a valid dependency chain.
</trajectory_skill>