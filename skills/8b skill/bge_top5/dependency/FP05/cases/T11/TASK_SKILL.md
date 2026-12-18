<trajectory_skill id="R02">


### Skill: Sequential Processing for Floor Slabs  
**Supported Rule:**  
To deliver `floor_slabs`, the following steps must be executed in order:  
1. **Stitch sheets** (`stitch_sheets`) to create an assembled plan.  
2. **Extract wall axes** (`extract_wall_axes`) from the assembled plan.  
3. **Split intersections** (`split_intersections`) to refine axes.  
4. **Weld endpoints** (`weld_endpoints`) to form a wall network.  
5. **Build wall footprints** (`build_wall_footprints`) using the network.  
6. **Trace rooms** (`trace_rooms`) to identify room boundaries.  
7. **Build floor slabs** (`build_floor_slabs`) based on room boundaries.  

**Applicability:**  
This sequence is valid when starting stock includes `east_metric`, `west_metric`, and `source_sheets`, and the target is `floor_slabs`. The trajectory (R02) confirms this workflow produces the required output without voiding candidates.  

**Unresolved Cases:**  
- **Alternative order:** Could `trace_rooms` be executed before `build_wall_footprints`? The trajectory rules this out, as `wall_footprints` is a prerequisite for `trace_rooms`.  
- **Missing steps:** If `split_intersections` is skipped, `wall_network` cannot be formed, blocking subsequent steps.  
- **Parallel paths:** No evidence exists to confirm if steps like `calibrate_mosaic` or `resolve_door_positions` could substitute for this sequence.  

**Observation Cite:**  
Trajectory R02’s success validates the sequence, while missing any step (e.g., omitting `stitch_sheets`) would leave `assembled_plan` unavailable, halting downstream processing.
</trajectory_skill>

<trajectory_skill id="R12">


### Skill: Sequential Dependency for Floor Slabs Construction  
**Supported Rule**:  
To produce `floor_slabs`, the following steps must be completed in sequence:  
1. `split_intersections` → 2. `weld_endpoints` → 3. `build_wall_footprints` → 4. `trace_rooms` → 5. `build_floor_slabs`.  
This sequence is inferred from trajectory **R12**, where these steps were executed in order and resulted in successful delivery of `floor_slabs`.  

**Observations**:  
- The trajectory confirms that `trace_rooms` (producing `room_boundaries`) is a prerequisite for `build_floor_slabs`.  
- `build_wall_footprints` is required before `trace_rooms`, as `wall_footprints` were generated prior to room boundary extraction.  
- `split_intersections` and `weld_endpoints` establish the wall network (`wall_network`), which underpins subsequent wall-related operations.  

**Untested Possibilities**:  
- Could `wall_network` alone suffice for `trace_rooms` without `build_wall_footprints`?  
- Might `split_intersections` be omitted if `wall_network` is already available?  

**Ruled Out Cases**:  
- `build_floor_slabs` cannot be executed without `trace_rooms` (as `room_boundaries` are explicitly required for floor slab creation in this instance).  
- Reordering steps (e.g., skipping `split_intersections`) would void the workflow, as evidenced by the irreversible failure of repeated operations in the rules.  

**Applicability**:  
This rule applies to instances where `assembled_plan`, `east_metric`, and `west_metric` are available as starting stock, and the target is to deliver `floor_slabs`. Alternative paths may exist, but this sequence is validated by the successful trajectory.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: Floor Slab Construction Dependency  
**Supported Rule**: To produce `floor_slabs`, the intermediate outputs `room_boundaries` (from `trace_rooms`) and `wall_solids` (from `extrude_walls`) are required.  
**Applicability**: This rule applies when the target deliverable is `floor_slabs` and the inventory lacks `room_boundaries` or `wall_solids`.  
**Unresolved Case**: The trajectory failed to execute `trace_rooms` or `extrude_walls`, leaving `floor_slabs` ungenerated. This does not rule out the possibility that `floor_slabs` could be built from alternative inputs (e.g., direct modeling of room footprints), but the evidence here confirms the necessity of `room_boundaries` and `wall_solids` in this instance.  
**Citation**: Trajectory R13 (FP05) failed publication because `floor_slabs` were missing, despite having `assembled_plan`, `wall_axes`, and calibrated sheets. The sequence omitted critical steps (`trace_rooms`, `extrude_walls`) required to derive `room_boundaries` and `wall_solids`, which are prerequisites for `floor_slabs`.  

**Alternative Explanation**: If `wall_footprints` (from `build_wall_footprints`) were available instead of `wall_axes`, could `wall_solids` be generated directly? The evidence does not confirm or deny this, as the trajectory did not test this path.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Floor Slab Construction Sequence

**Supported Rule**:  
To deliver floor slabs for all enclosed rooms (`floor_slabs`), the following sequence is required:  
1. **Weld endpoints** to form a wall network (`wall_network`).  
2. **Build wall footprints** (`wall_footprints`).  
3. **Trace rooms** to identify room boundaries (`room_boundaries`).  
4. **Build floor slabs** directly from the traced room boundaries.  

**Applicability**:  
This sequence is valid when the starting inventory includes `assembled_plan`, `split_axes`, `wall_axes`, and metric calibrations (`east_metric`, `west_metric`). It assumes wall footprints and room boundaries are derived from the plan and axes, bypassing steps like `extrude_walls` or `cut_openings`.  

**Unresolved Cases**:  
- **Alternative Path**: Could `wall_solids` (from `extrude_walls`) replace `wall_footprints`? The evidence does not test this, as the trajectory skips extrusion.  
- **Dependency on Metrics**: The use of `east_metric` and `west_metric` suggests calibration is required for alignment, but their exact role in floor slab construction remains untested.  

**Cited Evidence**:  
Trajectory `R18` (FP05) successfully executed this sequence, producing `floor_slabs` without failure. The inventory at step 4 included all intermediate outputs, confirming the workflow’s validity under these conditions.  

**Note**: This rule applies to the recorded instance but cannot be generalized as an "always" rule. Other workflows may vary based on starting stock or tool availability.
</trajectory_skill>

<trajectory_skill id="R19">


### Skill: Completing a Floor-Plan Model Requires Extruding Walls and Building Floors  
**Supported Rules**:  
1. **Wall Solids are Mandatory**: The `extrude_walls` tool must be used to generate `wall_solids` before cutting openings (`cut_openings`) or resolving door positions (`resolve_door_positions`). The absence of `wall_solids` in the final inventory (trajectory R19) directly rules out the possibility of completing the model.  
2. **Floor Slabs are Required**: The `build_floor_slabs` tool must be executed to produce `floor_slabs`, as the target deliverable explicitly includes "room floors." Trajectory R19 omitted this step, leaving `floor_slabs` unproduced.  
3. **Door Openings Depend on Wall Solids**: `cut_openings` requires `wall_solids` as input (observed in step 6 of R19, where `walls_with_openings` was not generated). The missing `wall_solids` invalidates the possibility of resolving door positions.  

**Unresolved Cases**:  
- **Alternative Path**: Could `resolve_door_positions` be applied to `wall_axes` instead of `wall_solids`? The evidence rules this out, as `cut_openings` explicitly depends on wall solids (step 6 of R19 shows `walls_with_openings` was never produced).  
- **Order of Operations**: The trajectory assumed `weld_endpoints` and `split_intersections` were sufficient for wall networks, but the absence of `wall_solids` suggests that wall extrusion must precede these steps.  

**Citations**:  
- Trajectory R19’s failed publication confirms that `floor_slabs` and `wall_solids` were missing (step 6 observation).  
- The absence of `walls_with_openings` and `door_positions` in the final inventory (step 6) rules out door-related processing as a viable alternative.  

**Applicability**: This skill applies to instances where the starting stock includes fragmented sheets (e.g., `source_sheets`, `west_metric`) but lacks wall solids or floor slabs. It does not apply to cases where walls are already extruded or floors are pre-built.
</trajectory_skill>