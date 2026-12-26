<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution via Assembled Plan Calibration  
**Supported Rule**: To deliver `door_positions`, calibrate both fragments (`calibrate_east_sheet`, `calibrate_west_sheet`), stitch them into an assembled plan (`stitch_sheets`), extract and split wall axes (`extract_wall_axes`, `split_intersections`), weld endpoints into a network (`weld_endpoints`), and resolve door positions using the network (`resolve_door_positions`).  
**Applicability**: Valid when starting stock includes `east_metric` and `source_sheets`, and the target requires `door_positions` derived from fragmented drawings.  
**Observations**:  
- Trajectory R01 confirms this sequence produces `door_positions` successfully (step 6, `process_score` = 1.0).  
- Intermediate outputs (`assembled_plan`, `wall_network`) are critical for resolving door positions.  
**Untested Possibility**: Alternative paths (e.g., bypassing `stitch_sheets` via direct calibration) may exist but are not validated here.  
**Evidence Rules Out**: Reordering steps (e.g., resolving doors before assembling sheets) would fail due to missing dependencies (e.g., `assembled_plan` is required for `resolve_door_positions`).  
**Note**: This sequence does not establish an "always" rule but provides a validated pathway for similar tasks.
</trajectory_skill>

<trajectory_skill id="R05">


### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required. This is inferred from the successful trajectory where each step's output was a prerequisite for the next.  

**Applicability**:  
- **Confirmed**: The order of operations is critical. For example, `resolve_door_positions` (step 3) must precede `cut_openings` (step 4) to locate openings in model coordinates.  
- **Unresolved**: The trajectory does not address alternative paths (e.g., using `split_intersections` or `weld_endpoints` before `extrude_walls`). These tools may or may not be relevant depending on the starting stock.  

**Excluded Possibilities**:  
- **Rules Out**: Skipping `resolve_door_positions` (e.g., attempting `cut_openings` directly on `wall_solids`) would fail, as evidenced by the irreversible failure in step 3 if this step were omitted.  
- **Untested**: The role of `stitch_sheets` or `calibrate_mosaic` in this workflow is not addressed, as they were not used in the successful trajectory.  

**Limitation**: This rule applies to the specific instance where `starting_stock` included `wall_network` and `room_boundaries`, which may not generalize to all scenarios. A single example cannot confirm that this sequence is universally required.  

**Citation**: Trajectory `R05` (FP01) demonstrates the sequence leading to `walls_with_openings` with `task_success`: true.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Door Position Resolution Dependency  
**Supported Rule:** To deliver the required `door_positions`, the sequence **must** include:  
1. Calibrating both fragments (`calibrate_east_sheet`, `calibrate_west_sheet`).  
2. Stitching the sheets into an assembled plan (`stitch_sheets`).  
3. Extracting wall axes (`extract_wall_axes`) and splitting intersections (`split_intersections`).  
4. Extruding walls into solids (`extrude_walls`) and cutting openings (`cut_openings`).  
5. Resolving door positions via `resolve_door_positions`.  

**Applicability:** This rule applies when the target deliverable is `door_positions` and the starting stock includes `source_sheets` and one calibrated fragment (`west_metric`).  

**Unresolved Cases:**  
- The trajectory **R07** failed to execute `calibrate_west_sheet` or `resolve_door_positions`, leading to a rejected publication. This rules out skipping steps 1–5.  
- Alternative paths (e.g., using `metric_mosaic` instead of `assembled_plan`) are untested but could be viable if `calibrate_mosaic` is available.  

**Observation:** The trajectory’s failure confirms that missing steps (e.g., wall extrusion, opening cuts) prevent achieving `door_positions`, even if earlier steps (e.g., axis splitting) are completed.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rules:**  
1. **Extrude walls** (`extrude_walls`) must precede **resolving door positions** (`resolve_door_positions`) to generate `wall_solids`, which are required for `door_positions` and subsequent `walls_with_openings`.  
2. **Cut openings** (`cut_openings`) depends on both `door_positions` and `wall_solids` to produce `walls_with_openings`.  
3. **Trace rooms** (`trace_rooms`) requires `wall_network` (from starting_stock) and `wall_axes` (from starting_stock) to derive `room_boundaries`, which are needed for `floor_slabs`.  
4. **Build floor slabs** (`build_floor_slabs`) depends on `room_boundaries` and `wall_solids` to produce `floor_slabs`.  
5. **Publish** (`publish`) is valid only when all required outputs (`assembled_plan`, `walls_with_openings`, `floor_slabs`, `room_boundaries`, etc.) are present.  

**Applicability:**  
This sequence is validated by trajectory **R10**, where each step incrementally increases the `process_score` and culminates in a successful publication. The order ensures dependencies are met (e.g., `wall_solids` → `door_positions` → `walls_with_openings`).  

**Untested Possibilities:**  
- Could `trace_rooms` be reordered before `cut_openings`? The evidence does not rule this out, as `room_boundaries` and `walls_with_openings` might be independent in some workflows.  
- Could `calibrate_mosaic` or `stitch_sheets` be used to replace `assembled_plan`? The starting_stock includes `assembled_plan`, so its necessity is untested here.  

**Ruled Out Cases:**  
- Skipping `extrude_walls` would prevent `wall_solids`, which are critical for `cut_openings` and `walls_with_openings`.  
- Reusing `wall_network` (from starting_stock) without `split_axes` or `wall_axes` is invalid, as these are prerequisites for `wall_network` in other contexts.  

**Alternative Explanations:**  
This trajectory may not account for workflows where `calibrate_mosaic` or `stitch_sheets` are used earlier. The skill assumes the given sequence is optimal but does not exclude other valid paths.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required.  
**Applicability**: Valid when starting stock includes `assembled_plan`, `wall_axes`, `east_metric`, and `west_metric`. The `cut_openings` step depends on prior wall solid generation and door position resolution.  
**Observations**:  
- Trajectory R18 successfully completes all steps, with `walls_with_openings` generated after `resolve_door_positions` (step 6).  
- The `publish` tool is valid only after `walls_with_openings` is in inventory (step 7).  
**Unresolved Cases**:  
- If `door_positions` is missing, `cut_openings` cannot proceed.  
- Alternative paths (e.g., skipping `split_intersections`) may fail, but this sequence is confirmed effective here.  
**Caveat**: This rule applies to the instance where `assembled_plan` and metric calibrations (`east_metric`, `west_metric`) are present. Other configurations may require adjustments.  

**Cited Evidence**: Trajectory R18 (steps 1–7), where all steps completed without failure and `walls_with_openings` was accepted.
</trajectory_skill>