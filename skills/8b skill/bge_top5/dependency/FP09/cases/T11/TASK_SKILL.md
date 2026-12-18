<trajectory_skill id="R02">


### Provisional Skill: Floor Slab Construction Workflow  
**Supported Rules:**  
1. **Calibration and Assembly**: To generate `floor_slabs`, the east and west fragments must first be calibrated (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitched into an `assembled_plan`. This ensures alignment of coordinate systems.  
2. **Wall Network Formation**: Extracting wall axes (`extract_wall_axes`), splitting intersections (`split_intersections`), and welding endpoints (`weld_endpoints`) are required to create a coherent `wall_network`, which is a prerequisite for tracing rooms.  
3. **Room Boundaries and Floor Slabs**: Tracing rooms (`trace_rooms`) produces `room_boundaries`, which directly feeds into building floor slabs (`build_floor_slabs`).  

**Observations Establish:**  
- The trajectory confirms that calibrating both fragments (`east_metric`, `west_metric`) and stitching them (`assembled_plan`) is critical for subsequent steps.  
- The sequence `extract_wall_axes → split_intersections → weld_endpoints` is necessary to form a valid `wall_network` before tracing rooms.  
- `trace_rooms` and `build_floor_slabs` are consecutive steps, with no alternative tools listed in the tools list for room boundary detection or slab construction.  

**Unresolved Cases:**  
- **Alternative Calibration**: If starting stock included pre-calibrated fragments (e.g., `east_metric` and `west_metric`), the `calibrate_east_sheet`/`calibrate_west_sheet` steps could be omitted. However, this trajectory explicitly requires calibration.  
- **Direct Floor Slab Construction**: The `build_floor_slabs` tool depends on `room_boundaries`, which may theoretically be derived from other methods (e.g., `wall_solids` + `cut_openings`), but the evidence here only validates the `trace_rooms` pathway.  

**Tested vs. Untested Possibilities:**  
- **Tested**: The workflow in this trajectory succeeds, confirming the necessity of the ordered steps.  
- **Untested**: Using `wall_solids` with `cut_openings` to infer room boundaries (instead of `trace_rooms`) remains unvalidated in this instance.  

**Applicability**: This skill applies to work orders requiring `floor_slabs` as the deliverable, provided the starting stock includes source sheets and at least one calibrated fragment.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Floor Slabs Require Explicit Construction**

**Supported Rules:**  
1. **floor_slabs are a mandatory deliverable** for task completion, as the `publish` tool failed due to their absence in the inventory.  
2. **Building floor slabs** (`build_floor_slabs`) must occur **after** wall-related operations (e.g., `extract_wall_axes`, `extrude_walls`) to align with spatial dependencies.  

**Observations:**  
- Trajectory R06 failed to produce `floor_slabs`, despite completing steps like `stitch_sheets` and `extract_wall_axes`.  
- The `publish` tool rejected the deliverable because `floor_slabs` were not in the inventory, confirming their necessity.  

**Unresolved Cases:**  
- **Order of operations**: While `build_floor_slabs` is implied to be required, the exact dependencies (e.g., whether wall solids or axes must precede it) are untested.  
- **Alternative paths**: Could `floor_slabs` be derived from other outputs (e.g., `assembled_plan`)? The evidence rules this out, as `floor_slabs` is explicitly listed as the required output.  

**Caveats:**  
- A single failure (R06) does not establish an "always" rule; other trajectories might succeed without `build_floor_slabs` if conditions differ.  
- The absence of `wall_solids` or `room_boundaries` in the trajectory complicates determining if wall-related steps are prerequisites for floor slab construction.  

**Applicability:**  
This skill applies to instances where `floor_slabs` are explicitly required, and the inventory lacks them despite completing calibration and wall-processing steps.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Constructing a Complete Floor-Plan Model  
**Supported Rules:**  
1. **Sequential Dependency Chain:**  
   - `trace_rooms` → `room_boundaries` (required for floor slab construction).  
   - `build_floor_slabs` (requires `room_boundaries`).  
   - `build_wall_footprints` → `extrude_walls` → `wall_solids` (required for `cut_openings`).  
   - `cut_openings` (requires `wall_solids` and `door_positions`).  
   - Final assembly via `publish` depends on all components: `floor_slabs`, `walls_with_openings`, and `assembled_plan`.  

2. **Calibration Prerequisites:**  
   - `calibrate_east_sheet` and `calibrate_west_sheet` (not explicitly used in this trajectory) are inferred as prerequisites for `stitch_sheets` (not called here), but their absence does not invalidate the workflow since `assembled_plan` is already in starting_stock.  

**Unresolved Cases:**  
- **Alternative Path:** Could `cut_openings` be performed before `extrude_walls`? The evidence rules this out, as `wall_solids` is a prerequisite for `cut_openings` (observed in step 5).  
- **Untested Possibility:** If `split_intersections` or `weld_endpoints` were required, their absence might delay wall network completion, but the trajectory assumes `wall_network` is already available in starting_stock.  

**Observations:**  
- Trajectory **R09** confirms the workflow succeeds by sequentially generating required outputs without conflicts.  
- The `publish` tool is valid only when all artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are present, as enforced by the final step.  

**Applicability:** This skill applies to instances where starting_stock includes `assembled_plan`, `door_positions`, and wall/room structural outputs, and where the target deliverable requires integrated floor slabs, walls with openings, and calibrated plans.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: **Provisional Rule for Floor Slab Construction**

**Supported Rules:**  
- **`build_floor_slabs` is required** to produce the deliverable `floor_slabs`, which is explicitly stated in the work order.  
- **`floor_slabs` must be generated** before `publish` can succeed, as evidenced by the rejection of the final submission in trajectory R13.  

**Applicability:**  
- This rule applies when the target output `floor_slabs` is required and the inventory lacks it.  
- The tool `build_floor_slabs` must be called **after** prerequisite steps that establish room boundaries or wall networks (e.g., `trace_rooms`, `weld_endpoints`, or `split_intersections`), though the exact dependencies are untested in this instance.  

**Unresolved Cases:**  
- **Untested Possibility:** Whether `trace_rooms` (which produces `room_boundaries`) is a prerequisite for `build_floor_slabs`. The trajectory R13 did not include `trace_rooms`, but its absence does not definitively rule it out.  
- **Alternative Explanation:** The failure could stem from missing intermediate steps (e.g., `extrude_walls` or `cut_openings`) that indirectly affect slab construction, though the evidence does not confirm this.  

**Citation:**  
- Trajectory R13’s publication rejection confirms `floor_slabs` was absent.  
- The tool `build_floor_slabs` is the sole producer of `floor_slabs`, making its invocation mandatory.  

**Note:** A single instance cannot establish an "always" rule, but the evidence here rules out the possibility that `floor_slabs` could be generated without explicitly invoking `build_floor_slabs`.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill:  
**Sequence for Floor Slab Construction**  
To deliver floor slabs for enclosed rooms, the following steps are required in this instance:  
1. **Weld endpoints** to form a wall network (`wall_network`).  
2. **Trace rooms** to identify room boundaries (`room_boundaries`).  
3. **Build floor slabs** using the room boundaries.  

**Observations Establish:**  
- The trajectory successfully completes the task by executing `weld_endpoints`, `trace_rooms`, and `build_floor_slabs` in sequence.  
- The availability of `wall_network` (from `weld_endpoints`) and `room_boundaries` (from `trace_rooms`) is critical for `build_floor_slabs` to produce `floor_slabs`.  
- The starting_stock included `wall_axes` and `split_axes`, but these were not used, suggesting alternative workflows (e.g., using `split_intersections` or `extract_wall_axes`) are untested in this context.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Using `split_intersections` or `extract_wall_axes` to derive wall data instead of `weld_endpoints`.  
- **Ruled Out:** Skipping `trace_rooms` would leave no room boundaries, making `build_floor_slabs` impossible.  

**Alternative Explanations:**  
- The success of this sequence does not confirm it is the only valid method. Other workflows (e.g., using `room_boundaries` from a different source) might exist but were not explored in this instance.  
- The reliance on `wall_network` implies that endpoint welding is necessary for this particular configuration of wall data.  

**Applicability:**  
This skill applies to cases where `wall_network` and `room_boundaries` are required inputs for `build_floor_slabs`, as observed in this trajectory.
</trajectory_skill>