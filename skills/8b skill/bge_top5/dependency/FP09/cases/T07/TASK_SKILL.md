<trajectory_skill id="R05">


### Provisional Skill: Wall Model Construction Sequence  
**Supported Rules**:  
1. **Wall Construction Pipeline**: To deliver `walls_with_openings`, the sequence `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required. This chain ensures wall solids are generated, door positions are resolved, and openings are cut.  
2. **Preprocessing Dependencies**: The starting stock (`assembled_plan`, `wall_network`, `split_axes`, etc.) enables wall axis extraction and footprint construction, which are prerequisites for extrusion and opening cuts.  
3. **Final Publication**: `publish` must be called **only** after `walls_with_openings` is in the inventory, as confirmed by the terminal observation.  

**Unresolved Cases**:  
- **Alternative Sequences**: The evidence does not rule out scenarios where `resolve_door_positions` is performed before `extrude_walls`, though this trajectory validates the current order.  
- **Tool Redundancy**: Tools like `trace_rooms` or `calibrate_mosaic` are unused here; their necessity depends on variant task requirements.  

**Citations**:  
- Trajectory `R05` confirms the pipeline’s validity via successful output accumulation (`walls_with_openings` achieved in Step 4).  
- Observations in Steps 1–5 validate irreversibility of operations and correct inventory progression.  

**Applicability**: This skill applies to instances with similar starting stocks and deliverables, but may require adjustments for missing intermediate outputs (e.g., no `wall_axes` in this case).
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Constructing a Complete Floor-Plan Model  
**Supported Rules:**  
1. **Sequential Dependency Chain:**  
   - `trace_rooms` → `room_boundaries` (required for floor slab construction).  
   - `build_floor_slabs` (requires `room_boundaries`).  
   - `build_wall_footprints` → `extrude_walls` → `wall_solids` (required for `cut_openings`).  
   - `cut_openings` (requires `wall_solids` and `door_positions`).  
   - Final assembly via `publish` depends on all components: `floor_slabs`, `walls_with_openings`, and `assembled_plan`.  

2. **Calibration Prerequisites:**  
   - `calibrate_east_sheet` and `calibrate_west_sheet` (not explicitly used in this trajectory) are inferred as prerequisites for `stitch_sheets` (not called here), but their absence does not invalidate the workflow since `assembled_plan` is already in starting_stock.  

**Unresolved Cases:**  
- **Alternative Path:** Could `cut_openings` be performed before `extrude_walls`? The evidence rules this out, as `wall_solids` is a prerequisite for `cut_openings` (observed in step 5).  
- **Untested Possibility:** If `split_intersections` or `weld_endpoints` were required, their absence might delay wall network completion, but the trajectory assumes `wall_network` is already available in starting_stock.  

**Observations:**  
- Trajectory **R09** confirms the workflow succeeds by sequentially generating required outputs without conflicts.  
- The `publish` tool is valid only when all artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are present, as enforced by the final step.  

**Applicability:** This skill applies to instances where starting_stock includes `assembled_plan`, `door_positions`, and wall/room structural outputs, and where the target deliverable requires integrated floor slabs, walls with openings, and calibrated plans.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill:  
**"To produce `walls_with_openings`, resolve door positions (`resolve_door_positions`), extrude walls (`extrude_walls`), and cut openings (`cut_openings`) in that sequence."**  

### Observations & Applicability:  
- **Established via trajectory R14 (FP09):**  
  - `resolve_door_positions` (step 3) provided `door_positions`, a prerequisite for `cut_openings`.  
  - `extrude_walls` (step 6) generated `wall_solids`, which were then modified by `cut_openings` (step 7) to produce `walls_with_openings`.  
  - The order of these steps is critical: door positions must be resolved before extruding walls (to align openings with the wall geometry), and walls must be extruded before cutting openings.  

- **Untested Possibilities:**  
  - Alternative workflows (e.g., resolving door positions after cutting openings) may exist but are not validated here.  
  - The role of `split_intersections` or `weld_endpoints` in this specific task remains unexplored.  

- **Evidence Rules Out:**  
  - Repeating `cut_openings` after `walls_with_openings` is invalid (single-use constraint).  
  - Missing inputs (e.g., `door_positions` before `cut_openings`) would void the process.  

### Notes:  
This skill is provisional and applies to cases where `walls_with_openings` is the target, but it does not preclude other valid sequences in different contexts.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
1. **Floor and Wall Construction Sequence:**  
   - `build_floor_slabs` must precede `build_wall_footprints` and `extrude_walls` to ensure floor slabs are available for subsequent wall operations.  
   - `extrude_walls` (generating `wall_solids`) must occur before `resolve_door_positions` and `cut_openings` to provide the necessary wall geometry for door placement and openings.  

2. **Door Integration Requirement:**  
   - `resolve_door_positions` (producing `door_positions`) is a prerequisite for `cut_openings` (producing `walls_with_openings`), as door positions define where openings are created.  

3. **Final Publication Dependency:**  
   - `publish` requires all intermediate outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, and `assembled_plan`) to be present in the inventory.  

**Applicability:**  
This sequence is valid for work orders with starting_stock including `assembled_plan`, `east_metric`, `room_boundaries`, `split_axes`, `wall_axes`, `wall_network`, and `west_metric`. It assumes the target deliverable (`complete_model`) requires fully constructed floors, walls with openings, and calibrated fragments.  

**Unresolved Cases:**  
- **Alternative Order of Wall Operations:**  
  - Could `split_intersections` or `weld_endpoints` be applied earlier to modify wall networks before extrusion? The trajectory does not test this, so it remains unverified.  
- **Exclusion of Wall Footprints:**  
  - The trajectory skips `build_wall_footprints` in favor of `wall_network` and `wall_axes`. Whether `wall_footprints` is redundant or optional depends on untested configurations.  

**Evidence-Based Exclusions:**  
- **No Reuse of Completed Tools:**  
  - Tools like `build_floor_slabs` and `extrude_walls` are single-use. Repeating them (e.g., rebuilding floors after walls) would void the candidate, as observed in the trajectory’s success.  
- **Calibration Independence:**  
  - `calibrate_east_sheet` and `calibrate_west_sheet` are not used in this workflow, indicating they are irrelevant for this instance’s target deliverable.  

**Caveats:**  
This skill applies to the specific instance (FP09, trajectory R18) and does not generalize to all scenarios. For example, workflows requiring `calibrate_mosaic` or `stitch_sheets` would differ.
</trajectory_skill>

<trajectory_skill id="R19">


### Skill: Completing the Floor-Plan Model  
**Supported Rule:** To deliver a complete model (`complete_model`), the workflow requires **extruding walls into solids** (`extrude_walls → wall_solids`), **cutting openings** (`cut_openings → walls_with_openings`), and **building floor slabs** (`build_floor_slabs → floor_slabs`) after assembling the plan and splitting axes. These steps are necessary to satisfy the target deliverable.  

**Observations:**  
- Trajectory `R19` failed at `publish` because the inventory lacked `wall_solids`, `walls_with_openings`, and `floor_slabs`.  
- The trajectory included `assembled_plan` and `split_axes` but omitted critical steps for walls and floors.  
- The `calibrate_mosaic` tool was unused, suggesting the assembled plan alone is insufficient for calibration.  

**Unresolved Cases:**  
- **Alternative Explanation:** The absence of `door_positions` (required for `cut_openings`) might imply unresolved door scheduling, but the trajectory did not attempt `resolve_door_positions`. This could be a missing step or an untested possibility.  
- **Rule Applicability:** The failure rules out skipping `extrude_walls` and `build_floor_slabs` for the target deliverable. However, the exact interplay between `split_axes`, `wall_network`, and `wall_solids` remains untested.  

**Applicability:** This skill applies when the inventory includes `assembled_plan` and `split_axes` but lacks wall solids, openings, or floors. It does not establish an "always" rule, as other workflows might differ.
</trajectory_skill>