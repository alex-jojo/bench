<trajectory_skill id="R05">


### Provisional Skill:  
**Sequence for Creating Walls with Openings**  
To produce `walls_with_openings`, the following steps are required in this order:  
1. **Build wall footprints** (`build_wall_footprints`) to generate `wall_footprints`.  
2. **Extrude walls** (`extrude_walls`) using `wall_footprints` to create `wall_solids`.  
3. **Cut openings** (`cut_openings`) with `door_positions` (from starting stock) and `wall_solids` to yield `walls_with_openings`.  

---

### Observations Established:  
- **Necessity of Order**: The trajectory confirms that `extrude_walls` must precede `cut_openings` because `wall_solids` (a prerequisite for `cut_openings`) is only generated after extrusion.  
- **Dependency on Starting Stock**: The availability of `door_positions` in the starting stock allows `cut_openings` to proceed without additional steps.  
- **Success via Valid Path**: The sequence completes the task successfully, validating the workflow for this instance.  

---

### Distinguished Cases:  
- **Ruled Out**: Alternative paths (e.g., cutting openings before extrusion) are invalid because `wall_solids` is not available initially.  
- **Untested Possibility**: If `wall_solids` were pre-existing in the inventory, skipping `extrude_walls` might be viable. However, this instance’s starting stock does not include `wall_solids`, making such a path inapplicable here.  

---

### Alternative Explanations Preserved:  
- **Tool Variability**: Other tools (e.g., `weld_endpoints` or `split_intersections`) are not required here, as the trajectory does not involve them.  
- **Resource Constraints**: The limited work units (12) and calls (14) suggest the workflow prioritizes minimal steps, aligning with the observed sequence.  

This skill applies specifically to instances where `wall_solids` must be generated from `wall_footprints` and `door_positions` are pre-existing.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill: **Build Floor Slabs After Wall Network Completion**

#### **Supported Rules**
1. **Mandatory Step**: To fulfill the target of delivering floor slabs for every enclosed room, the `build_floor_slabs` tool must be executed **after** the `weld_endpoints` operation completes. This is inferred from the trajectory's failure to produce `floor_slabs` despite completing wall-related operations (`wall_network`).  
   - **Applicability**: Valid only when `wall_network` is present in the inventory and `floor_slabs` is required as the deliverable.  
   - **Evidence**: The trajectory (R06) completed `weld_endpoints` but skipped `build_floor_slabs`, leading to a publication rejection. This rules out the possibility of deriving `floor_slabs` from earlier outputs like `assembled_plan` or `metric_mosaic`.  

2. **Single-Use Constraint**: Repeating `build_floor_slabs` or using it with missing inputs (e.g., no `wall_network`) would void the candidate, as per the public instructions.  

#### **Unresolved Cases**
- **Alternative Path**: Could `floor_slabs` be generated indirectly via `calibrate_mosaic` or `stitch_sheets`? The evidence does not support this, as these tools produce calibration outputs, not structural elements.  
- **Tool Dependency**: The trajectory’s failure does not confirm whether `build_floor_slabs` requires additional inputs (e.g., room boundaries or door positions).  

#### **Citations**
- **Trajectory R06**: Steps 1–3 completed wall network operations but omitted `build_floor_slabs`, resulting in a rejected publication.  
- **Tool Constraints**: The `build_floor_slabs` tool is explicitly listed as producing `floor_slabs`, which is the required output for the work order.  

This skill is provisional and applies only to instances where the workflow includes wall network creation but lacks explicit floor slab generation.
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