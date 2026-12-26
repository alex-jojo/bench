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

<trajectory_skill id="R05">


### Provisional Skill: Wall Model Assembly Workflow

**Supported Rule**:  
To deliver `walls_with_openings`, execute **`build_wall_footprints` → `extrude_walls` → `cut_openings`** in sequence. This chain is required when starting stock includes `door_positions` (for scheduling openings) and prerequisites like `wall_network`/`split_axes` (for footprint derivation).  

**Applicability**:  
- Confirmed by trajectory **R05**, where these steps completed the target output with 3 calls (excluding submission).  
- `build_wall_footprints` depends on implicit wall network data (`wall_network` in starting_stock).  
- `cut_openings` requires `door_positions` (present in starting_stock) to locate openings.  

**Unresolved Cases**:  
- **Untested**: Whether `extrude_walls` could bypass `build_wall_footprints` if `wall_solids` were pre-existing.  
- **Ruled Out**: Reordering steps (e.g., `cut_openings` before `extrude_walls`) would fail due to missing `wall_solids` input.  

**Observations**:  
- Starting_stock already included `wall_network` and `split_axes`, enabling `build_wall_footprints`.  
- `metric_mosaic`/`assembled_plan` were unused in this path, suggesting they are optional for this target.  

**Alternative Explanations**:  
- If `door_positions` were absent, `resolve_door_positions` might precede `cut_openings`.  
- Calibration steps (`calibrate_*`) were unnecessary here, but their omission is untested.  

This rule applies to instances where wall footprints must be generated from a network and openings scheduled via pre-existing positions.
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