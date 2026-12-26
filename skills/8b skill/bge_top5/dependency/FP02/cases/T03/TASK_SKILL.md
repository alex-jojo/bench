<trajectory_skill id="R02">


### Provisional Skill: **Floor Slabs Construction as a Required Final Step**

**Supported Rules:**  
1. **Mandatory Step:** The `build_floor_slabs` tool is required to produce the deliverable `floor_slabs`, which is explicitly listed as the target output in the work order.  
2. **Dependency Order:** `build_floor_slabs` must be executed **after** `trace_rooms` (which produces `room_boundaries`) to ensure room boundaries are defined before slab construction.  
3. **Publication Condition:** The `publish` tool can only be used when `floor_slabs` is present in the inventory.  

**Applicability:**  
This rule applies to work orders requiring `floor_slabs` as the final deliverable, where the starting stock includes `assembled_plan`, `metric_mosaic`, and `source_sheets` (as in this instance).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `floor_slabs` be generated implicitly via another tool (e.g., `extrude_walls`)? The evidence rules this out, as `extrude_walls` produces `wall_solids`, not slabs.  
- **Alternative Explanation:** If `room_boundaries` are already defined (via `trace_rooms`), could `floor_slabs` be inferred without explicit construction? The rejection of the final `publish` action in this case confirms that explicit `build_floor_slabs` is necessary.  

**Observations from Trajectory R02:**  
- The trajectory omitted `build_floor_slabs`, resulting in its absence from the final inventory.  
- The `publish` step failed due to missing `floor_slabs`, confirming its critical role.  
- Earlier steps (e.g., `trace_rooms`, `cut_openings`) were completed but did not substitute for slab construction.  

**Caveats:**  
This rule is derived from a single failed episode and cannot establish an "always" requirement. Other workflows might prioritize alternative paths (e.g., using `wall_solids` for slabs), but the evidence here invalidates such possibilities.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: **Floor Slabs Construction as a Required Precondition for Publication**  
**Applicability**: When the target deliverable includes "room floors and walls with all scheduled door openings," and the starting_stock lacks explicit floor slab artifacts, **`build_floor_slabs` must be executed before `publish`**.  

**Observations**:  
- The trajectory (R08) completed all wall-related steps (axes extraction, intersections splitting, wall extrusion, door positioning, and openings cutting) but omitted `build_floor_slabs`.  
- The final `publish` action was rejected, implying the `complete_model` required floor slabs (missing from the inventory).  
- The starting_stock included `source_sheets`, `assembled_plan`, and `metric_mosaic` but not `floor_slabs`, which are explicitly produced by `build_floor_slabs`.  

**Untested Possibility**:  
- The `complete_model` might require additional steps (e.g., calibrating fragments or tracing rooms) not addressed in this trajectory.  

**Evidence Rules Out**:  
- Omitting `build_floor_slabs` directly caused the publication rejection, confirming floor slabs are a mandatory component of the deliverable.  

**Alternative Explanations**:  
- The `complete_model` might depend on other untried steps (e.g., `trace_rooms` or `calibrate_mosaic`), but this trajectory’s failure isolates `build_floor_slabs` as the critical missing link.  

**Citation**: Trajectory R08 (FP02) demonstrates that without `build_floor_slabs`, the `complete_model` cannot be fulfilled, even if all wall and door steps are completed.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Extrude Walls First:** `extrude_walls` must precede `cut_openings` to generate `wall_solids`, which are required for scheduling openings.  
2. **Door Position Resolution:** `resolve_door_positions` depends on `wall_network` (from `weld_endpoints`) and `split_axes` to determine openings' coordinates.  
3. **Openings Integration:** `cut_openings` requires both `walls_with_openings` (from `cut_openings`) and `door_positions` to produce finalized walls.  
4. **Floor Slabs Finalization:** `build_floor_slabs` depends on `room_boundaries` (from `trace_rooms`) and `wall_solids` to complete the model.  
5. **Publication Dependency:** `publish` is only valid when `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `metric_mosaic` are all present.  

**Applicability:**  
This sequence applies to work orders requiring a complete model with doors, rooms, and calibrated metrics. It assumes starting_stock includes `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, `wall_footprints`, and `wall_network`.  

**Unresolved Cases:**  
- Alternative sequences (e.g., calibrating sheets before extruding walls) may exist but are untested.  
- The role of `calibrate_east_sheet`/`calibrate_west_sheet` in metric alignment is not explicitly validated here.  

**Citation:**  
Trajectory `R09` (FP02) demonstrates this workflow’s success, with all steps contributing to the `complete_model` target. The terminal `publish` action was accepted, confirming the dependency chain.  

**Note:** This skill is provisional and applies only to the observed conditions. Other workflows may require adjustments based on starting_stock or target deliverables.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Building Floor Slabs Requires Sequential Wall and Room Preparation  

**Supported Rules**:  
1. **Dependency Chain**: To produce `floor_slabs`, the following steps must be completed in sequence:  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`.  
   - This chain ensures wall structures are defined, intersections resolved, endpoints joined, rooms identified, and finally floor slabs generated.  

2. **Inventory Requirements**: The starting stock (`assembled_plan`, `metric_mosaic`, `source_sheets`) must be present to initiate the workflow.  

**Applicability**:  
- Valid for tasks requiring `floor_slabs` as the deliverable, provided the initial inventory includes `assembled_plan` and `metric_mosaic`.  

**Unresolved Cases**:  
- **Alternative Order**: Could `trace_rooms` be performed before `split_intersections`? The trajectory rules this out, as `split_intersections` (step 2) depends on `wall_axes` (step 1), and `trace_rooms` (step 4) requires `wall_network` (step 3).  
- **Missing Inputs**: If `assembled_plan` or `metric_mosaic` is absent, `build_floor_slabs` cannot proceed, but this is not tested in the provided trajectory.  

**Cited Evidence**:  
- Trajectory R11 (instance FP02) demonstrates the sequence and confirms success via `process_score` reaching 1.0.  
- Observations show each step’s output is critical for the next (e.g., `split_axes` → `wall_network`, `room_boundaries` → `floor_slabs`).  

**Note**: This skill applies to the specific instance and conditions described. Generalization requires further validation.
</trajectory_skill>

<trajectory_skill id="R20">


### Skill: Floor-Plan Completion Sequence  
**Supported Rules:**  
1. **Dependent Processing Order:**  
   - `build_floor_slabs` (floor_slabs) must precede `extrude_walls` (wall_solids) and `cut_openings` (walls_with_openings).  
   - `resolve_door_positions` (door_positions) must precede `cut_openings` to locate openings in model coordinates.  
   - `extrude_walls` (wall_solids) is required for `cut_openings` to modify wall solids.  
   - `publish` requires all artifacts: `floor_slabs`, `wall_solids`, `walls_with_openings`, `assembled_plan`, `room_boundaries`, and `metric_mosaic`.  

2. **Inventory Validation:**  
   - Starting stock includes `assembled_plan`, `metric_mosaic`, `room_boundaries`, `split_axes`, `wall_axes`, and `wall_network`, which are prerequisites for downstream steps.  
   - `wall_footprints` must be built before `extrude_walls` to generate wall solids.  

**Unresolved Cases:**  
- **Alternative Order:** Could `split_intersections` or `weld_endpoints` be interleaved without violating dependencies? The trajectory does not test this.  
- **Missing Inputs:** If `wall_solids` were absent, `cut_openings` would fail, but this was not observed here.  

**Observations (R20):**  
- The trajectory successfully completes the workflow with `process_score = 1.0`, confirming the sequence works under the given starting stock.  
- The final publication was accepted (`task_success = true`), validating the dependency chain.  

**Caveats:**  
- This sequence assumes starting stock includes `assembled_plan` and `metric_mosaic`. Variations in initial inventory may require adjustments.  
- `resolve_door_positions` and `cut_openings` are critical for openings but were not tested in isolation.  

This skill applies to instances with similar starting stock and target deliverables.
</trajectory_skill>