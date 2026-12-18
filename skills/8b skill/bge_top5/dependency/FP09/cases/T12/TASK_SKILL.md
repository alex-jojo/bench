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

<trajectory_skill id="R18">


### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
1. **Floor and Wall Construction Sequence:**  
   - `build_floor_slabs` must precede `build_wall_footprints` and `extrude_walls` to ensure floor slabs are available for subsequent wall operations.  
   - `extrude_walls` (generating `wall_solids`) must occur before `resolve_door_positions` and `cut_openings` to provide the necessary wall geometry for door placement and openings.  

2. **Door Integration Requirement:**  
   - `resolve_door_positions` (producing `door_positions`) is a prerequisite for `cut_openings` (producing `walls_with_openings`), as door positions define where openings are created.  

3. **Final Publication Dependency:**  
   - `publish` requires all intermediate outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, and `assembled_plan`) to be present in the inventory.  

**Applicability:**  
This sequence is valid for work orders with starting_stock including `assembled_plan`, `east_metric`, `room_boundaries`, `split_axes`, `wall_axes`, `wall_network`, and `west_metric`. It assumes the target deliverable (`complete_model`) requires fully constructed floors, walls with openings, and calibrated fragments.  

**Unresolved Cases:**  
- **Alternative Order of Wall Operations:**  
  - Could `split_intersections` or `weld_endpoints` be applied earlier to modify wall networks before extrusion? The trajectory does not test this, so it remains unverified.  
- **Exclusion of Wall Footprints:**  
  - The trajectory skips `build_wall_footprints` in favor of `wall_network` and `wall_axes`. Whether `wall_footprints` is redundant or optional depends on untested configurations.  

**Evidence-Based Exclusions:**  
- **No Reuse of Completed Tools:**  
  - Tools like `build_floor_slabs` and `extrude_walls` are single-use. Repeating them (e.g., rebuilding floors after walls) would void the candidate, as observed in the trajectory’s success.  
- **Calibration Independence:**  
  - `calibrate_east_sheet` and `calibrate_west_sheet` are not used in this workflow, indicating they are irrelevant for this instance’s target deliverable.  

**Caveats:**  
This skill applies to the specific instance (FP09, trajectory R18) and does not generalize to all scenarios. For example, workflows requiring `calibrate_mosaic` or `stitch_sheets` would differ.
</trajectory_skill>

<trajectory_skill id="R19">


### Skill: Completing the Floor-Plan Model  
**Supported Rule:** To deliver a complete model (`complete_model`), the workflow requires **extruding walls into solids** (`extrude_walls → wall_solids`), **cutting openings** (`cut_openings → walls_with_openings`), and **building floor slabs** (`build_floor_slabs → floor_slabs`) after assembling the plan and splitting axes. These steps are necessary to satisfy the target deliverable.  

**Observations:**  
- Trajectory `R19` failed at `publish` because the inventory lacked `wall_solids`, `walls_with_openings`, and `floor_slabs`.  
- The trajectory included `assembled_plan` and `split_axes` but omitted critical steps for walls and floors.  
- The `calibrate_mosaic` tool was unused, suggesting the assembled plan alone is insufficient for calibration.  

**Unresolved Cases:**  
- **Alternative Explanation:** The absence of `door_positions` (required for `cut_openings`) might imply unresolved door scheduling, but the trajectory did not attempt `resolve_door_positions`. This could be a missing step or an untested possibility.  
- **Rule Applicability:** The failure rules out skipping `extrude_walls` and `build_floor_slabs` for the target deliverable. However, the exact interplay between `split_axes`, `wall_network`, and `wall_solids` remains untested.  

**Applicability:** This skill applies when the inventory includes `assembled_plan` and `split_axes` but lacks wall solids, openings, or floors. It does not establish an "always" rule, as other workflows might differ.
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