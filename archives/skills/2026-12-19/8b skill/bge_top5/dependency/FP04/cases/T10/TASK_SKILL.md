<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution Dependency Chain  
**Supported Rules:**  
1. **Calibration Precedence:** `calibrate_mosaic` must precede `resolve_door_positions` to ensure coordinate alignment.  
2. **Wall Network Requirement:** `resolve_door_positions` depends on `weld_endpoints` (which requires `split_intersections` and `extract_wall_axes`) to establish a coherent wall network.  
3. **Assembled Plan Foundation:** `assembled_plan` (from `stitch_sheets`) is a prerequisite for all subsequent steps, including `trace_rooms` and `resolve_door_positions`.  

**Observations Establish:**  
- In trajectory R01, `resolve_door_positions` (step 6) succeeds only after `weld_endpoints` (step 4), which itself relies on `split_intersections` (step 3) and `extract_wall_axes` (step 2). This confirms a dependency chain:  
  `stitch_sheets` → `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `resolve_door_positions`.  
- The availability of `assembled_plan` in starting_stock validates its role as a foundational input, bypassing the need to reprocess source sheets.  

**Untested Possibilities:**  
- Could `trace_rooms` or `resolve_door_positions` operate independently of `weld_endpoints` in alternative workflows? The evidence does not rule this out, as the trajectory only demonstrates one valid path.  
- Might `calibrate_mosaic` be replaced by separate calibration of fragments (e.g., `calibrate_east_sheet` and `calibrate_west_sheet`) without compromising outcomes? This remains untested.  

**Ruled-Out Cases:**  
- Attempting `resolve_door_positions` before `weld_endpoints` would fail due to missing wall network data (confirmed by the irreversible failure mechanism in the interface rules).  
- Reusing unprocessed source sheets (not `assembled_plan`) would void the candidate, as starting_stock explicitly includes only `assembled_plan` and `source_sheets` (with `assembled_plan` being the active input).  

**Alternative Explanations Preserved:**  
- The sequence might vary if additional tools (e.g., `build_wall_footprints`, `extrude_walls`) are integrated, though they are not used in this trajectory.  
- Coordinate resolution could theoretically bypass `trace_rooms` if door positions are directly inferred from `wall_axes` or `split_axes`, but this is unverified.  

This skill applies to workflows requiring door position tables, emphasizing the necessity of calibration, wall network integrity, and plan assembly as non-negotiable prerequisites.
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

<trajectory_skill id="R20">


### Provisional Skill:  
**Sequence for Walls with Openings**  
To produce `walls_with_openings`, first extrude walls (`extrude_walls`) to generate `wall_solids`, then resolve door positions (`resolve_door_positions`) to determine opening locations, and finally cut openings (`cut_openings`). This sequence is supported by trajectory R20, where these steps were executed in order to meet the required output.  

### Observations:  
- **Established**: The trajectory confirms that `extrude_walls` (step 1) and `resolve_door_positions` (step 2) are prerequisites for `cut_openings` (step 3). The availability of `door_positions` after step 2 enables the successful execution of `cut_openings` in step 3.  
- **Untested Possibility**: Alternative workflows might exist where door positions are inferred without explicitly resolving them (e.g., pre-existing data). However, this instance rules out skipping `resolve_door_positions` as a valid shortcut, since its absence would leave `cut_openings` without required input.  
- **Alternative Explanations**: If `door_positions` were already available from another source (e.g., `room_boundaries`), `resolve_door_positions` could be omitted. However, the trajectory’s success depends on this step, so its necessity is context-specific.  

### Applicability:  
This sequence applies when door positions are not pre-defined and require explicit resolution. It does not generalize to all scenarios, as other workflows might bypass `resolve_door_positions` under different conditions.  

### Citation:  
Trajectory R20 (FP04) demonstrates the validity of this sequence, but no single example establishes universal rules.
</trajectory_skill>