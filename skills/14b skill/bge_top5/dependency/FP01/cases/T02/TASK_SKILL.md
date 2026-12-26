<trajectory_skill id="R01">


### Provisional Skill: Door Position Calibration Workflow

**Supported Rules & Applicability**  
- **Required Sequence**: To deliver `door_positions`, calibrate all missing drawing fragments (e.g., `calibrate_west_sheet` in this case), stitch sheets into an `assembled_plan`, extract and split wall axes, weld endpoints into a `wall_network`, then resolve door positions via `resolve_door_positions`.  
- **Dependency Chain**:  
  `door_positions` → `wall_network` (via `weld_endpoints`) → `split_axes` (via `split_intersections`) → `wall_axes` (via `extract_wall_axes`) → `assembled_plan` (via `stitch_sheets`) → `west_metric`/`east_metric` (via calibration).  
- **Starting Stock**: If `east_metric` is already present (as in this case), only calibrate missing fragments (e.g., `west_metric`).  

**Observations from Trajectory R01**  
- Successfully produced `door_positions` by calibrating `west_sheet`, stitching sheets, processing axes, and resolving door positions.  
- Confirmed that `resolve_door_positions` depends on a complete `wall_network`, which requires `split_axes` and `wall_axes`.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**: Whether `calibrate_east_sheet` is required if `east_metric` is not in starting stock (assumed here to be pre-provided).  
- **Ruled Out**: Irrelevance of `build_floor_slabs` or `extrude_walls` for this deliverable; no evidence of dependency on `room_boundaries` or `floor_slabs`.  

**Alternative Explanations**  
- If `east_metric` were missing, `calibrate_east_sheet` would also be required.  
- The order of `split_intersections` and `weld_endpoints` could theoretically be reordered, but the trajectory confirms the tested sequence as valid.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Door-Position Table (Instance FP01-R07)

**Supported Rules**  
- **Required Dependency Chain**:  
  `calibrate_east_sheet` → `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `resolve_door_positions` → `publish`  
  *(Observed in trajectory R07: Steps 1–4 completed successfully, but `resolve_door_positions` was omitted, leading to failed publication.)*  

- **Publication Prerequisite**:  
  `door_positions` must be in the inventory to use `publish` (evidenced by rejection at step 5).  

**Applicability**  
- Starting stock included `west_metric` and `source_sheets`, requiring calibration of the east fragment (`calibrate_east_sheet`) to enable `stitch_sheets`.  
- `split_intersections` (step 4) produces `split_axes`, which is a prerequisite for resolving door positions (`resolve_door_positions`).  

**Unresolved Cases**  
- **Untested Possibility**: Whether `resolve_door_positions` requires `wall_solids` or `room_boundaries` as inputs (not confirmed in this trajectory).  
- **Evidence-Ruled-Out**: Publishing without `door_positions` in inventory is invalid (trajectory R07’s failed submission confirms this).  

**Alternative Explanations**  
- If `resolve_door_positions` had been executed after step 4, the inventory would have included `door_positions`, enabling successful publication.  
- The task failure does not invalidate earlier steps (e.g., `calibrate_east_sheet`, `stitch_sheets`) but highlights a missing dependency in the workflow.  

**Cited Observations**  
- Trajectory R07: `available_outputs` after step 4 lacked `door_positions`, confirming the missing link.  
- `process_score` stagnated at 0.571 after step 4, indicating incomplete progress toward the deliverable.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Assemble Complete Floor-Plan Model

**Supported Rules**  
1. **Required Output Dependency**: The `complete_model` deliverable requires both `floor_slabs` (built via `build_floor_slabs`) and `walls_with_openings` (derived from `extrude_walls` → `wall_solids` → `cut_openings`).  
   - *Observation*: Trajectory R08 failed submission despite `floor_slabs` being present, indicating `walls_with_openings` were missing.  
   - *Applicability*: Confirmed by the rejection of `publish` when `walls_with_openings` were not in the inventory.  

2. **Processing Order Constraint**: `resolve_door_positions` (producing `door_positions`) must precede `cut_openings` to align openings with wall solids.  
   - *Observation*: `door_positions` were generated (step 5), but `cut_openings` was never executed.  
   - *Applicability*: `cut_openings` depends on `door_positions` and `wall_solids`, both of which were unproduced in R08.  

**Unresolved Cases**  
- **Alternative Paths**: Could `walls_with_openings` be derived without `extrude_walls`? Untested; the trajectory does not explore this.  
- **Resource Limits**: Whether `work_units` or `remaining_calls` could block `extrude_walls`/`cut_openings` is unconfirmed here.  

**Evidence-Ruled-Out Possibilities**  
- **Omission of Wall Processing**: The trajectory establishes that omitting `extrude_walls` and `cut_openings` definitively prevents `walls_with_openings`, which is critical for `complete_model`.  

**Cited Trajectory**  
- R08: Submission failed due to missing `walls_with_openings`, despite completing `floor_slabs` and `door_positions`.  

**Actionable Insight**  
To achieve `complete_model`, prioritize:  
1. `extrude_walls` (to generate `wall_solids`).  
2. `cut_openings` (using `door_positions` to produce `walls_with_openings`).  
3. Final `publish` only when both `floor_slabs` and `walls_with_openings` are confirmed.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Room Floor Slab Generation Workflow

**Supported Rules & Applicability:**
- **Stitch Sheets First:** Assemble fragmented plans (`stitch_sheets`) before extracting geometric data. Observed in R12: Starting with `source_sheets` + `east_metric`/`west_metric` required `assembled_plan` for downstream operations.
- **Axis Processing Pipeline:**  
  `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms`  
  *R12 confirmed this sequence produced `room_boundaries`, a prerequisite for `build_floor_slabs`.*
- **Publish When Inventory Complete:** Submission (`publish`) succeeds only when `floor_slabs` and all required dependencies (e.g., `room_boundaries`, `wall_network`) are in `available_outputs`. R12 achieved this at step 6.

**Untested Possibilities vs. Ruled-Out Cases:**
- **Untested:** Could `resolve_door_positions` or `cut_openings` be deferred until after `floor_slabs`? Not confirmed here (no evidence of conflict).
- **Ruled Out:** No need for `calibrate_mosaic` or `build_wall_footprints` in this task. R12’s target (`floor_slabs`) did not require full wall modeling or mosaic calibration.

**Alternative Explanations:**  
The order of `split_intersections` and `weld_endpoints` might be reversed if junctions were already resolved in `source_sheets`, but R12’s success depended on the observed sequence. Reordering independent steps (e.g., `inspect` during processing) remains unvalidated.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rule:**  
To deliver door positions in model coordinates (`door_positions`), the following sequence is required:  
1. **Split wall axes at intersections** (`split_intersections`) to resolve crossing lines.  
2. **Weld coincident endpoints** (`weld_endpoints`) to form a connected wall network.  
3. **Resolve door positions** (`resolve_door_positions`) using the structured wall network.  

**Applicability:**  
This workflow was confirmed in trajectory **R16**. Observations show that `split_intersections` and `weld_endpoints` were prerequisites for `resolve_door_positions`, which succeeded only after these steps. The starting inventory included `wall_axes`, but splitting and welding were necessary to prepare the input for door positioning.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `resolve_door_positions` operate directly on `wall_axes` without splitting/welding? The evidence does not rule this out.  
- **Ruled Out:** No alternative paths were observed in this instance. Reusing `wall_axes` directly (without `split_intersections`/`weld_endpoints`) was not attempted here.  

**Inventory Constraints:**  
Submission (`publish`) requires `door_positions` and all dependencies (e.g., `assembled_plan`, `east_metric`, `west_metric`). Intermediate outputs like `split_axes` and `wall_network` are transient but critical for processing.  

**Note:** This rule applies to this instance but does not preclude other valid workflows in different contexts.
</trajectory_skill>