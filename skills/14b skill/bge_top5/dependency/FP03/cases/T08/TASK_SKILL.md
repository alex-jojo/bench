<trajectory_skill id="R01">


### Provisional Skill: Floor Slab Fabrication Workflow

**Supported Rule:**  
To deliver room floor slabs (`floor_slabs`), **calibrate both drawing fragments** (east/west sheets), **stitch them into an assembled plan**, then **process wall geometry** (extract axes → split intersections → weld endpoints → trace rooms), and finally **build slabs from room boundaries**. Submission requires confirming `floor_slabs` in inventory.

**Applicability:**  
- **Required dependencies** (observed in trajectory R01):  
  `calibrate_west_sheet` → `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish`.  
  Starting stock must include `east_metric` and `source_sheets` (as in R01).  

- **Inventory checks**:  
  `assembled_plan` (from stitching) is required for wall-axis extraction. `wall_network` (from welding) enables room boundary tracing.  

**Unresolved Cases:**  
- **Untested possibility**: Could `calibrate_east_sheet` be skipped if `east_metric` is already in starting stock? (Not ruled out here; R01 assumed `east_metric` was pre-existing.)  
- **Alternative paths**: Could `split_intersections` and `weld_endpoints` be reordered? (Evidence does not test this; R01 followed the observed sequence.)  

**Constraints:**  
- Repeating operations (e.g., re-calibrating sheets) voids the candidate.  
- Submission must wait until `floor_slabs` is confirmed (as in step 8 of R01).  

**Observations from R01:**  
- All steps earned reward 1, confirming the sequence's validity for this instance.  
- Work units decreased incrementally with each operation, aligning with single-use processing rules.  

**Note:** This rule applies to the specific deliverable `floor_slabs` and may not generalize to other tasks (e.g., calibrating mosaics or cutting openings).
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Room Floor Slab Workflow

**Supported Rule:**  
To deliver *floor_slabs* for enclosed rooms, **trace_rooms** must be executed first to generate *room_boundaries*. This is required before calling *build_floor_slabs*.

**Applicability:**  
- Observed in trajectory **R10**: The task failed after attempting *resolve_door_positions* without first tracing rooms or building floor slabs.  
- *room_boundaries* (from *trace_rooms*) is a logical prerequisite for *build_floor_slabs*, as rooms must be identified before generating slabs.  

**Unresolved Cases:**  
- Whether *resolve_door_positions* is ever required for *floor_slabs* (trajectory R10 suggests it is not, but this remains untested).  
- Whether *trace_rooms* depends on prior wall network operations (e.g., *wall_network* from *weld_endpoints*).  

**Evidence Rules Out:**  
- *resolve_door_positions* as a required step for *floor_slabs* (failed attempt in R10 with no subsequent success).  

**Alternative Explanations:**  
- The failure in R10 may have stemmed from missing *wall_solids* (required for *resolve_door_positions*), not from the step itself.  
- *trace_rooms* might depend on *wall_network* (from *weld_endpoints*), which was completed in R10 but not used.  

**Action Plan for Future Tasks:**  
1. Use *trace_rooms* to generate *room_boundaries*.  
2. Call *build_floor_slabs* with *room_boundaries* as input.  
3. Avoid *resolve_door_positions* unless walls require openings (not needed for floor slabs).  

**Cited Trajectory:** R10 (failed attempt to resolve door positions without room tracing).
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Floor Slab Fabrication Workflow

**Supported Rules**  
When tasked with delivering floor slabs for enclosed rooms (target: `floor_slabs`), the following sequence is supported by observations from trajectory **R12**:  
1. **Process wall axes**: Use `split_intersections` (produces `split_axes`) and `weld_endpoints` (produces `wall_network`) to refine wall geometry from initial `wall_axes`.  
2. **Identify rooms**: Run `trace_rooms` (produces `room_boundaries`) to define enclosed spaces using the processed wall network.  
3. **Generate floor slabs**: Execute `build_floor_slabs` once `room_boundaries` are available.  
4. **Publish**: Submit via `publish` only when `floor_slabs` is confirmed in inventory.  

**Applicability**  
This workflow applies when starting with `wall_axes` and requiring `floor_slabs`, as in trajectory R12. The sequence ensures dependencies (e.g., `wall_network` for `trace_rooms`) are met before final output.  

**Unresolved Cases**  
- **Untested possibilities**: Could `split_intersections` and `weld_endpoints` be reordered? Could `trace_rooms` bypass `wall_network` if `room_boundaries` already exist?  
- **Evidence rules out**: No alternative path to `floor_slabs` is confirmed here. For example, skipping `split_intersections` or `weld_endpoints` would leave `wall_network` incomplete, blocking `trace_rooms`.  

**Notes**  
This skill is provisional; a single trajectory cannot confirm universal rules. Alternative workflows (e.g., using `stitch_sheets` or `calibrate_mosaic`) are untested in this context.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules & Dependencies**  
1. **Wall Footprint → Extrusion → Door Positioning**:  
   - `build_wall_footprints` (step 1) must precede `extrude_walls` (step 2) to generate `wall_solids`, which are required for `resolve_door_positions` (step 5) and `cut_openings` (step 6).  
   - *Observation*: Trajectory R14 confirmed this sequence enabled `walls_with_openings` (available after step 6).  

2. **Room Boundaries → Floor Slabs**:  
   - `trace_rooms` (step 3) produces `room_boundaries`, which likely informs `build_floor_slabs` (step 4).  
   - *Observation*: `floor_slabs` were completed after room boundaries were established.  

3. **Publication Requirements**:  
   - Final submission via `publish` (step 7) required `floor_slabs` (step 4) and `walls_with_openings` (step 6), along with pre-existing `assembled_plan` and `split_axes` from starting_stock.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**: Whether `stitch_sheets` or `calibrate_mosaic` could substitute for pre-existing `assembled_plan` (starting_stock).  
- **Ruled Out**: No need for `calibrate_east_sheet`/`calibrate_west_sheet` (starting_stock already included `east_metric`/`west_metric`).  

**Alternative Explanations**  
- The order of `trace_rooms` (step 3) and `build_floor_slabs` (step 4) might be flexible if `room_boundaries` are already inferred from `wall_network` (starting_stock).  
- `split_intersections` (not used) could potentially replace `split_axes` in starting_stock, but this was not tested here.  

**Applicability**  
This skill applies to instances requiring `complete_model` with room floors and walls-with-openings, given pre-assembled plans and metrics. Reuse of starting_stock outputs avoids redundant processing.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Room Floor Slab Delivery Workflow

**Supported Rule**:  
When the target is *"Deliver the floor slab for every enclosed room"* and the required output is `floor_slabs`, the following sequence is valid:  
1. **`weld_endpoints`** (to form `wall_network` from existing `wall_axes`/`split_axes`).  
2. **`trace_rooms`** (to generate `room_boundaries` from `wall_network`).  
3. **`build_floor_slabs`** (to produce `floor_slabs` using `room_boundaries`).  
4. **`publish`** (once `floor_slabs` is confirmed in inventory).  

**Observations from Trajectory R20**:  
- Starting stock included `assembled_plan`, `split_axes`, and `wall_axes`, implying prior calibration/stitching steps were already completed.  
- `weld_endpoints` and `trace_rooms` were required to derive `room_boundaries`, which was missing initially.  
- `build_floor_slabs` succeeded immediately after `room_boundaries` was available.  
- Submission via `publish` was valid only after `floor_slabs` was confirmed.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled out**: No need for `extrude_walls` or `cut_openings` (not part of the deliverable).  
- **Untested**: Whether `split_intersections` or `extract_wall_axes` could be skipped if `split_axes` is already in starting_stock.  

**Caveats**:  
- This sequence is provisional; a single example cannot confirm universal dependencies.  
- Alternative paths (e.g., reordering `weld_endpoints`/`trace_rooms`) may exist but were not tested here.  

**Applicability**:  
Use this workflow when the deliverable explicitly requires `floor_slabs` and the starting_stock includes `wall_axes`/`split_axes` but not `room_boundaries`.
</trajectory_skill>