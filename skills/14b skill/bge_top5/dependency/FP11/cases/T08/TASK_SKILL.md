<trajectory_skill id="R01">


### Provisional Skill: Floor Slab Delivery Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms (`floor_slabs`), the following sequence is required:  
1. **Calibrate missing fragments** (e.g., `calibrate_west_sheet` when `west_metric` is missing).  
2. **Stitch sheets** (`stitch_sheets`) to assemble a unified plan (`assembled_plan`).  
3. **Process wall geometry**:  
   - Extract wall axes (`extract_wall_axes`).  
   - Split intersections (`split_intersections`).  
   - Weld endpoints into a network (`weld_endpoints`).  
4. **Trace room boundaries** (`trace_rooms`) to define slab areas.  
5. **Build floor slabs** (`build_floor_slabs`) using room boundaries.  
6. **Publish** only when `floor_slabs` is confirmed in inventory.  

**Applicability (Trajectory R01):**  
- Observed dependencies: `trace_rooms` → `build_floor_slabs` (room boundaries are prerequisites for slab generation).  
- `stitch_sheets` was required to combine `east_metric` (from starting_stock) and `west_metric` (post-calibration).  

**Unresolved Cases:**  
- **Untested possibility:** Could `floor_slabs` be generated without `trace_rooms` if room boundaries are inferred from `wall_network` directly?  
- **Evidence rules out:** Reusing incomplete wall data (e.g., skipping `split_intersections` or `weld_endpoints`) as it would leave `wall_network` unformed, blocking `trace_rooms`.  

**Alternative Explanations Preserved:**  
- If `assembled_plan` were pre-supplied, `stitch_sheets` might be skipped.  
- `calibrate_east_sheet` was not needed here (as `east_metric` was in starting_stock), but its necessity depends on initial inventory.  

**Observations Cited:**  
- Trajectory R01 confirmed `trace_rooms` → `build_floor_slabs` as a valid chain.  
- `publish` succeeded only after `floor_slabs` was in inventory, per work order rules.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Room Floor Slab Delivery Workflow

**Established Rules:**  
- To generate `floor_slabs`, **`room_boundaries`** must first be derived via **`trace_rooms`** (observed in trajectory R07: publication failed due to missing `floor_slabs`, which depends on unexecuted `trace_rooms`).  
- **`stitch_sheets`** and **`extract_wall_axes`** alone are insufficient for publication (trajectory R07: `publish` rejected after these steps).  

**Untested Possibilities:**  
- Whether **`build_wall_footprints`** or **`extrude_walls`** are required prerequisites for `trace_rooms` (not addressed in R07).  

**Evidence-Ruled-Out Cases:**  
- The assumption that **`assembled_plan`** + **`wall_axes`** alone suffice for `floor_slabs` (trajectory R07 explicitly failed publication without `room_boundaries`).  

**Alternative Explanations Preserved:**  
- The necessity of **`calibrate_mosaic`** (metric calibration of assembled plan) might still be untested, though not required in R07’s partial workflow.  

**Trajectory Reference:**  
- R07: `publish` failed at step 4 with available outputs `[assembled_plan, wall_axes]` but missing `room_boundaries` and `floor_slabs`.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Floor Slab Workflow for Enclosed Rooms

**Established Rules from Observations (Trajectory R11):**
- **Required sequence**: `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish`.
- **Critical dependency**: `trace_rooms` (produces `room_boundaries`) is mandatory to identify room boundaries before `build_floor_slabs` can generate floor slabs.
- **Invalid step**: `resolve_door_positions` is unrelated to floor slab delivery and voids the candidate when executed prematurely (observed in step 5).

**Untested Possibilities vs. Ruled-Out Cases:**
- **Untested**: Whether `calibrate_mosaic` or `calibrate_east/west_sheet` are needed for floor slabs (not required here, as starting_stock already includes `east_metric` and `west_metric`).
- **Ruled Out**: `resolve_door_positions` is unnecessary for the floor slab deliverable (failed attempt in step 5 confirms this).

**Alternative Explanations Preserved:**
- The failure in step 5 might have been due to missing prerequisites for `resolve_door_positions` (e.g., `wall_solids` from `extrude_walls`), but this tool is irrelevant to the target deliverable (`floor_slabs`). Future tasks should prioritize `trace_rooms` over door-related operations when the goal is room floors.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Room Floor Slab Generation Workflow

**Supported Rule**:  
To deliver floor slabs for enclosed rooms (`floor_slabs`), the sequence **`weld_endpoints → trace_rooms → build_floor_slabs`** is required when starting with `assembled_plan`, `split_axes`, and `wall_axes` (as in trajectory **R13**). This sequence produces `wall_network` (via `weld_endpoints`), identifies `room_boundaries` (via `trace_rooms`), and finally generates `floor_slabs`.

**Applicability**:  
- **Required Inputs**: `assembled_plan`, `split_axes`, `wall_axes` (from starting_stock).  
- **Critical Dependencies**:  
  - `weld_endpoints` must precede `trace_rooms` to form `wall_network` (needed for room boundary detection).  
  - `trace_rooms` must precede `build_floor_slabs` to provide `room_boundaries`.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `floor_slabs` be generated directly from `room_boundaries` without `weld_endpoints`? (Not ruled out by this trajectory.)  
- **Evidence-Ruled-Out**: Skipping `weld_endpoints` or `trace_rooms` would leave `room_boundaries` ungenerated, making `floor_slabs` impossible (as observed in R13’s successful path).  

**Alternative Explanations**:  
- If `wall_network` were pre-existing in starting_stock, `weld_endpoints` could be skipped.  
- Other tools (e.g., `build_wall_footprints`) might theoretically generate room boundaries, but this trajectory confirms the `weld_endpoints → trace_rooms` pathway.  

**Trajectory Reference**:  
- **R13** confirms the workflow succeeds with `process_score = 1.0` and `task_success = true`.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Room Floor Slab Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms, process wall axes by splitting intersections (`split_intersections`), weld endpoints to form a wall network (`weld_endpoints`), trace rooms to define boundaries (`trace_rooms`), then build floor slabs (`build_floor_slabs`). Submission (`publish`) is valid once `floor_slabs` is in the confirmed inventory.

**Applicability:**  
- **Required Dependencies:**  
  - `split_intersections` → `split_axes` (needed for `weld_endpoints`).  
  - `weld_endpoints` → `wall_network` (required for `trace_rooms`).  
  - `trace_rooms` → `room_boundaries` (essential for `build_floor_slabs`).  
- **Starting Stock:** Must include `wall_axes` (as in this case).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `trace_rooms` bypass `split_intersections`/`weld_endpoints` if `wall_axes` are already networked?  
- **Evidence-Ruled Out:** Reusing incomplete `wall_axes` (without `split_intersections`) or skipping `trace_rooms` would fail to generate `room_boundaries`, which are explicitly required for `build_floor_slabs` (observed in trajectory R20).  

**Trajectory Support:**  
- **R20** confirms the sequence `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish` succeeds.  
- **Alternative Explanations:** Not tested—e.g., whether `stitch_sheets` or `calibrate_mosaic` could indirectly influence this workflow.  

**Submission Condition:**  
Only valid when `floor_slabs` is confirmed, as per the work order's `required_output`.
</trajectory_skill>