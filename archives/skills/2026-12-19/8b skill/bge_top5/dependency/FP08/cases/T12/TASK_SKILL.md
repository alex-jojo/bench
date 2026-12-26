<trajectory_skill id="R02">


### Provisional Skill: **Floor Slab Construction via Wall Network and Room Boundaries**

**Supported Rules:**  
1. **Dependent Processing Sequence:**  
   - To produce `floor_slabs`, the following steps must be completed in order:  
     `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs`.  
   - This sequence ensures wall axes are structured, endpoints are joined into a network, footprints are generated, rooms are identified, and finally slabs are built.  

2. **Inventory Sufficiency:**  
   - The starting stock (`assembled_plan`, `metric_mosaic`, `source_sheets`) and intermediate outputs (`split_axes`, `wall_network`, `room_boundaries`) are sufficient to fulfill the target output `floor_slabs` without requiring additional tools like `extrude_walls` or `calibrate_east_sheet`.  

**Untested Possibilities:**  
- **Alternative Order:** Could `trace_rooms` or `build_wall_footprints` be reordered without breaking the chain? This remains untested in this instance.  
- **Tool Redundancy:** Could `split_intersections` or `weld_endpoints` be omitted if walls are already aligned? Not ruled out here.  

**Evidence-Ruled Out:**  
- **Extrusion Step:** The absence of `extrude_walls` in the trajectory (despite `wall_solids` being a tool) suggests it is not required for this task, as `wall_footprints` alone suffice for slab construction.  
- **Calibration Steps:** `calibrate_east_sheet`/`calibrate_west_sheet` are unnecessary here, as `assembled_plan` and `metric_mosaic` already provide alignment.  

**Alternative Explanations:**  
- The success of this trajectory might depend on pre-existing `assembled_plan` and `metric_mosaic` being fully calibrated, which could vary in other instances.  
- `trace_rooms` could theoretically be bypassed if room boundaries are inferred from `wall_network`, but this was not tested.  

**Applicability:**  
This skill applies to tasks requiring floor slab generation from planar drawings with pre-aligned wall data. It does not generalize to cases needing 3D wall extrusion or fragmented calibration steps.  

**Citation:** Trajectory `R02` (FP08) demonstrates this sequence leading to a successful publication of `floor_slabs`.
</trajectory_skill>

<trajectory_skill id="R03">


### Skill: **Floor Slabs Construction as a Required Precondition for Publication**

**Supported Rules:**  
1. **Floor Slabs Must Be Built Before Publication**: The trajectory's failed publication (step 6) indicates that the `complete_model` deliverable requires the `floor_slabs` output, which was never generated. The `build_floor_slabs` tool is explicitly needed to produce this artifact, as it is a prerequisite for the final deliverable.  
   - *Applicability*: This rule applies when the target deliverable includes "room floors" (as stated in the work order).  
   - *Observation*: The trajectory's `available_outputs` after step 5 lack `floor_slabs`, and publication was rejected, confirming its absence invalidates the candidate.  

2. **Order of Operations**: The `build_floor_slabs` tool should be executed **after** `extrude_walls` (to ensure wall solids exist) but **before** `cut_openings` or `resolve_door_positions` (to align floor slabs with wall openings).  
   - *Applicability*: This sequence ensures structural coherence between floors and walls.  
   - *Observation*: The trajectory omitted `build_floor_slabs`, leading to incomplete artifacts.  

**Untested Possibility**:  
- Could `floor_slabs` be optional in some configurations?  
  - *Evidence Rules It Out*: The work order explicitly requires "room floors" in the target, and the rejection of publication confirms `floor_slabs` is mandatory.  

**Alternative Explanations**:  
- Missing tools (e.g., `build_floor_slabs`) are the only unresolved case. Other steps (e.g., `trace_rooms`, `cut_openings`) were completed, so their absence is not the root cause.  

**Trajectory ID Reference**:  
- **R03** (FP08): The failed publication in step 6 directly links to the absence of `floor_slabs` in `available_outputs`.  

**Conclusion**:  
This skill emphasizes that `floor_slabs` are critical for the `complete_model` deliverable. Future tasks must include `build_floor_slabs` after `extrude_walls` but before final steps.
</trajectory_skill>

<trajectory_skill id="R10">


### Skill: Sequential Processing for Floor-Plan Completion  
**Supported Rules**:  
1. **Room Boundaries First**: `trace_rooms` must precede `build_floor_slabs` to define floor slab boundaries.  
2. **Door Positioning Before Openings**: `resolve_door_positions` must occur before `cut_openings` to locate openings accurately.  
3. **Wall Solids Availability**: If `wall_solids` is in starting_stock, skip `extrude_walls` (as in this case).  
4. **Final Publication**: `publish` requires all outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`, etc.) to be present.  

**Applicability**:  
Valid for instances where `wall_solids` is already in starting_stock, ensuring `cut_openings` can proceed without `extrude_walls`.  

**Unresolved Cases**:  
- If `wall_solids` is absent, `extrude_walls` may be required (not tested here).  
- Calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`) were unused; their necessity depends on missing `assembled_plan` or `metric_mosaic`.  

**Citations**:  
- Trajectory `R10` confirms success with `wall_solids` in starting_stock.  
- Steps 1–5 demonstrate the required sequence without extruding walls.  

**Alternative Explanations**:  
- The absence of `calibrate_mosaic` suggests the `metric_mosaic` in starting_stock was sufficient for alignment.  
- `split_intersections` or `extract_wall_axes` were not used, implying their outputs were redundant or already satisfied by prior steps.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Extrude Walls First**: `extrude_walls` must precede `cut_openings` to generate `wall_solids`, which are required for openings.  
2. **Room Boundaries Before Floors**: `trace_rooms` (producing `room_boundaries`) must occur before `build_floor_slabs` to define floor slab extents.  
3. **Door Positions Dependency**: `resolve_door_positions` must precede `cut_openings` to provide coordinates for openings.  
4. **Final Publication**: `publish` requires all artifacts (`assembled_plan`, `floor_slabs`, `walls_with_openings`, etc.) to be present.  

**Observations**:  
- Trajectory **R16** successfully completes the task by following this sequence, with no irreversible failures.  
- `cut_openings` depends on `resolve_door_positions` and `wall_solids` (from `extrude_walls`), confirming dependencies.  
- `build_floor_slabs` is applied after `trace_rooms`, aligning with room-boundary-defined floor areas.  

**Unresolved Cases**:  
- **Alternative Order**: Could `stitch_sheets` or `calibrate_mosaic` be inserted earlier? The evidence does not rule this out, as starting_stock includes `assembled_plan` and `metric_mosaic` pre-emptively.  
- **Parallel Processing**: Might `calibrate_east_sheet`/`calibrate_west_sheet` be executed in parallel? The trajectory does not test this, so it remains untested.  

**Applicability**: Valid for instances with starting_stock including `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, `wall_footprints`, and `wall_network`. Not universally applicable without further testing.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rules:**  
1. **Floor Slabs and Walls Must Be Constructed First:**  
   - `build_floor_slabs` and `extrude_walls` are prerequisites for the final model. Observations in trajectory R20 confirm that `floor_slabs` and `wall_solids` are generated before resolving door positions or cutting openings.  
   - **Applicability:** Required for any instance with a "complete_model" target.  
   - **Unresolved Case:** If floor slabs or walls are missing from starting_stock, this step would fail, but the trajectory assumes these are available.  

2. **Door Openings Require Intermediate Steps:**  
   - `resolve_door_positions` must precede `cut_openings` to produce `walls_with_openings`. Trajectory R20 validates this dependency.  
   - **Applicability:** Mandatory for models with scheduled door openings.  
   - **Untested Possibility:** Could door positions be inferred without explicit resolution? The evidence rules this out here, as `door_positions` is a required input for `cut_openings`.  

3. **Final Publication Depends on All Artifacts:**  
   - `publish` requires `floor_slabs`, `wall_solids`, `walls_with_openings`, and other components (e.g., `assembled_plan`, `room_boundaries`). Trajectory R20’s successful publication confirms this.  
   - **Applicability:** General rule for deliverables requiring full model integration.  
   - **Alternative Explanation:** If `walls_with_openings` is missing, publication would fail. This aligns with the trajectory’s success.  

**Citations:**  
- Trajectory R20 (steps 1–5) demonstrates the sequence and dependencies.  
- Observations in steps 1–4 show incremental output creation.  
- The final `publish` step in step 5 confirms all required outputs are present.  

**Limitation:** This sequence is validated for FP08 but may not apply universally (e.g., if starting_stock differs).
</trajectory_skill>