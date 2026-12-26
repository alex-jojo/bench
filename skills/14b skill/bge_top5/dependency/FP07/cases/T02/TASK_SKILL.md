<trajectory_skill id="R03">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rule:**  
To generate `door_positions` for a floor plan, the trajectory establishes that **`split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `resolve_door_positions`** is a viable sequence when starting from `wall_axes`, `assembled_plan`, and fragment calibrations (`east_metric`, `west_metric`). This sequence produces intermediate artifacts (`split_axes`, `wall_network`, `room_boundaries`) required for resolving door positions.

**Applicability:**  
This workflow applies when:  
- `wall_axes` and `assembled_plan` are available (as in starting_stock).  
- The goal is to deliver `door_positions` via `resolve_door_positions`.  
- No prior conflicts exist in the wall network (e.g., unsplit intersections or disconnected endpoints).  

**Unresolved Cases:**  
- **Untested:** Alternative paths (e.g., skipping `split_intersections` if `wall_axes` are already split) or reordering steps like `trace_rooms` before `weld_endpoints` are not ruled out by this evidence.  
- **Ruled Out:** Repeating operations (e.g., rerunning `split_intersections` after `weld_endpoints`) would void the candidate, as confirmed by the "single-use processing" rule.  

**Observations from Trajectory R03:**  
- `split_intersections` and `weld_endpoints` prepared the wall network for footprint generation.  
- `trace_rooms` depended on `wall_footprints` (built after `weld_endpoints`).  
- `resolve_door_positions` required `room_boundaries` (from `trace_rooms`) and likely aligned with `assembled_plan` calibrations.  

**Note:** A single trajectory cannot confirm universal dependencies. Alternative explanations (e.g., `split_intersections` being redundant if `wall_axes` are pre-split) remain plausible without further evidence.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Wall Processing Sequence**:  
   - `extrude_walls` (to generate `wall_solids`) must precede `cut_openings` (to create `walls_with_openings`).  
   - Observed in trajectory R10: `extrude_walls` (step 1) → `cut_openings` (step 5).  

2. **Room and Floor Dependencies**:  
   - `trace_rooms` (to produce `room_boundaries`) and `build_floor_slabs` are required to define spatial structure before final publication.  
   - Trajectory R10 confirmed `trace_rooms` (step 2) and `build_floor_slabs` (step 3) as prerequisites for `publish`.  

3. **Door Positioning**:  
   - `resolve_door_positions` (to generate `door_positions`) must occur before `cut_openings` to align openings with model coordinates.  
   - Trajectory R10 executed `resolve_door_positions` (step 4) → `cut_openings` (step 5).  

**Applicability**  
- These rules apply when the deliverable requires `complete_model` (room floors + walls with openings).  
- Starting_stock must include `wall_footprints`, `split_axes`, and `assembled_plan` (as in R10) to bypass earlier calibration/stitching steps.  

**Unresolved Cases**  
- **Untested Alternatives**:  
  - Could `calibrate_east_sheet`/`calibrate_west_sheet` be skipped if `east_metric`/`west_metric` are already in starting_stock? (Not ruled out; R10 did not require them.)  
  - Could `weld_endpoints` or `extract_wall_axes` be substituted for `split_axes`? (Unconfirmed; R10 used `split_axes` directly.)  

- **Ruled Out**:  
  - Repeating operations (e.g., rerunning `extrude_walls`) voids the candidate. Trajectory R10 avoided this by using single-use processing.  

**Trajectory Evidence**  
- R10: Steps 1–6 confirmed the sequence: `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish`.  
- Final inventory included all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`).  

**Note**: This skill assumes starting_stock includes pre-calibrated metrics and assembled plans. Alternative workflows (e.g., manual calibration) remain untested.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Door Position Calibration Workflow

**Supported Rules:**
- **Calibration Prerequisites:** To generate `door_positions`, first calibrate both drawing fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitch them into an `assembled_plan`.
- **Axis Processing:** Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to form a coherent `wall_network` before resolving door positions.
- **Submission Timing:** Only attempt `resolve_door_positions` when all prior steps (calibration, stitching, axis processing) are confirmed in inventory.

**Applicability:**
- This workflow applies to tasks requiring door positions in model coordinates, assuming `source_sheets` and `west_metric` are initially available.
- Trajectory **R11** demonstrates that missing `wall_solids`/`walls_with_openings` (from `extrude_walls`/`cut_openings`) caused `resolve_door_positions` to fail, even with a `wall_network`.

**Unresolved Cases:**
- **Untested Dependency:** Whether `resolve_door_positions` requires `walls_with_openings` (via `extrude_walls` → `cut_openings`) or if `wall_network` alone suffices.
- **Alternative Paths:** Could `stitch_sheets` → `trace_rooms` → `build_wall_footprints` bypass axis processing? Not confirmed by this trajectory.

**Evidence:**
- Trajectory **R11** failed at step 6 because `resolve_door_positions` was called without `walls_with_openings` (evidenced by no `extrude_walls`/`cut_openings` in `available_outputs`).
- The process_score stagnated at 0.555 after step 5, indicating the system recognized the missing final dependency.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Door Position Workflow

**Supported Rule:**  
To deliver scheduled door positions in model coordinates, the following sequence is required:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to resolve wall crossings.  
3. **Weld endpoints** (`weld_endpoints`) to form a connected wall network.  
4. **Build wall footprints** (`build_wall_footprints`) to establish base geometry.  
5. **Trace rooms** (`trace_rooms`) to identify enclosed boundaries.  
6. **Resolve door positions** (`resolve_door_positions`) to locate openings.  

**Applicability:**  
This sequence was validated in trajectory **R12** (observed steps 1–6). Each step incrementally produced necessary intermediate outputs (e.g., `wall_network`, `room_boundaries`) required for the final `door_positions` output. The `publish` action succeeded only after all prerequisites were confirmed in inventory.

**Unresolved Cases:**  
- **Untested possibility:** Could `trace_rooms` be skipped if room boundaries are already implied by `wall_network`?  
- **Evidence rules out:** Reusing `assembled_plan` or `source_sheets` directly for door positioning (requires `wall_network` and `room_boundaries` as intermediates).  

**Alternative Explanations:**  
While this sequence succeeded, other paths (e.g., reordering `split_intersections` and `weld_endpoints`) may exist but were not tested here. A single trajectory cannot confirm universal dependencies.  

**Citations:**  
- Trajectory **R12** steps 1–7 (observed outputs: `wall_axes`, `split_axes`, `wall_network`, `room_boundaries`, `door_positions`).  
- Starting stock included `assembled_plan`, `east_metric`, `west_metric` (irrelevant to door positioning in this case).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Floor-Plan Model Completion

**Supported Rules:**  
- **Trace Rooms First:** `trace_rooms` must be executed before `build_floor_slabs` to define room boundaries, as observed in trajectory R16 (step 1).  
- **Build Floor Slabs After Room Boundaries:** `build_floor_slabs` depends on `room_boundaries` (produced by `trace_rooms`) to generate slabs, confirmed in R16 (steps 1–2).  
- **Resolve Door Positions Before Cutting Openings:** `resolve_door_positions` (step 3) is required to locate openings before `cut_openings` (step 4) can modify wall solids.  
- **Publish When Required Outputs Are Complete:** Submission via `publish` succeeds only when `floor_slabs` and `walls_with_openings` are in the inventory (R16 step 5).  

**Applicability:**  
- This sequence applies to work orders targeting `complete_model` with room floors and walls with openings.  
- Assumes `wall_solids` (from starting_stock) are pre-generated, avoiding redundant `extrude_walls`.  

**Unresolved Cases:**  
- **Untested Alternatives:** Could `stitch_sheets` or `calibrate_mosaic` be required if `assembled_plan` were missing? Not ruled out here.  
- **Dependencies on Starting Stock:** If `wall_solids` were absent, `extrude_walls` would be mandatory (not tested in R16).  
- **Order Flexibility:** Could `resolve_door_positions` and `cut_openings` be reordered? Not confirmed; R16’s success depends on their current sequence.  

**Observations from R16:**  
- `trace_rooms`, `build_floor_slabs`, `resolve_door_positions`, and `cut_openings` were sufficient for acceptance.  
- Reuse of `wall_solids` from starting_stock avoided unnecessary processing.  

**Alternative Explanations Preserved:**  
- Other paths (e.g., recalibrating fragments via `calibrate_east_sheet`/`calibrate_west_sheet`) might be valid if `assembled_plan` were incomplete.  
- `split_intersections` or `weld_endpoints` might be required in cases with complex wall networks.
</trajectory_skill>