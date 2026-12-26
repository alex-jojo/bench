<trajectory_skill id="R01">


**Provisional Skill:**  
**Resolve Door Positions**  
**Applicability:**  
The tool `resolve_door_positions` is used to locate scheduled openings (door positions) in model coordinates, requiring preprocessed wall axes, split intersections, and a wall network. The trajectory confirms this tool produces `door_positions` (step 7) after steps that establish wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and welded endpoints (`weld_endpoints`). The final `publish` action succeeds when `door_positions` is confirmed in `available_outputs`, validating this tool’s role in meeting the target output.  

**Tested Possibility:**  
The sequence of tools (`calibrate_mosaic`, `extract_wall_axes`, `split_intersections`, `weld_endpoints`, `build_wall_footprints`, `trace_rooms`, `resolve_door_positions`) is confirmed to generate `door_positions` without voiding candidates, as no irreversible failures occurred in the trajectory.  

**Untested Possibility:**  
An alternative tool (e.g., `cut_openings` or `extrude_walls`) might resolve door positions if wall solids or openings were directly available earlier, but the trajectory does not include such a scenario. The current evidence rules out this possibility because `resolve_door_positions` was the only tool explicitly called for this task.  

**Alternative Explanation:**  
The success of `resolve_door_positions` depends on the preexisting `wall_network` and `split_axes`, which are derived from earlier steps. Without these, the tool’s output would be invalid. The trajectory’s success confirms that the required dependencies were met, but other dependency orders (e.g., `trace_rooms` before `split_intersections`) could theoretically also work, though this was not tested here.
</trajectory_skill>

<trajectory_skill id="R07">


**Provisional Skill:**  
The required output `door_positions` cannot be achieved without explicitly using the `resolve_door_positions` tool, as no other tool in the provided set produces this output. The trajectory’s failure to include this step rules out alternative methods for generating door positions.  

**Observations:**  
- The trajectory executed `split_intersections`, `weld_endpoints`, `build_wall_footprints`, and `extrude_walls`, but **never called `resolve_door_positions`**, which is the only tool that produces `door_positions`.  
- The final `publish` action was rejected because `door_positions` was missing from the inventory, confirming that the required output was not generated.  

**Tested vs. Untested Possibilities:**  
- **Ruled out:** The system cannot generate `door_positions` without `resolve_door_positions` (no other tool produces this output).  
- **Untested:** Whether `resolve_door_positions` could be applied in a different order or with additional inputs (e.g., combined with `split_axes` or `wall_network`) to achieve the same result.  

**Alternative Explanations:**  
- The `resolve_door_positions` tool might require inputs not explicitly provided in the starting_stock (e.g., model coordinates or scheduled openings), but this is unverified.  
- The rejection could also stem from insufficient work units or a misordered step, though the trajectory’s remaining calls and work units suggest resources were adequate.  

**Supported Rule:**  
`resolve_door_positions` is a necessary step to generate `door_positions`, and its absence in the trajectory directly caused the task failure.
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