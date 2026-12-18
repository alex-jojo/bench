<trajectory_skill id="R09">


### Skill: Constructing a Complete Model Requires Extruding Walls and Cutting Openings  
**Supported Rules**:  
1. **Extrude Walls First**: To generate `walls_with_openings`, the intermediate step `extrude_walls` (producing `wall_solids`) must precede `cut_openings` (which requires `wall_solids` and `door_positions`).  
2. **Door Position Resolution**: `resolve_door_positions` must be executed before `cut_openings` to ensure openings are correctly placed.  
3. **Inventory Completeness**: The `complete_model` deliverable depends on `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `metric_mosaic` being present in the inventory.  

**Applicability**:  
- This trajectory (R09) failed to call `extrude_walls` or `cut_openings`, leaving `walls_with_openings` missing. The `publish` step was rejected because the required artifact was absent.  
- The sequence `extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs → resolve_door_positions` is insufficient without wall extrusion and opening cuts.  

**Unresolved Cases**:  
- **Alternative Path**: Could `walls_with_openings` be derived without `extrude_walls` (e.g., via direct manipulation of `wall_footprints`)? The evidence does not confirm or refute this.  
- **Tool Dependencies**: The absence of `wall_solids` in the trajectory’s inventory suggests `extrude_walls` is mandatory, but this is not explicitly stated in the public tools’ rules.  

**Cited Observations**:  
- Trajectory R09’s final `publish` failed due to missing `walls_with_openings` (step 7).  
- `door_positions` was available (step 6), but `cut_openings` was never invoked.  
- `wall_solids` was never generated, preventing the creation of `walls_with_openings`.  

**Key Inference**:  
The workflow must include `extrude_walls` and `cut_openings` to fulfill the `complete_model` requirement. This trajectory’s omission of these steps invalidates the deliverable, even though other components (e.g., `floor_slabs`, `room_boundaries`) were present.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill:  
**"To generate `floor_slabs`, first weld wall endpoints into a network (`weld_endpoints`), then trace room boundaries (`trace_rooms`), and finally build the slabs using the derived room data."**  

### Observations & Applicability:  
1. **Supported by R11**: The trajectory confirms that `weld_endpoints` → `trace_rooms` → `build_floor_slabs` is a valid sequence. The starting_stock included `wall_axes` and `split_axes`, which were used to produce `wall_network` (via `weld_endpoints`), then `room_boundaries` (via `trace_rooms`), enabling `build_floor_slabs` to complete successfully.  
2. **Rules Out Alternatives**: The absence of `room_boundaries` in starting_stock and its production via `trace_rooms` rules out skipping this step. Similarly, `wall_network` (from `weld_endpoints`) is a prerequisite for `trace_rooms` to function.  
3. **Unresolved Cases**:  
   - If `room_boundaries` or `wall_network` were already present in starting_stock, this sequence might be shortened.  
   - The dependency on `metric_mosaic` (from starting_stock) for calibration is untested here but implied by the workflow.  

### Cautions:  
- This sequence assumes the presence of `assembled_plan` and `split_axes` for `weld_endpoints`.  
- The order of `weld_endpoints` before `trace_rooms` is critical; reversing them would fail due to missing inputs.  
- The skill does not account for cases where `floor_slabs` might require additional steps (e.g., calibrating fragments via `calibrate_east_sheet`).  

**Trajectory ID**: R11 (FP04) confirms the validity of this workflow under the recorded conditions.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Wall Foundation First:** `build_wall_footprints` → `extrude_walls` → `cut_openings` must precede floor slab construction and door positioning.  
   - Observations from trajectory **R12** confirm that wall solids (`wall_solids`) are generated before resolving door positions (`door_positions`) and cutting openings (`walls_with_openings`). This establishes a dependency chain where wall geometry must be finalized before openings are applied.  
   - *Untested possibility:* Could `resolve_door_positions` be performed before `extrude_walls`? The evidence rules this out, as `cut_openings` requires `wall_solids` as input.  

2. **Room Boundaries and Floor Slabs:** `trace_rooms` → `build_floor_slabs` must occur after wall extrusion.  
   - Trajectory **R12** shows `room_boundaries` are produced after `wall_solids`, ensuring room identification aligns with wall geometry. This sequence is critical for accurate floor slab placement.  
   - *Alternative explanation:* Could `build_floor_slabs` be skipped if rooms are not required? The deliverable explicitly demands "room floors," so this step is mandatory.  

3. **Door Openings as Final Step:** `cut_openings` must precede `publish`.  
   - Trajectory **R12** completes `cut_openings` (step 6) before `publish` (step 7), confirming door openings are integral to the final model.  
   - *Untested possibility:* Could door openings be omitted? The work order’s target explicitly requires "all scheduled door openings," so this is ruled out.  

**Unresolved Cases:**  
- The role of `split_intersections` or `stitch_sheets` is untested, as they are not used in trajectory **R12**. Their absence does not invalidate the current skill but leaves room for alternative workflows.  
- The necessity of `calibrate_east_sheet`/`calibrate_west_sheet` is unclear, as the starting stock includes `metric_mosaic`—suggesting calibration may be redundant in this instance.  

**Note:** This skill is provisional and applies to the observed conditions in trajectory **R12**. A single example cannot generalize to all cases, and alternative paths may exist depending on starting stock or deliverable requirements.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill:  
**Sequence for Producing `walls_with_openings`**  
To achieve the deliverable `walls_with_openings`, the following steps are required in this order:  
1. **Extrude walls** (`extrude_walls`) to generate `wall_solids`.  
2. **Trace rooms** (`trace_rooms`) to identify room boundaries (`room_boundaries`).  
3. **Resolve door positions** (`resolve_door_positions`) to determine opening locations (`door_positions`).  
4. **Cut openings** (`cut_openings`) using the resolved door positions to produce `walls_with_openings`.  
5. **Publish** the result once all artifacts are confirmed.  

### Observations & Applicability  
- **Established via R14**: The trajectory confirms that this sequence successfully produces `walls_with_openings` without conflicts. The intermediate outputs (`wall_solids`, `room_boundaries`, `door_positions`) are critical for the final step.  
- **Untested Possibility**: Could `resolve_door_positions` be skipped if door placements are pre-defined? The evidence does not rule this out, as the trajectory assumes door positions are derived from room boundaries.  
- **Evidence Rules Out**: Attempting `cut_openings` before `resolve_door_positions` would fail (missing input). The trajectory’s success validates the dependency chain.  

### Alternative Explanations  
- **Tool Reordering**: Could `trace_rooms` be omitted? Unlikely, as `room_boundaries` are explicitly listed in starting_stock, but the trajectory includes it, suggesting it may be necessary for door position resolution.  
- **Resource Constraints**: The workflow uses 8 work units, leaving 4 unused, implying no strict resource bottleneck in this case.  

This skill applies to instances where `walls_with_openings` is the target and the starting_stock includes `wall_footprints`, `metric_mosaic`, and `assembled_plan`.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill:  
**To produce `walls_with_openings`, the sequence `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required.**  

### Observations:  
1. **Necessity of `wall_solids` and `door_positions`:**  
   - The trajectory successfully generated `walls_with_openings` only after `wall_solids` (via `extrude_walls`) and `door_positions` (via `resolve_door_positions`) were available. This establishes that `cut_openings` depends on both inputs.  
   - **Untested possibility:** Could `door_positions` be derived from other tools (e.g., `split_intersections` or `trace_rooms`)? The evidence rules this out here, as `resolve_door_positions` was explicitly used.  

2. **Order of operations:**  
   - `build_wall_footprints` and `extrude_walls` must precede `resolve_door_positions` and `cut_openings`. The trajectory’s success confirms this sequence, but alternative orderings (e.g., resolving doors before extruding walls) remain untested.  

3. **Exclusion of alternatives:**  
   - The trajectory does not use `calibrate_east_sheet`, `calibrate_west_sheet`, or `stitch_sheets`, suggesting these are irrelevant to the deliverable. However, their absence does not confirm they are always unnecessary—only that they were not required in this instance.  

### Reservations:  
- **Generalizability:** This sequence works for `walls_with_openings` in this case, but other workflows (e.g., using `wall_network` instead of `wall_footprints`) might yield valid results.  
- **Tool redundancy:** `split_intersections` or `weld_endpoints` could theoretically refine wall geometry, but their absence here does not invalidate their potential utility in other contexts.  

**Cited trajectory:** R19 (successful publication of `walls_with_openings`).
</trajectory_skill>