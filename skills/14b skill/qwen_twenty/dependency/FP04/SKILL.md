<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rules:**
- To resolve door positions in model coordinates (`door_positions`), the following sequence is effective:
  1. **Calibrate the assembled drawing** (`calibrate_mosaic`) to align the plan.
  2. **Extract wall axes** (`extract_wall_axes`) to identify structural lines.
  3. **Split axes at intersections** (`split_intersections`) to refine geometry.
  4. **Weld endpoints into a wall network** (`weld_endpoints`) to form continuous walls.
  5. **Trace enclosed rooms** (`trace_rooms`) to define boundaries.
  6. **Resolve door positions** (`resolve_door_positions`) using the processed data.

**Applicability:**
- This workflow was successful in **trajectory R01** for target `door_positions`, leveraging dependencies on `assembled_plan` (from starting stock) and intermediate outputs like `wall_network` and `room_boundaries`.

**Unresolved Cases:**
- **Untested possibilities**: Could `calibrate_east_sheet`/`calibrate_west_sheet` replace `calibrate_mosaic` if fragments were unaligned? Not ruled out here.
- **Evidence rules out**: Direct use of `source_sheets` without calibration (`calibrate_mosaic`) or welding (`weld_endpoints`) to resolve door positions, as these steps were critical in this case.

**Caveat:**  
A single trajectory cannot confirm this is the *only* valid sequence. Alternative paths (e.g., reordering `split_intersections` and `weld_endpoints`) remain plausible but untested.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: **Cut Openings After Door Positioning for Wall Completion**

**Supported Rules**  
- To deliver `walls_with_openings`, the `cut_openings` tool **must be executed after** `resolve_door_positions` (which produces `door_positions`).  
- The trajectory shows that `resolve_door_positions` was completed (observed in `available_outputs` at step 7), but `cut_openings` was never invoked, leaving `walls_with_openings` absent. This directly caused the `publish` failure (observed in step 8).  

**Applicability**  
- This rule applies when the target deliverable requires `walls_with_openings`, as in this work order. The `cut_openings` step depends on prior completion of wall solids (`wall_solids`, produced by `extrude_walls`) and door positioning (`door_positions`).  

**Unresolved Cases**  
- The evidence does not confirm whether `cut_openings` would succeed if executed here, as this trajectory was not tested with it. Alternative explanations (e.g., missing dependencies like `wall_solids`) are ruled out by the inventory observed at step 7, which includes `wall_solids`.  

**Cited Trajectory**  
- **ID**: R02  
- **Observation**: `publish` failed due to missing `walls_with_openings` despite all prior steps.  
- **Key Missing Action**: `cut_openings` was not executed, even though its input (`door_positions`) was available.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Room Floor Slab Generation

**Supported Rule:**  
To generate floor slabs for enclosed rooms (`floor_slabs`), the following sequence is required:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to resolve crossings.  
3. **Weld endpoints** (`weld_endpoints`) to form a connected wall network (`wall_network`).  
4. **Trace rooms** (`trace_rooms`) to identify room boundaries (`room_boundaries`).  
5. **Build floor slabs** (`build_floor_slabs`) using the traced boundaries.  

**Applicability:**  
This sequence is valid when the starting inventory includes `assembled_plan` (from stitched fragments) and `metric_mosaic` (calibrated drawing). The steps assume wall geometry is already resolved (via prior operations like `stitch_sheets`, `calibrate_east_sheet`, `calibrate_west_sheet`).  

**Observations from Trajectory R03:**  
- `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` successfully produced `floor_slabs` (confirmed in `available_outputs` after Step 5).  
- `trace_rooms` depends on a complete wall network (`wall_network`), which requires prior processing of axes and intersections.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Could `floor_slabs` be generated directly from `room_boundaries` without prior wall network processing? (Not confirmed; this trajectory assumes wall geometry is prerequisite.)  
- **Ruled Out:** No need for `build_wall_footprints` or `extrude_walls` in this task (as `wall_network` suffices for slab generation).  

**Reservations:**  
A single trajectory cannot confirm that wall network processing is *always* required. Alternative paths (e.g., using `metric_mosaic` directly) remain untested.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Build Floor Slabs Before Final Publication

**Supported Rules:**  
- **Necessity of `floor_slabs` for `complete_model`:** The trajectory shows that even with `walls_with_openings` and other components, the `publish` action failed. This implies that `floor_slabs` (produced by `build_floor_slabs`) are required for the `complete_model` deliverable.  
- **Order Dependency:** The `build_floor_slabs` operation was not executed in trajectory R04, suggesting it must occur before `publish` to satisfy the target.  

**Applicability:**  
- If `floor_slabs` are absent from the inventory, `publish` will fail.  
- Reuse existing outputs (e.g., `wall_solids`, `walls_with_openings`) but ensure `floor_slabs` are explicitly built.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `floor_slabs` be inferred from `room_boundaries` or `wall_footprints` without explicit processing? (Not confirmed by this trajectory.)  
- **Alternative Explanation:** The failure might stem from missing calibration steps (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`), but these were not in the starting_stock and were not executed.  

**Observations from R04:**  
- `floor_slabs` were never produced, yet `publish` was attempted.  
- The `complete_model` target likely requires both `floor_slabs` and `walls_with_openings` (which were present).  

**Actionable Insight:**  
Always execute `build_floor_slabs` before `publish` if `floor_slabs` are not in the starting_stock.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: **Cutting Scheduled Openings in Wall Solids**

**Supported Rule:**  
If the required deliverable is `walls_with_openings` and `wall_solids` are already present in the inventory (as in trajectory R05), then:  
1. **Resolve door positions** (`resolve_door_positions`) to define opening locations.  
2. **Cut openings** (`cut_openings`) using the resolved positions to produce `walls_with_openings`.  

**Applicability:**  
- Observed in trajectory R05, where `wall_solids` were in starting_stock, and `resolve_door_positions` → `cut_openings` sufficed to meet the target.  
- Assumes `wall_solids` are pre-existing (e.g., via prior `extrude_walls` or starting_stock).  

**Unresolved Cases:**  
- **Untested:** Whether `cut_openings` can bypass `resolve_door_positions` if openings are pre-defined in `wall_solids` (e.g., via `build_wall_footprints`).  
- **Evidence Rules Out:** No need to rerun `extrude_walls` or `build_wall_footprints` if `wall_solids` are already confirmed.  

**Alternative Explanations:**  
- `trace_rooms` (step 1 in R05) may have been redundant for this task, but it did not interfere with success.  
- The `door_positions` output might be implicitly derived from `wall_network` or `split_axes` in other scenarios.  

**Caveat:**  
A single trajectory cannot confirm that `resolve_door_positions` is *always* required for `walls_with_openings`. Alternative workflows (e.g., pre-defined openings in `wall_solids`) remain plausible.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Resolve Door Positions After Wall Network Construction

**Supported Rules:**
- The `resolve_door_positions` tool is required to generate the `door_positions` output, which is necessary for publication. This was not executed in trajectory R06, leading to publication rejection despite completing wall-related operations.

**Applicability:**
- When the target deliverable requires `door_positions`, ensure `resolve_door_positions` is called **after** constructing the `wall_network` (via `weld_endpoints`) and having `assembled_plan`/`wall_axes` available. These prerequisites were met in R06 but failed to trigger the critical `resolve_door_positions` step.

**Unresolved Cases:**
- **Untested possibility:** Does `resolve_door_positions` require additional inputs (e.g., `wall_solids` or `room_boundaries`) not present in R06’s starting stock?  
- **Evidence rules out:** The failure in R06 confirms that `build_wall_footprints` and `weld_endpoints` alone are insufficient to satisfy the `door_positions` dependency.  

**Cited Trajectory:**  
- R06: `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `publish` (rejected). Missing `resolve_door_positions` step.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Trace Rooms Before Building Floor Slabs**

**Supported Rule:**  
To generate `floor_slabs`, the system must first execute `trace_rooms` to obtain `room_boundaries`. This is inferred from the failure to publish in trajectory **R07**, where `floor_slabs` were never produced despite completing wall-related operations (`wall_solids`). The absence of `room_boundaries` in the starting stock and the lack of a `trace_rooms` call indicate that room boundary data is a prerequisite for floor slab generation.

**Applicability:**  
This rule applies when the deliverable requires `floor_slabs` and the starting inventory lacks `room_boundaries`. The trajectory confirms that `trace_rooms` is a missing dependency in this case, as the system proceeded to `build_wall_footprints` and `extrude_walls` without first identifying room boundaries.

**Unresolved Cases:**  
- **Untested Possibility:** Could `floor_slabs` be generated directly from `wall_network` or `wall_solids` without `room_boundaries`? The evidence does not rule this out, but the failure in R07 suggests it is not sufficient.  
- **Evidence-Ruled-Out Possibility:** The trajectory explicitly shows that `publish` failed due to missing `floor_slabs`, confirming that `trace_rooms` (and thus `room_boundaries`) is required for this task.  

**Cited Trajectory:**  
- **R07** (Outcome: `task_success = false`). Observations: `floor_slabs` absent; `room_boundaries` never produced.  

**Alternative Explanations Preserved:**  
Other dependencies (e.g., calibration steps or sheet registration) might also influence `floor_slabs`, but the trajectory does not provide evidence to confirm or refute these.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: **Extrude Walls Before Resolving Door Positions**

**Supported Rules:**  
- To produce `walls_with_openings`, **`extrude_walls` must precede `resolve_door_positions`**.  
  - *Evidence:* Trajectory R08 failed at step 6 when `resolve_door_positions` was called without prior `wall_solids` (produced by `extrude_walls`). The attempt voided the candidate, confirming that `resolve_door_positions` depends on wall geometry derived from `extrude_walls`.  
- **`stitch_sheets` → `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints`** is a valid sequence to prepare wall networks, but **`extrude_walls` is required before resolving door positions**.  

**Applicability:**  
- This rule applies when the deliverable requires `walls_with_openings`, which depends on both `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
- The failure in R08 demonstrates that `resolve_door_positions` cannot be executed without first generating `wall_solids`.  

**Unresolved Cases:**  
- Alternative paths (e.g., using `build_wall_footprints` instead of `extrude_walls`) are untested in this instance.  
- Whether `build_wall_footprints` could substitute for `extrude_walls` in this workflow remains unknown.  

**Observations from R08:**  
- `resolve_door_positions` failed when invoked after `weld_endpoints` but before `extrude_walls`.  
- The inventory at step 6 lacked `wall_solids`, which is necessary for positioning doors in model coordinates.  

**Conclusion:**  
To avoid candidate voiding, **`extrude_walls` must be executed before `resolve_door_positions`** when preparing `walls_with_openings`.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: **Generate Wall Solids and Cut Openings for Complete Model**

**Supported Rules:**  
- To deliver the `complete_model` (room floors and walls with door openings), **`walls_with_openings`** must be present in the inventory.  
- The trajectory shows that **`resolve_door_positions`** (producing `door_positions`) was completed, but **`cut_openings`** (requiring `wall_solids` as input) was never executed.  
- The failed `publish` attempt confirms that **`walls_with_openings`** was missing, despite `door_positions` being available.  

**Applicability:**  
- **Required Sequence:**  
  1. **`extrude_walls`** (to generate `wall_solids` from `wall_network`).  
  2. **`cut_openings`** (to produce `walls_with_openings` using `wall_solids` and `door_positions`).  
- These steps are **untested** in this trajectory but are **logically required** to fulfill the deliverable.  

**Unresolved Cases:**  
- The trajectory does not confirm whether `extrude_walls` or `cut_openings` would succeed if executed.  
- Alternative explanations (e.g., pre-existing `wall_solids` from unused steps) are **not ruled out** but **unsupported** by the observed inventory.  

**Observations from Trajectory R09:**  
- **Established:** `door_positions` alone is insufficient for submission.  
- **Ruled Out:** `publish` succeeds without `walls_with_openings`.  
- **Untested:** Whether `extrude_walls` → `cut_openings` would generate the required `walls_with_openings`.  

**Actionable Insight:** Future tasks must prioritize **`extrude_walls`** and **`cut_openings`** after `resolve_door_positions` to meet the deliverable requirements.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Assembly Sequence

**Supported Rules**  
The trajectory establishes that to deliver a complete floor-plan model with rooms, walls, and door openings:  
1. **Wall network construction** (`weld_endpoints`) must precede wall footprint creation (`build_wall_footprints`).  
2. **Wall extrusion** (`extrude_walls`) requires prior wall footprints and produces `wall_solids`, which are necessary for subsequent operations like `trace_rooms` and `cut_openings`.  
3. **Room boundary identification** (`trace_rooms`) and **floor slab generation** (`build_floor_slabs`) can occur in parallel after wall solids are defined.  
4. **Door positioning** (`resolve_door_positions`) and **opening cuts** (`cut_openings`) depend on `wall_solids` and must precede final publication.  

**Applicability**  
These steps align with the starting inventory (`assembled_plan`, `split_axes`, `wall_axes`) and the required output (`complete_model`). The sequence avoids voiding candidates by reusing existing outputs (e.g., `assembled_plan`, `metric_mosaic`) and respects single-use processing constraints.  

**Unresolved Cases**  
- **Alternative orderings**: The evidence does not rule out reordering `trace_rooms` and `build_floor_slabs` if dependencies are satisfied.  
- **Untested possibilities**: Whether `split_intersections` or `calibrate_*` tools could be integrated earlier for metric alignment.  

**Observations**  
- Trajectory R10 succeeded by completing all required outputs (`walls_with_openings`, `floor_slabs`, `room_boundaries`) before publishing.  
- Repeating prior steps (e.g., `weld_endpoints`) would void the candidate, as confirmed by the irreversible failure check in observations.  

**Caveat**  
This sequence is provisional and specific to the provided starting_stock. A single trajectory cannot confirm universal rules (e.g., `weld_endpoints` may not be required if `wall_footprints` are pre-supplied).
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Room Floor Slab Generation

**Supported Rule:**  
To deliver floor slabs for enclosed rooms, first generate a wall network via `weld_endpoints` (requires `wall_axes` or `split_axes`), then identify room boundaries with `trace_rooms`, and finally execute `build_floor_slabs`. This sequence ensures room boundaries are derived from a connected wall structure.

**Applicability:**  
- **Confirmed Precondition:** `wall_axes`/`split_axes` must exist in starting_stock (as in R11).  
- **Required Steps:**  
  1. `weld_endpoints` (joins wall endpoints into a network).  
  2. `trace_rooms` (identifies room boundaries from the network).  
  3. `build_floor_slabs` (uses room boundaries to generate slabs).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `extrude_walls` → `cut_openings` → `trace_rooms` achieve the same outcome? (Not ruled out by R11.)  
- **Alternative Paths:** Does `stitch_sheets` → `calibrate_mosaic` affect `trace_rooms` input requirements? (No evidence in R11.)  

**Observations from R11:**  
- Starting stock included `wall_axes`, enabling `weld_endpoints`.  
- `trace_rooms` depended on `wall_network` (produced by `weld_endpoints`).  
- `build_floor_slabs` required `room_boundaries` (produced by `trace_rooms`).  

**Limitations:**  
This trajectory does not confirm whether `split_axes` alone (without `weld_endpoints`) could suffice for `trace_rooms`. Other instances may require different preprocessing.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Floor-Plan Assembly Workflow

**Supported Rules:**  
- **Sequential Dependency:** `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish`  
  *Observations (R12):* Each step in this sequence was executed in order, with outputs (`wall_footprints`, `wall_solids`, `room_boundaries`, etc.) incrementally added to the inventory. The workflow succeeded only after all intermediate artifacts were confirmed.  

- **Reuse of Starting Stock:** Pre-existing `assembled_plan`, `split_axes`, and `wall_network` were reused without reprocessing.  
  *Observations (R12):* Starting stock included these items, and no tools were repeated, adhering to the "single-use" constraint.  

- **Submission Condition:** `publish` requires `floor_slabs` and `walls_with_openings` in inventory.  
  *Observations (R12):* Final `publish` succeeded after `build_floor_slabs` and `cut_openings` completed, confirming these as required deliverables.  

**Applicability:**  
- This sequence applies to floor-plan models requiring room boundaries, slabs, and openings.  
- Independent steps (e.g., `calibrate_east_sheet`, `stitch_sheets`) may be reordered if not part of the core workflow.  

**Unresolved Cases:**  
- *Untested Possibility:* Could `trace_rooms` be deferred until after `cut_openings`? (Evidence does not rule this out.)  
- *Evidence-Ruled Out:* Repeating `extrude_walls` or `build_wall_footprints` would void the candidate (per R12’s irreversible failure policy).  

**Alternative Explanations:**  
- The order of `resolve_door_positions` and `cut_openings` might vary if door data is precomputed.  
- `metric_mosaic` and `split_axes` were unused in R12 but may be required for other deliverables.  

**Cited Trajectory:** R12 (task_success: true).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Resolve Door Positions Before Submission

**Supported Rule**:  
To deliver door positions in model coordinates, the `resolve_door_positions` tool must be executed to generate the `door_positions` output. This step is required for submission via `publish`, as the terminal outcome shows that attempting to publish without `door_positions` results in rejection.

**Applicability**:  
- **Observed Conditions**: In trajectory R13, the `publish` action failed because `door_positions` was not in the confirmed inventory. The available outputs after step 4 included `room_boundaries` but not `door_positions`, indicating that `resolve_door_positions` was never invoked.  
- **Required Input**: The `resolve_door_positions` tool likely depends on prior wall-related outputs (e.g., `wall_solids` or `wall_network`), which were produced in steps 3 and 1, respectively.  

**Untested Possibility vs. Ruled-Out Cases**:  
- **Ruled Out**: The evidence confirms that `door_positions` cannot be generated without explicitly calling `resolve_door_positions`. Other tools (e.g., `trace_rooms`, `extrude_walls`) do not produce this output.  
- **Untested**: The exact timing of `resolve_door_positions` relative to other steps (e.g., whether it should precede or follow `trace_rooms`) remains unresolved.  

**Action Plan**:  
1. Use `resolve_door_positions` after ensuring dependencies like `wall_solids` or `wall_network` are available.  
2. Confirm `door_positions` is in the inventory before invoking `publish`.  

**Cited Trajectory**: R13 (failed submission due to missing `door_positions`).
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Wall Opening Preparation Workflow

**Supported Rules:**  
- To deliver `walls_with_openings`, **`cut_openings`** must be preceded by:  
  1. **`extrude_walls`** (to generate `wall_solids`)  
  2. **`resolve_door_positions`** (to locate openings in model coordinates)  
- **`trace_rooms`** is optional but may aid in contextualizing wall boundaries before resolving door positions.  
- **`publish`** is valid only when `walls_with_openings` is confirmed in inventory.  

**Applicability:**  
This sequence applies when starting_stock includes `wall_footprints` and `wall_network` (as in R14). The required output `walls_with_openings` depends on `wall_solids` (from `extrude_walls`), which is not present in starting_stock.  

**Unresolved Cases:**  
- Untested: Whether `trace_rooms` or `build_wall_footprints` could be omitted if `wall_network` suffices for `extrude_walls`.  
- Ruled out: Calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`) are unnecessary here, as `metric_mosaic` is already in starting_stock.  

**Trajectory Evidence:**  
- R14 successfully used `extrude_walls` → `resolve_door_positions` → `cut_openings` to achieve `walls_with_openings` (steps 1–4).  
- Inspection of available_outputs confirmed prerequisites for each step (e.g., `wall_solids` enabled `resolve_door_positions`).  

**Alternative Explanations:**  
Other workflows (e.g., using `build_wall_footprints` instead of `wall_network`) are not ruled out but untested in this instance.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: **Room Floor Slab Construction**

**Supported Rule:**  
To deliver `floor_slabs` for enclosed rooms, **`build_floor_slabs` must be executed after `trace_rooms` produces `room_boundaries`**. This step is required to generate the target output, as evidenced by the failed publication in trajectory **R15**, where `floor_slabs` were absent from the inventory despite completing `trace_rooms` and `resolve_door_positions`.

**Applicability:**  
- **Observations:**  
  - `trace_rooms` (step 2) successfully produced `room_boundaries`, indicating room geometry is defined.  
  - `build_floor_slabs` was never invoked, leaving `floor_slabs` ungenerated.  
  - The failed `publish` (step 4) confirms that `floor_slabs` are required for acceptance.  

- **Untested Possibility:**  
  Could `floor_slabs` be derived from `wall_footprints` or `wall_network` without explicit `build_floor_slabs`? The evidence does not rule this out, but the instance rules require explicit tool use for output generation.  

- **Evidence-Ruled-Out Cases:**  
  - `extrude_walls` (step 1) and `resolve_door_positions` (step 3) do not contribute to `floor_slabs`.  
  - `metric_mosaic` and `assembled_plan` are irrelevant to floor slab construction in this context.  

**Action Plan for Future Tasks:**  
1. After `trace_rooms` confirms `room_boundaries`, invoke `build_floor_slabs` to generate `floor_slabs`.  
2. Verify `floor_slabs` is in the inventory before using `publish`.  

**Unresolved Cases:**  
- Whether `build_floor_slabs` requires additional inputs (e.g., `wall_footprints`) not present in the starting_stock.  
- If `room_boundaries` alone suffices for `build_floor_slabs` or if further processing (e.g., `weld_endpoints`) is needed.  

**Cited Trajectory:** R15 (publication rejected due to missing `floor_slabs`).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Construct Floor Slabs and Cut Wall Openings for Complete Model**

**Supported Rules:**  
- When the required deliverable is a `complete_model` (rooms with floors and walls including door openings), **`build_floor_slabs`** and **`cut_openings`** are necessary steps.  
- **`build_floor_slabs`** must be executed if `floor_slabs` is not in the starting_stock (observed in trajectory R16, step 1).  
- **`cut_openings`** requires prior completion of **`resolve_door_positions`** (trajectory R16, steps 4 → 5).  

**Applicability:**  
- This sequence applies when `wall_solids` (from **`extrude_walls`**) and `door_positions` (from **`resolve_door_positions`**) are already available in the inventory.  
- The starting_stock in R16 included `wall_network` and `split_axes`, implying earlier steps (e.g., **`weld_endpoints`**, **`split_intersections`**) were already completed.  

**Unresolved Cases:**  
- **Untested possibility:** Could **`build_wall_footprints`** be skipped if `wall_footprints` already exist in starting_stock? (Not ruled out here; R16 executed it explicitly.)  
- **Evidence rules out:** Repeating **`build_floor_slabs`** after it is completed (trajectory R16 voids the candidate on repeat attempts).  

**Alternative Explanations:**  
- If `walls_with_openings` is already present in starting_stock, **`cut_openings`** might be skipped. However, R16’s success confirms the full sequence is valid.  

**Cited Trajectory:** R16 (steps 1–6).
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Wall Opening Preparation Workflow

**Supported Rules:**  
- To produce `walls_with_openings`, the `cut_openings` tool must be executed **after** both `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) are available.  
- `resolve_door_positions` is required to locate openings in model coordinates before cutting them into wall solids.  

**Applicability:**  
- This workflow applies when the deliverable requires walls with scheduled openings (e.g., `walls_with_openings`).  
- The trajectory **R17** confirms that skipping `resolve_door_positions` and `cut_openings` prevents submission, as `walls_with_openings` was absent from the inventory during `publish`.  

**Unresolved Cases:**  
- The evidence does not confirm whether `resolve_door_positions` depends on prior operations (e.g., `wall_network` or `room_boundaries`).  
- Alternative methods for deriving `door_positions` (e.g., from `assembled_plan` directly) remain untested.  

**Observations from R17:**  
- `extrude_walls` → `wall_solids` was completed, but `resolve_door_positions` was never invoked, leaving `door_positions` unavailable.  
- `cut_openings` was not executed, so `walls_with_openings` was never generated.  
- The attempt to `publish` failed because the required output was missing, despite completing steps like `trace_rooms` and `build_floor_slabs`.  

**Actionable Insight:**  
Always prioritize `resolve_door_positions` → `cut_openings` after `extrude_walls` when openings are required. Reordering steps like `trace_rooms` or `build_floor_slabs` cannot substitute for missing `door_positions`.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Construct Floor Slabs and Cut Wall Openings Post-Room Tracing**

**Observations from Trajectory R18**  
- The `trace_rooms` operation generated `room_boundaries`, but the `publish` step failed because required outputs (`floor_slabs`, `walls_with_openings`) were absent.  
- The trajectory included `extrude_walls` (producing `wall_solids`) but omitted `cut_openings` (required for `walls_with_openings`) and `build_floor_slabs` (required for `floor_slabs`).  

**Supported Rules**  
1. **Post-trace_rooms Requirements**: To satisfy the `complete_model` target, `build_floor_slabs` and `cut_openings` must be executed after `trace_rooms` to ensure all deliverables (floors, walls with openings) are present.  
2. **Dependency Chain**: `cut_openings` requires `wall_solids` (produced by `extrude_walls`), which was completed in the trajectory.  

**Untested Possibilities**  
- Whether `build_floor_slabs` depends on `room_boundaries` (not ruled out; trajectory did not test this).  
- Whether `cut_openings` could be executed earlier (e.g., before `extrude_walls`)—evidence does not confirm or refute this.  

**Unresolved Cases**  
- The failure to publish might also involve missing calibration steps (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`), but these were present in `starting_stock` as `metric_mosaic`.  

**Applicability**  
This skill applies to instances requiring `complete_model` with room floors and wall openings, assuming `wall_solids` and `room_boundaries` are already confirmed.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Wall Model Assembly for Scheduled Openings  
**Instance:** FP04 (Trajectory R19)  

**Supported Rules:**  
- To deliver `walls_with_openings`, the sequence **`build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`** is sufficient when starting stock includes `assembled_plan`, `wall_axes`, `wall_network`, and `split_axes`.  
- Preprocessing steps like `stitch_sheets` or `calibrate_*` are unnecessary here, as `assembled_plan` and `metric_mosaic` are already present in starting_stock.  

**Applicability:**  
- This applies when the required output is `walls_with_openings` and the starting inventory includes wall network data (`wall_network`, `split_axes`, etc.).  

**Unresolved Cases:**  
- **Untested:** Whether alternative sequences (e.g., reordering `resolve_door_positions` and `extrude_walls`) or partial reuse of `wall_footprints` from starting_stock would work.  
- **Evidence Rules Out:** The need to recalibrate fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or stitch sheets (`stitch_sheets`) in this specific case, as `assembled_plan` is already available.  

**Observations:**  
- Trajectory R19 successfully used the above sequence with 4 processing calls (excluding inspection).  
- The presence of `wall_network` and `split_axes` in starting_stock bypassed earlier steps like `extract_wall_axes` or `weld_endpoints`.  

**Note:** This rule is provisional and context-dependent. Other instances may require different preprocessing or calibration steps.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Cutting Scheduled Openings in Walls**

**Supported Rule**:  
To produce `walls_with_openings`, the sequence `extrude_walls → resolve_door_positions → cut_openings` is required. This is established by trajectory **R20**, where:  
- `extrude_walls` generated `wall_solids` (necessary input for `cut_openings`).  
- `resolve_door_positions` produced `door_positions` (required for scheduling openings).  
- `cut_openings` combined these to yield `walls_with_openings`, enabling submission.  

**Applicability**:  
This sequence applies when `wall_solids` and `door_positions` are not pre-existing in `starting_stock`. The rule is specific to the need for full-height walls (`wall_solids`) and resolved door coordinates before cutting.  

**Unresolved Cases**:  
- Whether `resolve_door_positions` can be skipped if `door_positions` are inferred from `assembled_plan` or `split_axes` (not tested here).  
- If alternative inputs (e.g., pre-calibrated metrics) could bypass `extrude_walls` (e.g., if `wall_solids` were already in `starting_stock`).  

**Evidence**:  
- Trajectory **R20** confirms the sequence succeeds.  
- Repeating `extrude_walls` or `cut_openings` without proper inputs would void the candidate (per public rules).  

**Alternative Explanations**:  
- `resolve_door_positions` might depend on `metric_mosaic` or `split_axes` (not explicitly tested here).  
- `wall_solids` could theoretically be derived from `wall_network` or `wall_footprints` in other scenarios.
</trajectory_skill>