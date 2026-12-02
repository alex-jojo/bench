<trajectory_skill id="R02">


**Provisional Skill:**  
The sequence of operations `extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs` is required to produce `floor_slabs` for all enclosed rooms, given the starting inventory includes `assembled_plan` and `metric_mosaic`.  

**Observations Establish:**  
- The trajectory confirms that `floor_slabs` (target output) is successfully generated after completing the above steps, with no irreversible failures.  
- The inventory after step 6 includes `floor_slabs`, validating its production via the `build_floor_slabs` tool.  
- The `assembled_plan` and `metric_mosaic` (starting_stock) are reused throughout, aligning with the rule that starting outputs are available for reuse.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `floor_slabs` be generated directly from `assembled_plan` without tracing rooms or building wall footprints?  
- **Ruled Out:** The trajectory explicitly uses `trace_rooms` and `build_wall_footprints` to derive `room_boundaries` and `wall_footprints`, which are prerequisites for `build_floor_slabs` (as per tool dependencies). Without these steps, `floor_slabs` cannot be produced, as evidenced by the necessity of `room_boundaries` in the final inventory.  

**Alternative Explanations Preserved:**  
- The success of `build_floor_slabs` could depend on `wall_network` (from `weld_endpoints`) rather than `wall_footprints`, but the trajectory confirms `wall_network` is present in the inventory.  
- The use of `metric_mosaic` for calibration (via `calibrate_mosaic`) is not explicitly required here, but the starting_stock includes it, allowing flexibility in later steps.  

**Applicability:**  
This skill applies to work orders requiring floor slabs for enclosed rooms when `assembled_plan` and `metric_mosaic` are available, and the sequence of wall-related operations is necessary to derive room boundaries and structural footprints.
</trajectory_skill>

<trajectory_skill id="R10">


**Provisional Skill:**  
**Sequence of Operations for Complete Floor-Plan Model**  
The trajectory establishes that the required deliverable ("complete_model") is achieved by first tracing room boundaries (`trace_rooms`), then building floor slabs (`build_floor_slabs`), resolving door positions (`resolve_door_positions`), cutting openings into walls (`cut_openings`), and finally publishing the assembled model. This sequence ensures all artifacts (room_boundaries, floor_slabs, door_positions, walls_with_openings) are generated and validated before submission.  

**Supported Rules:**  
1. **Room Boundaries Precedence:** `trace_rooms` must be executed first to generate `room_boundaries`, which are required for subsequent floor slab construction.  
2. **Door Position Resolution:** `resolve_door_positions` is necessary to locate openings in model coordinates before `cut_openings` can modify wall solids.  
3. **Publish Finality:** `publish` is only valid when all required outputs (e.g., `walls_with_openings`, `floor_slabs`) are confirmed in `available_outputs`.  

**Untested Possibility:**  
The trajectory does not include calibration of fragments (`calibrate_east_sheet`, `calibrate_west_sheet`), despite their presence in the starting stock. This suggests that calibration may not be required in this instance, though the evidence does not rule out its potential utility in other scenarios.  

**Evidence-Ruled-Out Cases:**  
- **Split Axes Redundancy:** `split_intersections` was not executed, as `split_axes` was already in the starting stock.  
- **Wall Network Omission:** `weld_endpoints` was skipped, as `wall_network` was pre-existing.  

**Alternative Explanations:**  
The success of the trajectory could alternatively be attributed to the pre-existing availability of `assembled_plan` and `metric_mosaic`, which may have bypassed the need for intermediate steps like `stitch_sheets` or `calibrate_mosaic`. However, the observed sequence explicitly relies on the specified tools to achieve the deliverable.
</trajectory_skill>

<trajectory_skill id="R12">


**Provisional Skill:**  
The sequence of operations `weld_endpoints`, `build_wall_footprints`, `trace_rooms`, and `build_floor_slabs` is required to generate `floor_slabs` when starting with `assembled_plan`, `split_axes`, and `wall_axes`.  

**Observations Establish:**  
- The trajectory successfully produced `floor_slabs` via the stated steps, confirming that these operations are sufficient under the given conditions.  
- The `weld_endpoints` step generated `wall_network`, which was used in subsequent steps (e.g., `build_wall_footprints`).  
- `trace_rooms` produced `room_boundaries`, which are necessary for defining room-specific floor slabs.  

**Untested Possibility:**  
Could `build_floor_slabs` be applied directly without `weld_endpoints` or `trace_rooms`? The evidence does not rule this out, as the trajectory’s success does not preclude alternative paths (e.g., skipping `weld_endpoints` if `wall_network` is bypassed).  

**Evidence Rules Out:**  
- Reusing `wall_solids` or `cut_openings` is invalid, as these outputs are not in the starting stock or confirmed inventory during the trajectory.  
- Skipping `trace_rooms` would prevent the generation of `room_boundaries`, which are required for the `build_floor_slabs` step in this instance.  

**Alternative Explanations:**  
- The success of `build_floor_slabs` might depend on the presence of `wall_axes` and `split_axes`, which are explicitly provided in the starting stock.  
- The `publish` step was valid because all required outputs (`floor_slabs`) were confirmed in the inventory at submission.
</trajectory_skill>

<trajectory_skill id="R14">


**Provisional Skill:**  
The sequence of steps `trace_rooms`, `resolve_door_positions`, and `cut_openings` is required to generate `walls_with_openings` as the deliverable.  

**Observations:**  
- **Confirmed Rules:**  
  - `trace_rooms` (produces `room_boundaries`) must precede `resolve_door_positions` (produces `door_positions`), which in turn must precede `cut_openings` (produces `walls_with_openings`).  
  - The tool `cut_openings` is explicitly designed to act on `wall_solids` and `door_positions` to create `walls_with_openings`.  
  - The final `publish` action is valid only when `walls_with_openings` is in the confirmed inventory.  

- **Ruled-Out Possibility:**  
  - Skipping `resolve_door_positions` before `cut_openings` would fail, as the trajectory shows that `cut_openings` requires `door_positions` as an input.  

- **Untested Possibility:**  
  - Whether `cut_openings` could achieve the same result without `resolve_door_positions` (e.g., via alternative input sources). The trajectory does not explore this, so it remains unverified.  

**Alternative Explanations:**  
- `trace_rooms` might have been unnecessary if `wall_axes` or `wall_network` directly provided room boundaries, but the trajectory confirms `room_boundaries` is explicitly required for `resolve_door_positions`.  
- The order of `split_intersections` or `stitch_sheets` could affect `wall_solids`, but the trajectory does not test this, leaving it unresolved.  

**Applicability:**  
This skill applies to work orders requiring precise opening cuts in walls, where door positions must be resolved before modifying wall solids.
</trajectory_skill>

<trajectory_skill id="R19">


**Provisional Skill:**  
**"Generate walls with scheduled openings by extruding walls, resolving door positions, and cutting openings."**  

**Supported Rules:**  
- **Extrude walls** (`extrude_walls`) produces `wall_solids`, which is a prerequisite for `cut_openings` to create `walls_with_openings`.  
- **Resolve door positions** (`resolve_door_positions`) identifies openings in model coordinates, enabling `cut_openings` to act on them.  
- **Cut openings** (`cut_openings`) directly generates the required output `walls_with_openings` when `wall_solids` and `door_positions` are available.  
- **Publish** (`publish`) is triggered only when all artifacts (including `walls_with_openings`) are confirmed in the inventory.  

**Tested Possibility:**  
The sequence of `extrude_walls → resolve_door_positions → cut_openings` successfully produces `walls_with_openings` (step 3) and completes the work order (step 4). This path is validated by the terminal `publication_accepted` outcome.  

**Untested Possibility:**  
Alternative calibration steps (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`, or `calibrate_mosaic`) could have been used to prepare the drawing, but the trajectory relies on pre-existing outputs like `assembled_plan` and `metric_mosaic` from the starting stock. These tools are not required here, as the task is completed without needing recalibration.  

**Unresolved Cases:**  
- The role of `split_axes` or `wall_axes` in defining openings is not explicitly addressed in the trajectory.  
- Whether `weld_endpoints` or `trace_rooms` could alter the wall structure without affecting the final output remains unexplored.  

**Observations Cited:**  
- Trajectory ID: `R19`  
- Key outputs: `wall_solids` (step 1), `door_positions` (step 2), `walls_with_openings` (step 3).  
- Final submission confirms `walls_with_openings` is in the confirmed inventory.
</trajectory_skill>