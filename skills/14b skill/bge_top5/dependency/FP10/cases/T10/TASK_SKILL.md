<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rule**:  
To deliver door positions in model coordinates, process the assembled plan through the following sequence:  
1. **Calibrate the assembled drawing** (`calibrate_mosaic`) to establish metric alignment.  
2. **Extract wall axes** (`extract_wall_axes`) to define structural boundaries.  
3. **Split axes at intersections** (`split_intersections`) to refine geometry.  
4. **Weld endpoints into a wall network** (`weld_endpoints`) to form continuous walls.  
5. **Resolve door positions** (`resolve_door_positions`) using the finalized wall network.  

**Applicability**:  
This workflow was successful in trajectory `R01` (door-position table for FP10). The `assembled_plan` (from starting_stock) required calibration before axis extraction, and all intermediate outputs (`split_axes`, `wall_network`) were necessary prerequisites for resolving door positions.  

**Unresolved Cases**:  
- Untested: Could `calibrate_east_sheet`/`calibrate_west_sheet` replace `calibrate_mosaic` if source sheets were unaligned?  
- Evidence rules out: Skipping `split_intersections` or `weld_endpoints` (both were required for `resolve_door_positions` to succeed).  

**Observations**:  
- `calibrate_mosaic` (step 1) produced `metric_mosaic`, which was unused but confirmed as a valid operation.  
- `resolve_door_positions` (step 5) directly generated the required `door_positions` output, enabling submission via `publish`.  

**Alternative Explanations**:  
Other workflows (e.g., using `trace_rooms` or `build_wall_footprints`) were not tested in this instance.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Wall Opening Preparation Workflow

**Supported Rule:**  
To deliver *walls_with_openings*, the sequence **build_wall_footprints → extrude_walls → cut_openings** is required. This chain ensures wall geometry is defined (via footprints), extended to full height (via extrusion), and then openings are cut based on pre-registered door positions.

**Applicability:**  
- **Observed Conditions (Trajectory R12):**  
  - Starting stock included `door_positions` and `wall_network`, but not `wall_footprints` or `wall_solids`.  
  - `build_wall_footprints` created wall footprints, which were extruded into `wall_solids`.  
  - `cut_openings` used `wall_solids` and `door_positions` to produce `walls_with_openings`.  
  - Submission via `publish` succeeded only after `walls_with_openings` was confirmed.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `weld_endpoints` or `split_intersections` could be omitted if wall networks are already topologically complete (not required here).  
- **Ruled Out:**  
  - Calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`) were unnecessary, as `metric_mosaic` and `assembled_plan` were already in starting_stock.  
  - `trace_rooms` and `stitch_sheets` were irrelevant to the wall-opening workflow, as room boundaries and sheet registration were not prerequisites for `walls_with_openings`.  

**Alternative Explanations Preserved:**  
- The success of `build_wall_footprints` might depend on unobserved preprocessing (e.g., `weld_endpoints`).  
- `extrude_walls` could theoretically use alternative inputs (e.g., `wall_axes` instead of `wall_footprints`), but this was not tested.  

**Trajectory Evidence:**  
- R12 confirmed the workflow `build_wall_footprints → extrude_walls → cut_openings` achieved the target.  
- No evidence supports reordering these steps or substituting tools.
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

<trajectory_skill id="R18">


### Provisional Skill: Wall Opening Fabrication Workflow

**Supported Rule:**  
To deliver walls with scheduled openings, **build_wall_footprints** → **extrude_walls** → **resolve_door_positions** → **cut_openings** is a valid sequence. This path was confirmed in trajectory **R18**, where the required output `walls_with_openings` was achieved after these steps, enabling successful publication.

**Applicability:**  
- **Starting Stock Requirements:** If `wall_network`, `wall_axes`, and `assembled_plan` are pre-existing (as in R18), **build_wall_footprints** can be executed directly without prior calibration or room tracing.  
- **Dependency Order:** `extrude_walls` must precede `resolve_door_positions` (as in R18), since door coordinates require solid wall geometry.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `calibrate_east_sheet`/`calibrate_west_sheet` be skipped if `metric_mosaic` is already in starting_stock? The evidence does not rule this out, but it was unnecessary in R18.  
- **Alternative Paths:** The trajectory does not confirm whether `split_intersections` or `trace_rooms` are required for `build_wall_footprints` (they were not used in R18).  

**Observations from R18:**  
- `walls_with_openings` was produced after `cut_openings`, which consumed 1 work unit and 1 call.  
- Publication succeeded only after all required artifacts (including `door_positions`) were confirmed in `available_outputs`.  

**Note:** A single trajectory does not establish universal dependencies. For example, `resolve_door_positions` might be optional if no openings are scheduled, but this case assumes openings were required.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Sequential Processing for Structural Elements**  
   - *Observations*: Trajectory R19 successfully completed `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` to generate foundational elements (`floor_slabs`, `wall_solids`).  
   - *Applicability*: These steps are required to establish the base geometry before adding openings or calibrations.  
   - *Evidence*: All intermediate outputs (`floor_slabs`, `wall_solids`) were confirmed in `available_outputs` before `cut_openings` and `publish`.  

2. **Door Openings Require Position Resolution**  
   - *Observations*: `resolve_door_positions` (producing `door_positions`) was executed before `cut_openings` (producing `walls_with_openings`).  
   - *Applicability*: Door positions must be resolved in model coordinates prior to modifying wall solids.  
   - *Evidence*: The trajectory’s process_score incremented after `resolve_door_positions`, indicating it was a required step for the deliverable.  

3. **Publication Depends on Full Inventory**  
   - *Observations*: `publish` succeeded only after all required artifacts (`floor_slabs`, `walls_with_openings`, etc.) were in `available_outputs`.  
   - *Applicability*: Submission requires the complete set of outputs listed in the work order’s `required_output` (`complete_model`).  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**: Whether `calibrate_east_sheet`/`calibrate_west_sheet` could be omitted if `metric_mosaic` (already in starting_stock) suffices for calibration.  
- **Ruled Out**: Repeating prior operations (e.g., re-running `extrude_walls`) would void the candidate, as confirmed by the "single-use processing" rule in the context.  

**Alternative Explanations**  
- The order of `build_wall_footprints` and `extrude_walls` might be flexible if wall footprints are implicitly derived from `wall_network` (in starting_stock). However, the trajectory explicitly executed both, suggesting explicit generation is required.  

**Cited Trajectory**  
- R19: Steps 1–6 confirm the sequence and dependencies for delivering `complete_model`.
</trajectory_skill>