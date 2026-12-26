<trajectory_skill id="R03">


### Provisional Skill: Room Floor Slab Construction Workflow

**Supported Rules:**  
1. **Split Axes First**  
   - `split_intersections` must precede `weld_endpoints` to process wall axes into a network.  
   - *Observation R03*: `split_axes` was required to generate `wall_network` for room boundary detection.  

2. **Wall Network → Room Boundaries**  
   - `weld_endpoints` (producing `wall_network`) is a prerequisite for `trace_rooms` (producing `room_boundaries`).  
   - *Observation R03*: `wall_network` was explicitly needed to identify enclosed rooms.  

3. **Direct Floor Slab Dependency**  
   - `build_floor_slabs` requires `room_boundaries` as input.  
   - *Observation R03*: `room_boundaries` were present in the inventory when `build_floor_slabs` was executed.  

4. **Submission Triggers**  
   - `publish` is only valid when `floor_slabs` are confirmed in the inventory.  
   - *Observation R03*: Submission occurred after `floor_slabs` were explicitly listed in `available_outputs`.  

**Unresolved Cases:**  
- **Alternative Pathways?**  
  - Untested: Could `stitch_sheets` or `calibrate_mosaic` influence this workflow?  
  - Ruled Out: No evidence that `extrude_walls` or `cut_openings` are required for floor slabs in this task.  

**Constraints:**  
- Starting stock must include `wall_axes` (as in R03).  
- Reordering `split_intersections`/`weld_endpoints` would void the candidate (per public rules).  

**Caveat:**  
This skill is provisional. A single example cannot confirm that `split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` is universally required. Alternative dependencies (e.g., using `source_sheets` directly) remain untested.  

---  
*Trajectory R03 establishes these rules but does not invalidate other potential workflows.*
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Room Floor Delivery (Instance FP10)

**Supported Rule:**  
To deliver room floor slabs (`floor_slabs`), **build_floor_slabs** must be executed **after** establishing a `wall_network` via the sequence:  
`extract_wall_axes → split_intersections → weld_endpoints → build_floor_slabs → publish`.  

**Applicability:**  
- Observed in trajectory **R06**: Steps `extract_wall_axes`, `split_intersections`, and `weld_endpoints` were completed (confirmed by `available_outputs` and `process_score` progression).  
- **Missing**: `build_floor_slabs` was never invoked, and `floor_slabs` was absent from `available_outputs` during the failed `publish` attempt.  

**Unresolved Cases:**  
- **Untested possibility**: Whether `build_floor_slabs` depends on additional prerequisites (e.g., `room_boundaries` from `trace_rooms`).  
- **Evidence rules out**: Publishing without `floor_slabs` (trajectory R06’s rejected `publish` confirms this).  

**Alternative Explanations:**  
- The `assembled_plan` and `metric_mosaic` in `starting_stock` might bypass some steps, but the failure to generate `floor_slabs` directly invalidates the deliverable.  

**Trajectory Evidence:**  
- R06: `publish` failed despite completing wall-network steps, indicating `floor_slabs` were not built.  
- `process_score` reached 0.5 (3/6 steps completed) but task success was `false`.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Door Positioning First**: Resolve door positions (`resolve_door_positions`) before extruding walls to ensure openings align with model coordinates.  
   - *Observation*: Trajectory R10 executed `resolve_door_positions` (Step 1) before wall operations.  
2. **Room Boundaries Dependency**: Trace rooms (`trace_rooms`) to define room boundaries before building floor slabs.  
   - *Observation*: `trace_rooms` (Step 2) preceded `build_floor_slabs` (Step 3) in R10.  
3. **Wall Assembly Sequence**:  
   - Build wall footprints (`build_wall_footprints`) → Extrude walls (`extrude_walls`) → Cut openings (`cut_openings`).  
   - *Observation*: R10 followed this sequence (Steps 4–6) to produce `walls_with_openings`.  
4. **Submission Triggers**: Use `publish` only when `floor_slabs`, `walls_with_openings`, and `room_boundaries` are confirmed.  
   - *Observation*: R10 submitted successfully after all required artifacts were present (Step 7).  

**Applicability**  
- Requires starting_stock with `assembled_plan`, `wall_network`, and `split_axes` (as in R10).  
- Avoids recalibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or stitching sheets (`stitch_sheets`) since these were already provided.  

**Unresolved Cases**  
- *Untested Possibility*: Could `weld_endpoints` or `split_intersections` be skipped if `wall_network` is already provided?  
- *Evidence Rules Out*: Repeating `extrude_walls` or `build_wall_footprints` (single-use operations).  

**Trajectory Evidence**  
- R10 successfully completed `resolve_door_positions` → `trace_rooms` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `cut_openings` → `publish`.  
- All steps earned reward 1, confirming their necessity for `complete_model`.  

**Alternative Explanations**  
- If `wall_solids` were precomputed, `extrude_walls` might be skipped. However, R10’s trajectory shows it was required.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Floor Slab Construction Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms (`floor_slabs`), the following sequence is required:  
1. **Weld endpoints** (`weld_endpoints`) to form a connected wall network (`wall_network`).  
2. **Trace rooms** (`trace_rooms`) to identify room boundaries (`room_boundaries`).  
3. **Build floor slabs** (`build_floor_slabs`) using the resulting wall network and room boundaries.  

**Applicability:**  
- This workflow was successful in trajectory **R11**, where `floor_slabs` were produced after `wall_network` and `room_boundaries` were confirmed.  
- The starting inventory included `wall_axes` and `split_axes`, but these alone were insufficient; `weld_endpoints` and `trace_rooms` were explicitly required.  

**Unresolved Cases:**  
- **Untested possibilities:** Whether `extrude_walls` or `cut_openings` could be omitted or reordered (not tested here).  
- **Alternative explanations:** The `wall_network` might implicitly depend on prior steps like `extract_wall_axes` or `split_intersections`, but these were already present in the starting stock.  

**Evidence Rules Out:**  
- Direct construction of `floor_slabs` without first resolving `wall_network` and `room_boundaries`.  

**Trajectory Reference:**  
- R11: `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish` (task success).
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Trace Rooms First**: `trace_rooms` must precede floor slab construction (`build_floor_slabs`) to define room boundaries. Observed in trajectory R14, where `room_boundaries` were generated before `floor_slabs`.  
2. **Wall Workflow Sequence**:  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` is required to produce `walls_with_openings`. Confirmed in R14: `wall_footprints` → `wall_solids` → `walls_with_openings` were sequentially generated.  
3. **Publication Dependency**: `publish` requires `floor_slabs` and `walls_with_openings` in inventory. R14 succeeded after both were confirmed.  

**Applicability**  
- Starting stock must include `assembled_plan`, `door_positions`, and `wall_network` (as in R14).  
- Avoid redundant steps like `calibrate_east_sheet`/`calibrate_west_sheet` if `metric_mosaic` is already present.  

**Unresolved Cases**  
- **Untested Possibility**: Could `split_intersections` or `weld_endpoints` be omitted if `wall_network` is pre-existing? Not ruled out here.  
- **Alternative Paths**: Reordering `trace_rooms` after `extrude_walls` might work if room boundaries depend on wall geometry, but this was untested in R14.  

**Citations**  
- Trajectory R14: Steps 1–6 confirmed dependencies.  
- Observations: `room_boundaries` enabled `floor_slabs`; `walls_with_openings` were required for `publish`.  

**Note**: This skill applies to instances with pre-assembled plans and door positions. Other configurations may require calibration or intersection-splitting steps.
</trajectory_skill>