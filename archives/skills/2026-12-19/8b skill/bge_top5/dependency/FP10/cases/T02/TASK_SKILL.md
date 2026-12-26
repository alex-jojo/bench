<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution via Wall Network Integration  
**Supported Rules**:  
1. **Sequence Dependency**: To resolve door positions (`door_positions`), the workflow requires prior calibration of the assembled plan (`metric_mosaic`), extraction of wall axes (`wall_axes`), splitting of axes at intersections (`split_axes`), and welding of endpoints into a wall network (`wall_network`). This sequence ensures geometric consistency for accurate door placement.  
2. **Prerequisite Inventory**: The starting stock must include `assembled_plan` and `source_sheets` to enable calibration and subsequent operations.  

**Applicability**:  
Valid when the target deliverable is `door_positions` and the initial inventory contains `assembled_plan` and `source_sheets`. The trajectory (R01) confirms this sequence works under these conditions.  

**Unresolved Cases**:  
- **Alternative Pathways**: The evidence does not rule out scenarios where `door_positions` might be derived without explicit axis splitting (`split_intersections`) or endpoint welding (`weld_endpoints`), though such paths are not tested here.  
- **Generalization**: This example does not establish a universal rule; other configurations (e.g., missing `metric_mosaic`) might invalidate the sequence.  

**Citations**:  
- Trajectory R01 observes `door_positions` is produced after `wall_network` (step 5), confirming the dependency.  
- No irreversible failures or voided candidates suggest the sequence is valid for this instance.  

**Note**: This skill is provisional and applies only to the recorded conditions. Alternative explanations remain possible without further testing.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Model Assembly Sequence  
**Supported Rules:**  
1. **Door Position Resolution First:** `resolve_door_positions` must precede `cut_openings` to locate openings in model coordinates.  
2. **Room Boundaries Define Scope:** `trace_rooms` generates `room_boundaries`, which is a prerequisite for `build_floor_slabs` to create floor slabs aligned with enclosed spaces.  
3. **Wall Network to Solids:** `weld_endpoints` (implicit via `wall_network`) and `extrude_walls` (from `wall_footprints`) are required to produce `wall_solids`, which are then modified by `cut_openings` to include door openings.  
4. **Calibration Dependency:** `metric_mosaic` (from `assembled_plan` and `source_sheets`) is a foundational output for subsequent steps, ensuring geometric consistency.  

**Applicability:**  
This sequence applies when starting stock includes `assembled_plan`, `split_axes`, `wall_axes`, `wall_network`, and `metric_mosaic`. The workflow assumes wall footprints and room boundaries are already derived from the plan.  

**Unresolved Cases:**  
- **Alternative Order for Walls:** Could `build_wall_footprints` be deferred if wall axes are derived from `split_axes`? The evidence does not rule this out, as `wall_footprints` is explicitly used in `extrude_walls`.  
- **Floor Slabs Dependency:** `build_floor_slabs` requires `room_boundaries`, but the trajectory assumes this is already available from `trace_rooms`. If `room_boundaries` were missing, `build_floor_slabs` would fail.  

**Cited Trajectory:**  
- **R10** demonstrates the sequence from `resolve_door_positions` to `publish`, with all intermediate outputs validated in `available_outputs`. The terminal `publication_accepted` confirms the workflow’s efficacy under these conditions.  

**Note:** This skill is context-specific to the instance’s starting stock and cannot generalize to scenarios lacking `assembled_plan` or `metric_mosaic`.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Room Boundaries First:** `trace_rooms` must precede `build_floor_slabs` to establish room boundaries for slab creation.  
2. **Wall Network Integration:** `wall_network` (from `weld_endpoints`) is a prerequisite for `extrude_walls` and `cut_openings`, ensuring consistent wall geometry.  
3. **Door Positioning Dependency:** `cut_openings` requires `door_positions` (from `resolve_door_positions`) and `wall_solids` (from `extrude_walls`).  
4. **Final Publication Condition:** `publish` is valid only when `floor_slabs`, `wall_solids`, and `walls_with_openings` are in the inventory.  

**Applicability:**  
This sequence applies to instances where the starting_stock includes `assembled_plan`, `door_positions`, `metric_mosaic`, `split_axes`, `wall_axes`, and `wall_network`.  

**Unresolved Cases:**  
- **Alternative Order:** Could `build_wall_footprints` be delayed until after `extrude_walls`? The evidence does not test this, but the current trajectory assumes wall footprints are foundational.  
- **Tool Redundancy:** Is `stitch_sheets` (which produces `assembled_plan`) redundant if `metric_mosaic` is already present? The trajectory includes `assembled_plan` in starting_stock, so its role is untested.  

**Cited Trajectory:**  
- **R14:** Observes successful completion via `trace_rooms → build_floor_slabs → build_wall_footprints → extrude_walls → cut_openings → publish`.  
- **Excluded Possibility:** Missing steps like `calibrate_east_sheet` or `calibrate_west_sheet` do not interfere, indicating they are not required for this specific deliverable.  

**Note:** This skill is context-specific to the given instance and cannot generalize to all workflows.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `extrude_walls` → `resolve_door_positions` → `cut_openings` is required. This is validated by trajectory **R18**, where these steps were executed in order, leading to the successful creation of `walls_with_openings` and publication.  

**Applicability**: This rule applies when the target output is `walls_with_openings` and the starting inventory includes `wall_network`, `wall_axes`, and `assembled_plan` (as in R18). The steps ensure wall solids are generated (`extrude_walls`), door positions are resolved (`resolve_door_positions`), and openings are cut (`cut_openings`).  

**Unresolved Case**: If `resolve_door_positions` is skipped, `cut_openings` cannot proceed, as evidenced by R18’s dependency chain. However, this does not rule out alternative workflows in different contexts (e.g., pre-defined openings).  

**Cited Evidence**: Trajectory R18’s steps 2–4 demonstrate the necessity of `extrude_walls` and `resolve_door_positions` as prerequisites for `cut_openings`. The terminal success confirms this sequence is valid for the recorded conditions.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Sequential Construction of Floor and Wall Elements with Door Openings

**Supported Rules:**  
1. **Order Dependency:**  
   - `build_floor_slabs` must precede `build_wall_footprints` and `extrude_walls` to ensure floor slabs are available for subsequent wall construction.  
   - `extrude_walls` (generating `wall_solids`) must occur before `resolve_door_positions` and `cut_openings` to provide the solid walls required for door openings.  
   - `resolve_door_positions` and `cut_openings` must be executed in sequence to translate door placements into physical openings.  

2. **Publishing Condition:**  
   - `publish` requires all artifacts (`floor_slabs`, `wall_solids`, `walls_with_openings`, `assembled_plan`, etc.) to be present in the inventory.  

**Applicability:**  
This sequence applies to work orders with starting_stock including `assembled_plan`, `metric_mosaic`, `room_boundaries`, `split_axes`, `wall_axes`, and `wall_network`. It assumes the target deliverable (`complete_model`) necessitates fully constructed floors, walls, and door openings.  

**Unresolved Cases:**  
- **Alternative Order:** Could `build_wall_footprints` be performed after `extrude_walls`? The evidence does not rule this out, but the observed trajectory prioritizes wall footprints before extrusion.  
- **Swapped Door Workflow:** If door positions are resolved without extruding walls first, would `cut_openings` still succeed? The trajectory’s success implies dependency on `wall_solids` for this step.  

**Cited Trajectory:**  
- **R19 (FP10):** The sequence of steps (build_floor_slabs → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → publish) was validated as functional.  

**Note:** This skill is provisional and applies only to instances with identical starting_stock and deliverable requirements. Variations in inputs or outputs may necessitate adjustments.
</trajectory_skill>