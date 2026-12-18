<trajectory_skill id="R09">


### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
1. **Dependency Chain:**  
   - `extrude_walls` must precede `cut_openings` (wall_solids → walls_with_openings).  
   - `resolve_door_positions` is required before `cut_openings` (door_positions → walls_with_openings).  
   - `trace_rooms` must occur before `build_floor_slabs` (room_boundaries → floor_slabs).  
   - `stitch_sheets` (assembled_plan) and `split_intersections` (split_axes) are foundational inputs for subsequent steps.  

2. **Inventory Utilization:**  
   - Starting_stock items like `assembled_plan`, `wall_network`, and `split_axes` are reused without reprocessing.  
   - `wall_axes` and `wall_footprints` are prerequisites for `extrude_walls` and `cut_openings`.  

**Applicability:**  
This sequence is valid for workflows where:  
- Wall solids and door positions are critical for openings.  
- Room boundaries must be defined before floor slabs are built.  
- Calibration outputs (`east_metric`, `west_metric`) are already aligned via `assembled_plan`.  

**Unresolved Cases:**  
- **Alternative Order:** Could `trace_rooms` be performed after `build_floor_slabs`? The evidence does not rule this out, but the trajectory shows `trace_rooms` precedes `build_floor_slabs`.  
- **Missing Inputs:** If `wall_solids` were absent, `cut_openings` would fail, but the trajectory assumes all starting_stock outputs are available.  

**Cited Trajectory:**  
- **R09** confirms the sequence works when starting_stock includes `assembled_plan`, `split_axes`, `wall_axes`, and `wall_network`.  
- **Observation:** All required outputs (`walls_with_openings`, `floor_slabs`, `room_boundaries`) are generated in order, leading to successful publication.  

**Untested Possibility:**  
If `split_intersections` were omitted, would `wall_network` still suffice for `extrude_walls`? The evidence does not address this, so it remains unresolved.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Wall Openings Workflow  
**Supported Rules:**  
1. **Sequence Dependency:** To produce `walls_with_openings`, the following steps must be executed in order:  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
   - This sequence ensures wall solids (`wall_solids`) are properly formed, door positions are resolved, and openings are cut.  
2. **Intermediate Outputs:** The starting stock (`assembled_plan`, `wall_axes`, `east_metric`, `west_metric`) is sufficient to initiate the workflow, as no additional calibration (e.g., `calibrate_mosaic`) is required in this instance.  

**Unresolved Cases:**  
- **Alternative Orderings:** The evidence does not rule out whether `resolve_door_positions` could precede `extrude_walls` in other configurations.  
- **Tool Redundancy:** The role of `split_intersections` and `weld_endpoints` in forming `wall_network` is critical here, but their necessity might vary depending on preexisting wall geometry.  

**Observations:**  
- Trajectory `R14` successfully achieves `walls_with_openings` by strictly following the above sequence, confirming its validity for this instance.  
- No irreversible failures occurred, and all steps reused available outputs without duplication.  

**Caveat:** This skill applies to cases where wall footprints and door positions are explicitly required. Variations in input data (e.g., pre-existing wall solids) might alter the required steps.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Sequential Processing for Complete Model Assembly**

**Supported Rules:**  
1. **Wall Construction Hierarchy:**  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` is required to generate `wall_solids` and `walls_with_openings`.  
   - *Applicability:* When wall footprints and door positions are prerequisites for wall solids and openings.  
   - *Unresolved:* Does this hierarchy apply universally, or is it contingent on starting stock (e.g., absence of pre-existing wall solids)?  

2. **Door Integration Dependency:**  
   - `resolve_door_positions` must precede `cut_openings` to localize openings in model coordinates.  
   - *Applicability:* When door scheduling is explicit in the starting stock (e.g., `source_sheets`).  
   - *Unresolved:* Could `cut_openings` operate without `door_positions` if openings are defined elsewhere (e.g., via `assembled_plan`)?  

3. **Room Tracing Context:**  
   - `trace_rooms` requires `walls_with_openings` and `wall_network` to define room boundaries.  
   - *Applicability:* When rooms are enclosed by walls with openings.  
   - *Unresolved:* Could `trace_rooms` bypass `cut_openings` if openings are inferred from `wall_network` alone?  

4. **Floor Slab Finalization:**  
   - `build_floor_slabs` must occur after all wall-related steps to ensure spatial alignment.  
   - *Applicability:* When floor slabs depend on finalized wall geometries.  
   - *Unresolved:* Could floor slabs be constructed earlier if decoupled from wall workflows?  

**Evidence-Based Exclusions:**  
- **Calibration Steps (`calibrate_east_sheet`, `calibrate_west_sheet`):** Not used in this trajectory, suggesting they are irrelevant when `assembled_plan` and `split_axes` are already present in starting stock.  
- **Redundant Operations:** Repeating steps (e.g., `extrude_walls`) voids the candidate, confirming single-use constraints.  

**Alternative Explanations:**  
- The absence of `metric_mosaic` or `stitch_sheets` implies the assembled plan was pre-registered, bypassing calibration.  
- `trace_rooms` might alternatively use `room_boundaries` directly from `assembled_plan` if rooms are explicitly defined.  

**Applicability Constraints:**  
This skill assumes starting stock includes `assembled_plan`, `wall_network`, and `source_sheets`. Variations in starting stock (e.g., missing `wall_footprints`) would require divergent workflows.  

**Citation:**  
Trajectory `R16` (FP05) demonstrates the sequence as valid, but no single example confirms universal rules.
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

<trajectory_skill id="R20">


### Provisional Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `build_wall_footprints` → `extrude_walls` → `cut_openings` is required. This chain leverages existing inputs like `door_positions` (for openings) and `wall_network` (for wall structure) from the starting stock.  

**Applicability**: Valid when the starting inventory includes `assembled_plan`, `door_positions`, `split_axes`, `wall_network`, and `wall_axes` (as in this instance). The workflow assumes wall footprints and solids are foundational to openings.  

**Unresolved Cases**:  
- **Alternative Path**: Could `cut_openings` bypass `extrude_walls` if wall solids are derived differently? The evidence rules this out here, as `wall_solids` is explicitly generated.  
- **Missing Inputs**: If `door_positions` were absent, this sequence would fail, but the starting stock includes it.  

**Citation**: Trajectory `R20` confirms success with this sequence, but does not generalize to all scenarios (e.g., cases without `wall_network`).
</trajectory_skill>