<trajectory_skill id="R01">


### Provisional Skill: Door Position Calibration Workflow

**Supported Rule:**  
To deliver door positions in model coordinates (`door_positions`), the following sequence is required:  
1. **Calibrate west fragment** (`calibrate_west_sheet`) to produce `west_metric`.  
2. **Stitch fragments** (`stitch_sheets`) using `east_metric` (already in starting_stock) and `west_metric` to create `assembled_plan`.  
3. **Extract wall axes** (`extract_wall_axes`) from the plan.  
4. **Split axes at intersections** (`split_intersections`).  
5. **Weld endpoints** (`weld_endpoints`) to form a connected `wall_network`.  
6. **Resolve door positions** (`resolve_door_positions`) to generate the target output.  
7. **Publish** once `door_positions` is confirmed in inventory.  

**Applicability:**  
This workflow was validated in trajectory **R01** (instance `FP09`), where all steps succeeded and publication was accepted. The sequence aligns with dependencies: `assembled_plan` (from stitching) is needed for axis extraction, and `wall_network` (from welding) is required for resolving door positions.  

**Unresolved Cases:**  
- **Untested possibility:** Could `calibrate_east_sheet` be skipped if `east_metric` is already present in starting_stock? (Not tested here, as `east_metric` was preloaded.)  
- **Evidence rules out:** Steps like `build_wall_footprints` or `extrude_walls` are unnecessary for this task, as they produce outputs unrelated to door positioning.  

**Alternative Explanations:**  
While this trajectory confirms the sequence, other orders (e.g., reordering `split_intersections` and `weld_endpoints`) might work if dependencies are met. However, this case establishes a confirmed path for door-position calibration.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Assemble Floor-Plan Model with Door Openings

**Supported Rules:**
- **Stitching fragments** (`stitch_sheets`) is required to assemble the base plan from `east_metric` and `west_metric` fragments.
- **Extracting and splitting wall axes** (`extract_wall_axes`, `split_intersections`) and **welding endpoints** (`weld_endpoints`) are necessary to form a coherent wall network (`wall_network`).
- **Resolving door positions** (`resolve_door_positions`) must precede wall extrusion to align openings with the model.
- **Tracing rooms** (`trace_rooms`) and **building floor slabs** (`build_floor_slabs`) are required for the structural components of the deliverable.

**Applicability:**
- The trajectory establishes that `assembled_plan`, `wall_network`, `door_positions`, and `floor_slabs` are intermediate steps toward the `complete_model`. However, **publication failed** because `walls_with_openings` (produced by `cut_openings`) and `wall_footprints` (produced by `build_wall_footprints`) were never generated. These are likely required for the `complete_model` deliverable.

**Unresolved Cases:**
- **Untested possibility:** The trajectory does not confirm whether `extrude_walls` (to create `wall_solids`) and `cut_openings` (to produce `walls_with_openings`) are required. The failure to publish may stem from missing these steps.
- **Evidence rules out:** The current inventory after step 7 lacks `walls_with_openings` and `wall_footprints`, which are likely prerequisites for publication. Reusing `door_positions` alone (from step 5) is insufficient without corresponding wall geometry.

**Trajectory Context:**
- **ID:** R08 (task_success: false)
- **Observations:** `floor_slabs` and `door_positions` were produced, but `walls_with_openings` and `wall_footprints` were absent. The submission tool (`publish`) was invoked prematurely. 

**Alternative Explanations:**
- The `complete_model` might require `wall_footprints` (not `walls_with_openings`) if openings are inferred from `room_boundaries` rather than explicit cutting. However, this contradicts the tool `cut_openings`'s purpose.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rule:**  
When the target is to deliver *door_positions* and the inventory includes `assembled_plan` (from stitched fragments), the required workflow is:  
1. **Extract wall axes** (`extract_wall_axes`) to define initial wall lines.  
2. **Split intersections** (`split_intersections`) to handle crossings/junctions.  
3. **Weld endpoints** (`weld_endpoints`) to form a connected wall network.  
4. **Resolve door positions** (`resolve_door_positions`) using the finalized wall network.  

**Applicability:**  
This sequence succeeded in trajectory **R12** with starting_stock containing `assembled_plan`, `east_metric`, `west_metric`, and `source_sheets`. The pre-existing assembled plan eliminated the need for `stitch_sheets`, and the focus on door positions avoided steps like `build_wall_footprints` or `calibrate_mosaic`.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:**  
  - No need to calibrate individual fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) since `east_metric` and `west_metric` were already present.  
  - No need to build physical walls (`extrude_walls`, `cut_openings`) as the task focused on coordinate resolution, not geometry creation.  

- **Untested possibilities:**  
  - Whether `split_intersections` could be skipped if walls had no crossings (not applicable here).  
  - Whether `trace_rooms` or `build_floor_slabs` might indirectly aid door positioning in other configurations.  

**Limitations:**  
This single example does not confirm that the workflow is universally required for *door_positions*. Alternative paths (e.g., using `calibrate_mosaic` first) remain plausible in cases where fragment alignment is unverified.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Resolve Door Positions After Wall Network Construction

**Supported Rule**:  
To deliver the scheduled door positions in model coordinates (`door_positions`), the `resolve_door_positions` tool must be executed **after** the `wall_network` is confirmed in the inventory. This step depends on prior completion of `split_intersections` and `weld_endpoints` to ensure wall connectivity.

**Applicability**:  
- **Required Dependency**: `wall_network` (produced by `weld_endpoints`) is a prerequisite for `resolve_door_positions`.  
- **Observations from R15**:  
  - The trajectory failed because `door_positions` was never generated.  
  - `resolve_door_positions` was not called, even though `wall_network` was available after step 2.  
  - The submission attempt in step 6 failed due to missing `door_positions`.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `resolve_door_positions` be bypassed if door positions are implicitly derived from `assembled_plan` or `source_sheets`?  
- **Evidence-Ruled-Out Possibility**: The trajectory confirms that `resolve_door_positions` is necessary to generate `door_positions`; no alternative path to this output is observed.  

**Action Plan**:  
1. Execute `split_intersections` → `weld_endpoints` to build `wall_network`.  
2. Call `resolve_door_positions` immediately after `wall_network` is confirmed.  
3. Submit via `publish` once `door_positions` is in inventory.  

**Caveat**: A single trajectory cannot confirm universal dependencies. Alternative workflows (e.g., using `cut_openings` or `extrude_walls` first) remain untested.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules (Confirmed by Trajectory R16):**  
- **`weld_endpoints` → `wall_network`** must precede wall-related operations (e.g., `build_wall_footprints`, `extrude_walls`) to establish connected wall structures.  
- **`resolve_door_positions` → `door_positions`** is required before `cut_openings` to ensure openings align with model coordinates.  
- **`trace_rooms` → `room_boundaries`** is necessary for defining spatial enclosures before building floors (`build_floor_slabs`).  
- **`build_floor_slabs` and `cut_openings`** are final steps for deliverables, requiring prior completion of wall solids (`wall_solids`).  
- **Publication** requires all artifacts: `floor_slabs`, `walls_with_openings`, and `room_boundaries` (implied by trajectory steps).  

**Applicability:**  
This sequence applies when starting with `assembled_plan`, `split_axes`, and `wall_axes` (as in R16's starting_stock). The order ensures dependencies (e.g., wall network before extrusion) are met.  

**Unresolved Cases:**  
- Untested: Whether `calibrate_mosaic` or `calibrate_east/west_sheet` could be omitted if `assembled_plan` is already metric-aligned.  
- Evidence rules out: Reusing `wall_axes` directly for `extrude_walls` without `weld_endpoints` (trajectory R16 voided no steps, implying dependency on `wall_network`).  

**Alternative Explanations:**  
Other trajectories might reorder `trace_rooms` and `resolve_door_positions` if door data is precomputed. However, R16 confirms the above workflow as valid.
</trajectory_skill>