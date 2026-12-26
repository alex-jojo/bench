<trajectory_skill id="R05">


### Provisional Skill: Wall Model Assembly with Openings

**Supported Rule**:  
To deliver `walls_with_openings`, execute the sequence:  
1. **`split_intersections`** (on `wall_axes`) → produces `split_axes`  
2. **`weld_endpoints`** (on `split_axes`) → produces `wall_network`  
3. **`build_wall_footprints`** (using `wall_network`) → produces `wall_footprints`  
4. **`extrude_walls`** (on `wall_footprints`) → produces `wall_solids`  
5. **`resolve_door_positions`** (to locate openings) → produces `door_positions`  
6. **`cut_openings`** (on `wall_solids` with `door_positions`) → produces `walls_with_openings`  
7. **`publish`** (when `walls_with_openings` is confirmed).  

**Applicability**:  
- Starting stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, and `wall_axes` (from trajectory R05).  
- `split_intersections` and `weld_endpoints` are required to generate `wall_network` for `extrude_walls`.  
- `resolve_door_positions` must precede `cut_openings` to define openings.  

**Unresolved Cases**:  
- **Untested**: Whether `trace_rooms` (which produced `room_boundaries` in R05) is optional or redundant here.  
- **Evidence Rules Out**:  
  - Reusing `wall_axes` directly without `split_intersections`/`weld_endpoints` fails (trajectory R05 voids candidate if skipped).  
  - `calibrate_east_sheet`/`calibrate_west_sheet` are unnecessary here (starting stock includes `metric_mosaic`).  

**Alternative Explanations**:  
- `build_floor_slabs` (producing `floor_slabs`) is unused in R05 but might be optional for this task.  
- `stitch_sheets` is not required since `assembled_plan` is already in starting stock.  

**Trajectory Reference**:  
- R05 successfully used the above sequence with 7 steps and 1 publication call.  
- Repeating or reordering steps (e.g., skipping `trace_rooms`) does not invalidate the rule but may add unnecessary calls.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Assembly Workflow

**Established Rules from Observations (Trajectory R09):**  
- **Required sequence for walls_with_openings**:  
  `extrude_walls` → `resolve_door_positions` → `cut_openings`  
  *(Evidence: Missing `wall_solids` in starting_stock; `cut_openings` depends on wall_solids, which requires `extrude_walls`)*  

- **Dependency for complete_model**:  
  `walls_with_openings` and `floor_slabs` are required for submission.  
  *(Evidence: Publish failed despite `floor_slabs` and `door_positions`; `walls_with_openings` was never generated)*  

**Untested Possibility**:  
- Could `stitch_sheets` or `calibrate_mosaic` indirectly contribute to wall_solids?  
  *(Unresolved: No evidence links these tools to wall_solids; their outputs (assembled_plan, metric_mosaic) are unrelated to structural geometry)*  

**Evidence-Ruled-Out Cases**:  
- **No**: `build_wall_footprints` alone suffices for walls_with_openings.  
  *(Ruled out: `cut_openings` requires `wall_solids`, which `build_wall_footprints` does not produce)*  
- **No**: `trace_rooms` or `split_intersections` affect wall_solids generation.  
  *(Ruled out: These tools operate on planar axes/room boundaries, not 3D wall geometry)*  

**Alternative Explanations Preserved**:  
- If `extrude_walls` were omitted due to insufficient `wall_axes` (but `wall_axes` was in starting_stock).  
- If `cut_openings` could use `wall_footprints` instead of `wall_solids` (but tool definitions explicitly require wall_solids).  

**Actionable Insight**:  
Always verify `wall_solids` existence before invoking `cut_openings`. If missing, prioritize `extrude_walls` after `weld_endpoints` and `build_wall_footprints`.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Completion Workflow

**Supported Rule:**  
To deliver the complete floor-plan model (`complete_model`), **build floor slabs** (`build_floor_slabs`) and **cut scheduled door openings** (`cut_openings`) are required. These steps depend on:  
- Pre-existing `wall_solids` (from starting_stock).  
- `door_positions` derived via `resolve_door_positions` (which requires `wall_solids` as input).  

**Applicability:**  
- Observed in trajectory **R10** (successful outcome):  
  - `build_floor_slabs` and `cut_openings` were executed, producing `floor_slabs` and `walls_with_openings`, which were present in the final inventory for `publish`.  
  - `resolve_door_positions` was used to locate openings before cutting.  

**Unresolved Cases:**  
- **Untested Possibility:** If `wall_solids` are missing from starting_stock, prior steps like `extrude_walls` (from `wall_network`) might be required.  
- **Evidence Rules Out:** No need for calibration (`calibrate_east_sheet`, `calibrate_west_sheet`) or stitching (`stitch_sheets`) in this instance, as `assembled_plan` and `metric_mosaic` were already in starting_stock.  

**Alternative Explanations:**  
- `trace_rooms` (executed in R10) may not be strictly necessary if `room_boundaries` are already in starting_stock. However, it was included in the successful path, suggesting it may be redundant here but not harmful.  

**Note:** A single trajectory cannot confirm universal dependencies (e.g., whether `trace_rooms` is always required).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules:**  
1. **Wall Network Construction**  
   - *Required:* `weld_endpoints` (produces `wall_network`) must precede wall footprint operations.  
   - *Observation (R13):* `wall_network` was available before `build_wall_footprints` was executed.  

2. **Wall Solids Dependency Chain**  
   - *Sequence:* `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
   - *Observation (R13):* `wall_solids` (from `extrude_walls`) was required for `resolve_door_positions` and `cut_openings`.  

3. **Room Boundaries and Floor Slabs**  
   - *Order:* `trace_rooms` (produces `room_boundaries`) must occur before `build_floor_slabs`.  
   - *Observation (R13):* `room_boundaries` was available prior to `build_floor_slabs`.  

4. **Publication Requirements**  
   - *Final Check:* `publish` requires `floor_slabs` and `walls_with_openings` in confirmed inventory.  
   - *Observation (R13):* Both artifacts were present in `available_outputs` at submission.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `trace_rooms` could be deferred until after `build_floor_slabs` (alternative ordering).  
- **Ruled Out:** No need to recalibrate fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or stitch sheets (`stitch_sheets`) due to `assembled_plan` and `metric_mosaic` already being in `starting_stock`.  

**Unresolved Cases:**  
- No evidence confirms whether `split_intersections` or `extract_wall_axes` are optional when `split_axes` is already in `starting_stock`.  
- No data on whether `inspect` could validate intermediate steps to avoid redundant processing.  

**Cited Trajectory:** R13 (successful task completion).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor-Plan Model Completion

**Supported Rules**:  
- To deliver the `complete_model` (room floors and walls with door openings), **build_floor_slabs** and **cut_openings** are required.  
- **cut_openings** depends on **wall_solids** (from **extrude_walls**) and **door_positions** (from **resolve_door_positions**).  
- **resolve_door_positions** must precede **cut_openings** to ensure openings are mapped to wall solids.  
- **publish** is valid only when `floor_slabs` and `walls_with_openings` are confirmed in inventory.  

**Applicability**:  
- Observed in trajectory **R20** (success). Starting from `wall_footprints` and `split_axes`, the sequence **extrude_walls → resolve_door_positions → cut_openings → build_floor_slabs → publish** completed the deliverable.  
- **wall_network** and **room_boundaries** in starting_stock were unused here, suggesting they are not strictly required for this task.  

**Unresolved Cases**:  
- Untested: Could **build_floor_slabs** be deferred until after **cut_openings**? The evidence does not rule this out.  
- Untested: Could **stitch_sheets** or **calibrate_mosaic** contribute to the deliverable? Not required here, but not explicitly excluded.  

**Evidence**:  
- Trajectory **R20** confirmed that `walls_with_openings` (from **cut_openings**) and `floor_slabs` (from **build_floor_slabs**) were sufficient for publication.  
- Repeating **extrude_walls** or **resolve_door_positions** would void the candidate, per rules.  

**Alternative Explanations**:  
- A single trajectory cannot confirm that other paths (e.g., using **weld_endpoints** first) are invalid.
</trajectory_skill>