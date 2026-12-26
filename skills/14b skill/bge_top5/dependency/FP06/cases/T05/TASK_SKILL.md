<trajectory_skill id="R05">


### Provisional Skill: Wall Model Construction Workflow

**Supported Rule:**  
To deliver `walls_with_openings`, the following sequence is required:  
1. **Extract wall axes** (`extract_wall_axes`) from the assembled plan.  
2. **Split axes at intersections** (`split_intersections`) to define wall segments.  
3. **Weld endpoints** (`weld_endpoints`) to form a connected wall network.  
4. **Build wall footprints** (`build_wall_footprints`) from the network.  
5. **Extrude walls** (`extrude_walls`) to create full-height solids.  
6. **Resolve door positions** (`resolve_door_positions`) using the extruded walls.  
7. **Cut openings** (`cut_openings`) in the wall solids to finalize `walls_with_openings`.  

**Observations from Trajectory R05:**  
- Starting inventory included `assembled_plan`, so `stitch_sheets` and calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`) were unnecessary.  
- All steps from `extract_wall_axes` to `cut_openings` were executed in order, confirming dependencies.  
- Submission via `publish` succeeded only after `walls_with_openings` was confirmed in inventory.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** Calibration of fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) was unnecessary because `metric_mosaic` and `assembled_plan` were already provided.  
- **Untested:** Whether `split_intersections` and `weld_endpoints` could be reordered or optimized (e.g., using `wall_axes` directly without splitting).  

**Alternative Explanations:**  
- The success might depend on the `assembled_plan` being pre-calibrated, bypassing fragment-level calibration.  
- `resolve_door_positions` could theoretically precede `extrude_walls` if door coordinates are independent of wall height, but the trajectory confirms the observed order.  

**Applicability:**  
This rule applies to tasks requiring `walls_with_openings` when `assembled_plan` is already available. Adjustments may be needed if fragment calibration is required.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules:**
1. **Wall Network Construction:**  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` establishes wall footprints.  
   - Observed in trajectory R09 (steps 1–3), these steps create `wall_network` and `wall_footprints`, required for subsequent wall operations.  

2. **Door Positioning Precedence:**  
   - `resolve_door_positions` must precede `cut_openings` to align openings with model coordinates.  
   - Trajectory R09 (step 4) confirms `door_positions` are generated before wall modification, but `cut_openings` was never executed.  

3. **Floor Slab Dependency:**  
   - `build_floor_slabs` requires `room_boundaries` (produced by `trace_rooms`).  
   - Trajectory R09 (step 5–6) validates this chain, but `floor_slabs` alone is insufficient for publication.  

**Applicability:**  
- To deliver `complete_model`, **`walls_with_openings`** (produced by `cut_openings`) is mandatory. Trajectory R09 failed publication despite `floor_slabs` because `cut_openings` was unexecuted.  
- `extrude_walls` (producing `wall_solids`) is likely a prerequisite for `cut_openings` (untested in this case).  

**Unresolved Cases:**  
- Whether `extrude_walls` is required before `cut_openings` (trajectory R09 did not test this).  
- Whether `metric_mosaic` or `assembled_plan` directly contributes to `complete_model` (their role remains unvalidated here).  

**Evidence-Ruled-Out Possibilities:**  
- `door_positions` alone (from `resolve_door_positions`) do not satisfy the "scheduled door openings" requirement; `cut_openings` is explicitly needed.  
- Reusing `wall_axes` from starting_stock without `split_intersections`/`weld_endpoints` is invalid (trajectory R09’s steps 1–3 confirm this chain).  

**Alternative Explanations:**  
- The publication failure might also stem from missing `wall_solids` (if `extrude_walls` is required).  
- `metric_mosaic` could be a red herring for this deliverable, as it was present in starting_stock but unused.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Wall Model Assembly Sequence

**Established Dependencies**  
The trajectory confirms that to deliver `walls_with_openings`, the following sequence is required:  
1. **`split_intersections`** (processes `wall_axes` into `split_axes`)  
2. **`weld_endpoints`** (joins `split_axes` into `wall_network`)  
3. **`build_wall_footprints`** (creates `wall_footprints` from `wall_network`)  
4. **`extrude_walls`** (generates `wall_solids` from `wall_footprints`)  
5. **`resolve_door_positions`** (maps openings to `door_positions`)  
6. **`cut_openings`** (applies `door_positions` to `wall_solids`, producing `walls_with_openings`).  

**Observations**  
- Starting stock included `assembled_plan`, `metric_mosaic`, `source_sheets`, and `wall_axes`, indicating prior calibration and assembly.  
- Each step in the sequence added a required intermediate output to the inventory, enabling subsequent operations.  
- Submission via `publish` succeeded only after `walls_with_openings` was confirmed in the inventory.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**: Alternative orders (e.g., `extrude_walls` before `weld_endpoints`) or shortcuts (e.g., skipping `split_intersections` if `wall_axes` are already clean).  
- **Ruled Out**: Repeating prior steps (e.g., re-running `split_intersections`) or submitting before `walls_with_openings` was completed (as per the "single-use" rule).  

**Limitations**  
This trajectory shows one valid path, but other sequences or starting conditions might yield equivalent results. For example, `stitch_sheets` or `calibrate_mosaic` were not used here but could be relevant in other contexts. Always verify inventory completeness before submission.  

**Trajectory ID**: R11  
**Key Rule**: `walls_with_openings` requires a pipeline from axis processing (`split_intersections`, `weld_endpoints`) through wall extrusion and opening placement.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Floor-Plan Model Completion

**Supported Rule:**  
To deliver the complete_model (room floors and walls with door openings), perform the sequence:  
1. **`extrude_walls`** → produces `wall_solids` (required for door positioning).  
2. **`resolve_door_positions`** → locates door coordinates using `wall_solids`.  
3. **`cut_openings`** → applies door positions to `wall_solids`, producing `walls_with_openings`.  
4. **`trace_rooms`** → identifies room boundaries for floor slab alignment.  
5. **`build_floor_slabs`** → constructs floors using room boundaries.  
6. **`publish`** → exports the deliverable only when `floor_slabs` and `walls_with_openings` are confirmed in inventory.  

**Applicability:**  
- Trajectory **R16** successfully followed this sequence, achieving `task_success`.  
- Starting_stock already included `wall_footprints`, `wall_network`, and `assembled_plan`, bypassing earlier calibration/stitching steps (e.g., `stitch_sheets`, `calibrate_east_sheet`).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `trace_rooms` be deferred until after `cut_openings`? The evidence does not rule this out.  
- **Alternative Paths:** Calibration steps (`calibrate_mosaic`, `calibrate_west_sheet`) were not required here, as `metric_mosaic` was already in starting_stock.  

**Observations from R16:**  
- `process_score` incremented with each required operation (extrude_walls, cut_openings, build_floor_slabs).  
- `publish` was only called after all artifacts (`walls_with_openings`, `floor_slabs`) were confirmed.  

**Note:** This rule is provisional and context-dependent. It does not claim universality but reflects the validated dependencies in this instance.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Wall Model Construction Sequence

**Supported Rule**:  
To deliver walls with scheduled openings (target: `walls_with_openings`), execute **`build_wall_footprints` → `extrude_walls` → `cut_openings`** in sequence. This was confirmed in trajectory **R18**, where these steps completed the required output and enabled successful publication.

**Applicability**:  
- **Observations**: The starting inventory included `wall_network` (from `starting_stock`), but `build_wall_footprints` was explicitly executed before `extrude_walls`, suggesting it is a prerequisite for generating `wall_solids`.  
- **Dependencies**: `cut_openings` requires `wall_solids` (produced by `extrude_walls`) and `door_positions` (already in `starting_stock`).  

**Unresolved Cases**:  
- **Untested Possibility**: Could `extrude_walls` bypass `build_wall_footprints` if `wall_network` alone sufficed? The evidence does not rule this out.  
- **Alternative Paths**: If `wall_network` were missing, steps to generate it (e.g., `weld_endpoints` or `trace_rooms`) might be required first.  

**Evidence**:  
- Trajectory **R18** confirmed the sequence `build_wall_footprints` → `extrude_walls` → `cut_openings` completed the task with 3 calls (excluding inspection).  
- Repeating or skipping steps (e.g., reusing `wall_network` directly) is not tested here.  

**Note**: This rule applies to this instance but cannot be generalized as an "always" rule without further evidence.
</trajectory_skill>