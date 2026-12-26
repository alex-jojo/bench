<trajectory_skill id="R01">


### Provisional Skill: Resolve Door Positions via Wall Network Processing

**Supported Rule**:  
To deliver door positions in model coordinates (`door_positions`), the following sequence is required:  
1. **Calibrate the assembled plan** (`calibrate_mosaic`) to produce `metric_mosaic`.  
2. **Extract wall axes** (`extract_wall_axes`) → **Split intersections** (`split_intersections`) → **Weld endpoints** (`weld_endpoints`) to generate a `wall_network`.  
3. Use `resolve_door_positions` to derive `door_positions` from the `wall_network`.  
4. Submit via `publish` once `door_positions` is confirmed in inventory.  

**Applicability**:  
- Observed in trajectory **R01** (success).  
- `door_positions` depends on `wall_network`, which requires `split_axes` and `wall_axes` as intermediate steps.  
- `calibrate_mosaic` (not `calibrate_east_sheet`/`calibrate_west_sheet`) was sufficient for metric alignment in this case.  

**Unresolved Cases**:  
- Untested: Whether `calibrate_east_sheet`/`calibrate_west_sheet` could substitute for `calibrate_mosaic` if source sheets were unaligned.  
- Evidence rules out: Need for `build_wall_footprints`, `extrude_walls`, or `cut_openings` (not required for `door_positions`).  

**Alternative Explanations**:  
- The `assembled_plan` in starting_stock may have already implied calibrated metrics, but `calibrate_mosaic` was explicitly used here.  
- Reordering `split_intersections` and `weld_endpoints` might fail due to dependency on `split_axes` preceding `wall_network`.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Model Assembly Workflow

**Established Rules:**
- **Extrude walls** (`extrude_walls`) must precede **cutting openings** (`cut_openings`) to generate `wall_solids` as a prerequisite for `walls_with_openings`.
- **Resolve door positions** (`resolve_door_positions`) is required before `cut_openings` to define opening locations in model coordinates.
- **Trace rooms** (`trace_rooms`) must occur before **building floor slabs** (`build_floor_slabs`) to establish `room_boundaries` as input for floor slab generation.
- **Publication** (`publish`) is valid only when `floor_slabs` and `walls_with_openings` are confirmed in inventory, alongside pre-existing `assembled_plan` and `metric_mosaic`.

**Observations from Trajectory R09:**
- The successful delivery of `complete_model` relied on the sequence:  
  `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish`.
- Pre-existing inventory (`assembled_plan`, `wall_network`, etc.) eliminated the need for calibration or stitching steps.

**Untested Possibilities:**
- Could `trace_rooms` be deferred until after `build_floor_slabs`? (Not ruled out, but trajectory R09 used the observed order.)
- Is `wall_network` a redundant input if `wall_solids` are already present? (Unconfirmed; trajectory R09 reused it but did not test its necessity.)

**Alternative Explanations:**
- The success might depend on `metric_mosaic` being pre-calibrated, but this was not explicitly tested in this trajectory.
- Reordering `resolve_door_positions` and `cut_openings` (if `door_positions` could be derived post-`walls_with_openings`) remains unvalidated. 

**Caveat:**  
A single trajectory cannot confirm universal dependencies. For example, `split_axes` and `wall_axes` were unused here but might be required in other cases. Always verify inventory completeness before submission.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: **Construct Complete Floor-Plan Model**

**Supported Rules:**  
- To deliver `complete_model` (room floors + walls with door openings), **build_floor_slabs** and **cut_openings** are required.  
- **extrude_walls** must precede **cut_openings** to generate wall solids for openings.  
- **resolve_door_positions** is necessary to locate openings in model coordinates before cutting.  
- **trace_rooms** and **build_wall_footprints** are needed to define room boundaries and wall footprints.  

**Applicability:**  
- Starting from `assembled_plan`, `wall_network`, and `split_axes` (already in `starting_stock`), the trajectory confirms that **build_wall_footprints** → **extrude_walls** → **resolve_door_positions** → **cut_openings** → **trace_rooms** → **build_floor_slabs** → **publish** is a valid sequence.  
- **calibrate_east_sheet**, **calibrate_west_sheet**, and **stitch_sheets** were not required, as `assembled_plan` and `metric_mosaic` were already present.  

**Unresolved Cases:**  
- No evidence rules out alternative sequences (e.g., reordering **trace_rooms** or **build_floor_slabs**).  
- Unclear if **weld_endpoints** or **split_intersections** could be omitted if `wall_network` and `split_axes` are already provided.  

**Observations from Trajectory R12:**  
- All required outputs (`walls_with_openings`, `floor_slabs`, `room_boundaries`) were confirmed in `available_outputs` before **publish**.  
- **process_score** incremented with each critical step, confirming their necessity for `complete_model`.  

**Note:** This skill applies only to instances where `assembled_plan`, `wall_network`, and `split_axes` are pre-existing. Repeating steps or recalibrating sheets would void the candidate.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rule**:  
To deliver a complete floor-plan model with rooms and walls including door openings, **build wall footprints** → **extrude walls** → **cut openings** → **trace rooms** → **build floor slabs** is a valid sequence when starting with `assembled_plan`, `door_positions`, and `wall_network` in the inventory. This sequence ensures all required artifacts (`walls_with_openings`, `room_boundaries`, `floor_slabs`) are produced before submission.

**Applicability**:  
- **Observations**: Trajectory R17 confirmed that these steps completed the deliverable with `publish` acceptance. The starting stock included `assembled_plan`, `door_positions`, and `wall_network`, which are prerequisites for `extrude_walls` and `cut_openings`.  
- **Dependencies**: `extrude_walls` requires `wall_network`; `cut_openings` requires `wall_solids` (produced by `extrude_walls`). `trace_rooms` depends on `wall_axes` (already in starting stock).  

**Unresolved Cases**:  
- **Untested Possibilities**: Alternative sequences (e.g., `stitch_sheets` → `calibrate_mosaic` first) might also work if starting stock differs.  
- **Evidence-Ruled-Out Cases**: Repeating operations (e.g., re-running `build_wall_footprints`) would void the candidate, as confirmed by the "single-use" rule in the context.  

**Caveats**:  
This rule applies only to instances where `assembled_plan`, `door_positions`, and `wall_network` are pre-existing. Other starting stocks may require `stitch_sheets` or `calibrate_east/west_sheet` first.  

**Trajectory Reference**:  
- R17: Steps 1–6 confirmed the sequence, with `process_score` reaching 1.0 upon successful `publish`.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor-Plan Model Assembly Workflow

**Established Rules from Observations (Trajectory R20):**
1. **Floor and Wall Construction Sequence**  
   - `build_floor_slabs` (requires no inputs) must precede `extrude_walls` (requires `wall_footprints`).  
   - `build_wall_footprints` (requires no inputs) is prerequisite for `extrude_walls` (produces `wall_solids`).  
   - `extrude_walls` (produces `wall_solids`) is required before `resolve_door_positions` (requires `wall_solids` implicitly).  

2. **Door Integration Dependency**  
   - `resolve_door_positions` (produces `door_positions`) must occur before `cut_openings` (requires `door_positions` and `wall_solids`).  
   - `cut_openings` (produces `walls_with_openings`) is necessary for final deliverable completeness.  

3. **Publication Triggers**  
   - `publish` succeeds only when `floor_slabs`, `walls_with_openings`, and all `starting_stock` artifacts (e.g., `assembled_plan`, `room_boundaries`) are confirmed in inventory.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `trace_rooms` or `split_intersections` could be omitted if `room_boundaries` and `split_axes` are already in `starting_stock`.  
- **Ruled Out:** Repeating operations (e.g., re-running `build_floor_slabs`) voids the candidate, as observed in the irreversible failure condition.  

**Alternative Explanations Preserved:**  
- The order of `extrude_walls` and `resolve_door_positions` might be reordered if `door_positions` could be resolved before wall extrusion (not tested here).  
- `calibrate_*` tools (e.g., `calibrate_east_sheet`) were unused in this trajectory, so their necessity for deliverables remains unproven.  

**Applicability:**  
This workflow applies to tasks requiring floor/wall construction with scheduled openings, given `starting_stock` includes `assembled_plan`, `wall_network`, and `room_boundaries`.
</trajectory_skill>