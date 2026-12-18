<trajectory_skill id="R01">


### Provisional Skill: Resolving Door Positions Requires Wall Network Formation

**Supported Rule**:  
To achieve the target output `door_positions`, the trajectory demonstrates that **resolving door positions** (`resolve_door_positions`) must follow the creation of a **wall network** (`wall_network`). This is evidenced by the sequence in trajectory R01, where `weld_endpoints` (producing `wall_network`) precedes `resolve_door_positions` (producing `door_positions`). The wall network is critical for locating openings in model coordinates.

**Applicability**:  
This rule applies when the deliverable requires `door_positions` and the workflow includes assembling wall data (e.g., via `stitch_sheets`, `extract_wall_axes`, `split_intersections`, and `weld_endpoints`). It assumes the availability of calibrated fragments (`east_metric`, `west_metric`) and an assembled plan (`assembled_plan`).

**Unresolved Cases**:  
- **Alternative Pathways**: The trajectory does not use `extrude_walls` or `build_floor_slabs`, yet achieves the target. This suggests that wall network formation alone may suffice for resolving door positions, but further testing is required to confirm if this is a general rule or an instance-specific exception.  
- **Dependency Scope**: The rule does not address whether `build_wall_footprints` or `trace_rooms` are required in other scenarios, as these steps were absent in R01.  

**Ruled Out Possibility**:  
The evidence rules out the necessity of `extrude_walls` or `build_floor_slabs` for resolving door positions in this instance. However, this does not invalidate their use in other workflows, as the single example cannot establish an "always" rule.  

**Citation**:  
Trajectory R01 (FP05) confirms that `resolve_door_positions` succeeds when `wall_network` is present, with no reliance on floor slab or wall solid operations.
</trajectory_skill>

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

<trajectory_skill id="R11">


### Provisional Skill: Door Position Resolution via Wall Network Integration  
**Supported Rules:**  
1. **Sequence Dependency:** To produce `door_positions`, the operations `extract_wall_axes` → `split_intersections` → `weld_endpoints` must precede `resolve_door_positions`. This ensures a coherent wall network (`wall_network`) for accurate door placement.  
   - **Observation (R11):** `resolve_door_positions` succeeded only after `wall_network` was available (Step 4).  
   - **Applicability:** Required when `assembled_plan`, `east_metric`, and `west_metric` are present but `door_positions` is missing.  

2. **Single-Use Processing:** Reusing intermediate outputs (e.g., `wall_axes`, `split_axes`) is valid, but repeating operations (e.g., `extract_wall_axes`) would void the candidate.  
   - **Observation (R11):** No repeated operations were attempted; all steps used unique, completed outputs.  

**Unresolved Cases:**  
- **Alternative Path:** Could `resolve_door_positions` bypass `weld_endpoints` if `wall_solids` were available?  
  - **Evidence Rules Out:** `wall_solids` are not in the starting stock or intermediate outputs of R11.  
  - **Untested Possibility:** If `wall_solids` existed, `cut_openings` might precede `resolve_door_positions`, but this requires additional inputs not present here.  

**Caveats:**  
- This sequence assumes the starting stock includes `assembled_plan`, `east_metric`, and `west_metric`. Variations in initial inputs may require different steps (e.g., `calibrate_mosaic` for aligned fragments).  
- The success of R11 does not confirm this sequence is universally optimal; other trajectories might achieve `door_positions` via unobserved paths.  

**Citation:** Trajectory R11 (Steps 1–5) demonstrates the validity of this skill under the given conditions.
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