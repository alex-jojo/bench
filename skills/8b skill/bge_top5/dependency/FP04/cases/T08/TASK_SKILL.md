<trajectory_skill id="R03">


### Provisional Skill: Room Floor Slab Construction Workflow  
**Supported Rules:**  
1. **Sequential Dependency:** To produce `floor_slabs`, the following steps must be executed in order:  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`.  
   - This sequence ensures wall networks are formed, rooms are identified, and slabs are built based on room boundaries.  

2. **Prerequisite Inventory:** The starting stock must include `assembled_plan`, `metric_mosaic`, and `source_sheets` to enable calibration and room tracing.  

**Applicability:**  
Valid when the target deliverable is `floor_slabs` and the initial inventory contains `assembled_plan`, `metric_mosaic`, and `source_sheets`.  

**Unresolved Cases:**  
- **Alternative Room Boundary Methods:** While `trace_rooms` is used here, other tools (e.g., `extract_wall_axes` with custom logic) could theoretically identify rooms. However, this trajectory confirms `trace_rooms` is sufficient for the recorded conditions.  
- **Early Calibration:** The absence of `calibrate_east_sheet`/`calibrate_west_sheet` suggests the `metric_mosaic` in starting stock already provides sufficient alignment, eliminating the need for fragment calibration.  

**Cited Evidence:**  
- Trajectory `R03` (FP04) successfully builds `floor_slabs` via the above sequence without failures.  
- Observations confirm `room_boundaries` are generated before `build_floor_slabs`, validating the dependency.  

**Note:** This skill does not establish an "always" rule; deviations (e.g., missing `room_boundaries`) would invalidate the workflow.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: Floor Slab Construction Dependency  
**Supported Rule**: The `build_floor_slabs` tool is required to produce the `floor_slabs` output, which is a mandatory deliverable. This step must occur after `extrude_walls` to generate `wall_solids`, as the trajectory demonstrates that `wall_solids` alone is insufficient for publication.  

**Applicability**: This rule applies when `wall_solids` exists in the inventory but `floor_slabs` is missing, as observed in trajectory R07. The failure to invoke `build_floor_slabs` directly caused the publication rejection.  

**Unresolved Case**: The trajectory does not test whether `build_floor_slabs` can be applied independently of `extrude_walls` (e.g., if `wall_solids` are pre-existing). However, the evidence rules out the possibility that `floor_slabs` could be generated without `wall_solids` in this instance.  

**Alternative Explanation**: The absence of `floor_slabs` might also stem from insufficient resources (e.g., work units) or a missing prerequisite (e.g., `room_boundaries`), but the trajectory’s inventory includes `assembled_plan` and `metric_mosaic`, which are unrelated to floor slab construction. Thus, the most direct cause is the unexecuted `build_floor_slabs` step.  

**Citation**: Trajectory R07’s publication rejection confirms that `floor_slabs` were not in the inventory at submission, despite `wall_solids` being present. This establishes the necessity of `build_floor_slabs` for task completion.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill:  
**"To generate `floor_slabs`, first weld wall endpoints into a network (`weld_endpoints`), then trace room boundaries (`trace_rooms`), and finally build the slabs using the derived room data."**  

### Observations & Applicability:  
1. **Supported by R11**: The trajectory confirms that `weld_endpoints` → `trace_rooms` → `build_floor_slabs` is a valid sequence. The starting_stock included `wall_axes` and `split_axes`, which were used to produce `wall_network` (via `weld_endpoints`), then `room_boundaries` (via `trace_rooms`), enabling `build_floor_slabs` to complete successfully.  
2. **Rules Out Alternatives**: The absence of `room_boundaries` in starting_stock and its production via `trace_rooms` rules out skipping this step. Similarly, `wall_network` (from `weld_endpoints`) is a prerequisite for `trace_rooms` to function.  
3. **Unresolved Cases**:  
   - If `room_boundaries` or `wall_network` were already present in starting_stock, this sequence might be shortened.  
   - The dependency on `metric_mosaic` (from starting_stock) for calibration is untested here but implied by the workflow.  

### Cautions:  
- This sequence assumes the presence of `assembled_plan` and `split_axes` for `weld_endpoints`.  
- The order of `weld_endpoints` before `trace_rooms` is critical; reversing them would fail due to missing inputs.  
- The skill does not account for cases where `floor_slabs` might require additional steps (e.g., calibrating fragments via `calibrate_east_sheet`).  

**Trajectory ID**: R11 (FP04) confirms the validity of this workflow under the recorded conditions.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Wall Foundation First:** `build_wall_footprints` → `extrude_walls` → `cut_openings` must precede floor slab construction and door positioning.  
   - Observations from trajectory **R12** confirm that wall solids (`wall_solids`) are generated before resolving door positions (`door_positions`) and cutting openings (`walls_with_openings`). This establishes a dependency chain where wall geometry must be finalized before openings are applied.  
   - *Untested possibility:* Could `resolve_door_positions` be performed before `extrude_walls`? The evidence rules this out, as `cut_openings` requires `wall_solids` as input.  

2. **Room Boundaries and Floor Slabs:** `trace_rooms` → `build_floor_slabs` must occur after wall extrusion.  
   - Trajectory **R12** shows `room_boundaries` are produced after `wall_solids`, ensuring room identification aligns with wall geometry. This sequence is critical for accurate floor slab placement.  
   - *Alternative explanation:* Could `build_floor_slabs` be skipped if rooms are not required? The deliverable explicitly demands "room floors," so this step is mandatory.  

3. **Door Openings as Final Step:** `cut_openings` must precede `publish`.  
   - Trajectory **R12** completes `cut_openings` (step 6) before `publish` (step 7), confirming door openings are integral to the final model.  
   - *Untested possibility:* Could door openings be omitted? The work order’s target explicitly requires "all scheduled door openings," so this is ruled out.  

**Unresolved Cases:**  
- The role of `split_intersections` or `stitch_sheets` is untested, as they are not used in trajectory **R12**. Their absence does not invalidate the current skill but leaves room for alternative workflows.  
- The necessity of `calibrate_east_sheet`/`calibrate_west_sheet` is unclear, as the starting stock includes `metric_mosaic`—suggesting calibration may be redundant in this instance.  

**Note:** This skill is provisional and applies to the observed conditions in trajectory **R12**. A single example cannot generalize to all cases, and alternative paths may exist depending on starting stock or deliverable requirements.
</trajectory_skill>

<trajectory_skill id="R15">


### Skill:  
**Provisional Rule:** After identifying room boundaries (`trace_rooms`), the next required step is to build floor slabs (`build_floor_slabs`) to produce the deliverable `floor_slabs`.  

### Observations:  
- The trajectory failed at `publish` because `floor_slabs` was missing from the inventory.  
- `trace_rooms` was executed (producing `room_boundaries`), but `build_floor_slabs` was never called.  
- The starting stock did not include `floor_slabs`, and no prior steps in the trajectory generated it.  
- The required output `floor_slabs` depends on `room_boundaries` (from `trace_rooms`) and likely requires wall solids (`wall_solids`), which were produced via `extrude_walls`.  

### Untested Possibility:  
- Could `build_floor_slabs` be executed before `trace_rooms`? The evidence does not rule this out, but the observed failure suggests that `trace_rooms` must precede it (as `room_boundaries` is a dependency for floor slab placement).  

### Resolved Case:  
- The sequence `trace_rooms → build_floor_slabs` is necessary to satisfy the deliverable `floor_slabs`.  
- The failure in trajectory R15 confirms that omitting `build_floor_slabs` leads to a rejected publication.  

### Alternative Explanation:  
- If `floor_slabs` could be generated from `wall_solids` alone (without `room_boundaries`), the sequence might differ. However, the observed failure rules out this possibility in this instance.  

**Citation:** Trajectory R15 (step 4: `publish` rejection due to missing `floor_slabs`).
</trajectory_skill>