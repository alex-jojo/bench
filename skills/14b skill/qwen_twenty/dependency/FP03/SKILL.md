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

<trajectory_skill id="R02">


### Provisional Skill: Floor Slab Dependency for Model Completion

**Observations Establish:**  
- The trajectory successfully completed wall construction (via `weld_endpoints`, `extrude_walls`, `cut_openings`) and door positioning but failed publication.  
- The `complete_model` target requires **floor_slabs**, which were never produced in the trajectory. The `build_floor_slabs` tool was unused, and its output (`floor_slabs`) was absent from the final inventory.  

**Evidence Rules Out:**  
- A valid `complete_model` without `floor_slabs` (confirmed by the rejected `publish` step).  

**Untested Possibility:**  
- Whether `build_floor_slabs` is required for `complete_model` (trajectory did not attempt it).  

**Applicability:**  
- If the deliverable requires room floors, `build_floor_slabs` must be executed before `publish`.  

**Unresolved Cases:**  
- Alternative paths to generate `floor_slabs` (e.g., via untested tools or inferred dependencies).  

**Trajectory ID:** R02  
**Key Missing Step:** `build_floor_slabs` (required for `complete_model`).
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Door Position Resolution Workflow

**Observed Dependencies (from trajectory R03):**
- **Calibration prerequisites**: `calibrate_east_sheet` and `calibrate_west_sheet` must complete before `stitch_sheets` to assemble a unified plan (`assembled_plan`).  
- **Wall network pipeline**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` generates `wall_network` and `room_boundaries`, which are required for accurate door positioning.  
- **Door resolution dependency**: `resolve_door_positions` requires `assembled_plan`, `wall_network`, and `room_boundaries` to compute `door_positions`.  

**Evidence-Based Rules:**  
- ✅ `door_positions` can only be generated after `assembled_plan`, `wall_network`, and `room_boundaries` are confirmed in inventory.  
- ❌ Repeating prior operations (e.g., re-running `calibrate_east_sheet`) voids the candidate, as seen in the irreversible failure rule.  

**Unresolved Alternatives:**  
- The trajectory assumes `stitch_sheets` requires both `east_metric` and `west_metric` (from starting_stock). It is unclear if partial calibration (e.g., only `west_metric`) could suffice.  
- The order of wall processing steps (`split_intersections` vs. `weld_endpoints`) may be reorderable if dependencies are met, but this was not tested.  

**Submission Triggers:**  
- `publish` is valid only when `door_positions` is in inventory, alongside all intermediate artifacts.  

**Caveat:**  
A single trajectory cannot confirm universal rules (e.g., "always calibrate both fragments first"). Alternative paths (e.g., skipping `trace_rooms`) remain untested.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Cut Openings in Wall Solids

**Supported Rules:**
- To deliver `walls_with_openings`, the **`cut_openings`** tool must be executed **after** generating `wall_solids` via **`extrude_walls`**.
- **`resolve_door_positions`** (producing `door_positions`) is a prerequisite for `cut_openings`, as seen in trajectory R04 (step 5).
- **`build_floor_slabs`** is not required for `walls_with_openings` (observed in R04 step 4, where it contributed no value to the final deliverable).

**Applicability:**
- This rule applies when the required output is `walls_with_openings` and the inventory includes `wall_solids` and `door_positions`.
- Trajectory R04 failed because `cut_openings` was never executed, despite `door_positions` being available.

**Unresolved Cases:**
- Whether **`extrude_walls`** (required to produce `wall_solids`) is implicitly included in the starting_stock or must be explicitly called. The starting_stock in R04 listed `wall_axes` but not `wall_solids`, suggesting **`extrude_walls`** may need to be invoked.

**Evidence:**
- Trajectory R04 (steps 1–6) confirmed that `split_intersections`, `weld_endpoints`, `trace_rooms`, and `resolve_door_positions` are valid preparatory steps but **did not include `extrude_walls` or `cut_openings`**, leading to publication failure.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Opening Preparation Workflow

**Supported Rule:**  
To deliver `walls_with_openings`, **extrude_walls** must be executed first to generate `wall_solids` from `wall_footprints` (observed in trajectory R05). This is followed by **resolve_door_positions** to locate openings, then **cut_openings** to finalize the output. Submission via **publish** is valid only when `walls_with_openings` is confirmed in inventory.

**Applicability:**  
- **Required dependencies**: `wall_footprints` (starting_stock) → `extrude_walls` → `wall_solids` → `resolve_door_positions` → `cut_openings` → `walls_with_openings`.  
- **Irrelevant steps**: `trace_rooms` and `split_intersections` (not required for this deliverable, though they may be used in other workflows).  

**Unresolved Cases:**  
- **Untested possibility**: Could `wall_network` (from starting_stock) bypass `extrude_walls`? Evidence does not rule this out, but trajectory R05 explicitly used `extrude_walls`, implying it may be mandatory for this task.  
- **Evidence rules out**: Reusing `wall_footprints` directly without `extrude_walls` (as `walls_with_openings` requires 3D solids, not 2D footprints).  

**Trajectory Reference:**  
- R05: `extrude_walls` (step 1) → `resolve_door_positions` (step 3) → `cut_openings` (step 4) successfully produced `walls_with_openings`.  

**Alternative Explanations Preserved:**  
- Other workflows may use `stitch_sheets` or `calibrate_mosaic` if deliverables require metric alignment, but these were not needed here.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Door Position Publication Dependency

**Supported Rule:**  
To deliver the door-position table (target: `door_positions`), the `resolve_door_positions` operation must be executed to generate the required `door_positions` artifact. This is confirmed by the evidence in trajectory **R06**, where the attempt to `publish` failed because `door_positions` was not present in the inventory.

**Applicability:**  
- **Required Artifact:** The `door_positions` output is explicitly required for publication (as per the work order's `required_output` field).  
- **Missing Dependency:** The trajectory shows that without `resolve_door_positions` (which produces `door_positions`), the publication is rejected. This establishes that `resolve_door_positions` is a necessary predecessor to `publish`.

**Unresolved Cases:**  
- **Untested Possibility:** The trajectory does not confirm whether other operations (e.g., `cut_openings` or `trace_rooms`) could indirectly enable `door_positions` via alternative workflows. However, the tool definitions indicate `resolve_door_positions` is the only direct producer of `door_positions`.  
- **Alternative Explanations:** The failure to publish could theoretically stem from missing calibration steps (e.g., `calibrate_mosaic`), but the inventory in R06 includes `assembled_plan` and `wall_axes`, which are not directly tied to `door_positions`.

**Observations from R06:**  
- `publish` was rejected when `door_positions` was absent.  
- `resolve_door_positions` was never invoked, leaving its necessity untested in this instance.  
- The evidence rules out publishing without `door_positions` but does not confirm whether `resolve_door_positions` is the sole valid path to obtain it.  

**Actionable Insight:**  
Future tasks requiring `door_positions` must prioritize executing `resolve_door_positions` before attempting `publish`, as this step is both necessary (per the tool's output) and unconfirmed in this case.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: **Build Floor Slabs for Enclosed Rooms**

**Supported Rule**:  
To deliver floor slabs for enclosed rooms, the `build_floor_slabs` operation must be executed **after** the room boundaries are defined. This is inferred from the failure in trajectory **R07**, where the agent attempted to publish without having generated `floor_slabs`, despite completing `extract_wall_axes` and `stitch_sheets`.

**Applicability**:  
- **Required Dependency**: `build_floor_slabs` depends on `room_boundaries`, which are produced by `trace_rooms`. The trajectory shows `trace_rooms` was not executed, leaving room boundaries undefined.  
- **Observations**: In R07, the agent skipped `trace_rooms` and `build_floor_slabs`, instead proceeding to `publish` with incomplete inventory. The system rejected publication because `floor_slabs` were missing.  

**Unresolved Cases**:  
- The trajectory does not confirm whether `trace_rooms` is strictly required for `build_floor_slabs` (alternative: `wall_network` or `wall_solids` might suffice).  
- No evidence rules out using `floor_slabs` directly from `assembled_plan` without explicit `build_floor_slabs` processing.  

**Actionable Insight**:  
For future tasks, prioritize `trace_rooms` → `build_floor_slabs` to ensure `floor_slabs` are present before publishing. Reuse `assembled_plan` (from `stitch_sheets`) as input where applicable.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rule:**  
To deliver a complete floor-plan model with rooms and door openings, **extrude walls** (`extrude_walls`) must be executed **after resolving door positions** (`resolve_door_positions`), followed by **cutting openings** (`cut_openings`). This sequence ensures wall solids are generated before modifying them for openings.

**Applicability:**  
- Observed in trajectory **R08**: The attempt to publish failed because `walls_with_openings` (required for `complete_model`) was never produced. The inventory after step 6 included `door_positions` but not `wall_solids` or `walls_with_openings`, indicating missing dependencies.  
- The starting stock included `assembled_plan`, but no wall-related outputs (`wall_footprints`, `wall_solids`). Thus, `extrude_walls` (producing `wall_solids`) was a required missing step before `cut_openings`.

**Untested Possibility vs. Evidence-Ruled-Out Cases:**  
- **Untested**: Whether `build_wall_footprints` could replace `extrude_walls` as a precursor to `cut_openings` (not observed in this trajectory).  
- **Ruled Out**: Reusing `wall_network` (produced by `weld_endpoints`) directly for `cut_openings` without `extrude_walls`—the inventory after step 3 lacked `wall_solids`, which are necessary for `cut_openings`.

**Alternative Explanations Preserved:**  
- The failure to publish might also depend on unverified outputs like `metric_mosaic` (from `calibrate_mosaic`), though this tool was unused in R08.  
- The order of `trace_rooms` and `build_floor_slabs` might be flexible, but `floor_slabs` was successfully produced in step 5, confirming it does not block publication.  

**Key Dependency Chain:**  
`resolve_door_positions` → `extrude_walls` → `cut_openings` → `publish` (requires `floor_slabs` and `walls_with_openings`).
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Extrude Walls First**: `extrude_walls` must precede operations requiring wall solids (e.g., `cut_openings`). Observed in trajectory R09, where `extrude_walls` generated `wall_solids` (needed for later door-cutting).  
2. **Room Boundaries Dependency**: `trace_rooms` must occur before `build_floor_slabs` to define room boundaries for slab creation. Trajectory R09 confirmed this sequence: `trace_rooms` → `build_floor_slabs`.  
3. **Door Positioning Precedence**: `resolve_door_positions` must precede `cut_openings` to locate openings in model coordinates. Trajectory R09 executed this order, enabling `cut_openings` to produce `walls_with_openings`.  

**Applicability**  
- **Required for `complete_model`**: All steps (`extrude_walls`, `trace_rooms`, `build_floor_slabs`, `resolve_door_positions`, `cut_openings`) are necessary to fulfill the deliverable.  
- **Inventory Check**: If `wall_solids`, `room_boundaries`, `door_positions`, and `walls_with_openings` are confirmed in inventory, `publish` is valid.  

**Unresolved Cases**  
- **Alternative Sequences**: Could `trace_rooms` be deferred until after `extrude_walls`? Uncertain; trajectory R09 used `trace_rooms` before `extrude_walls`, but dependencies may vary.  
- **Unused Tools**: Tools like `weld_endpoints` or `split_intersections` were not required here (starting_stock already included `wall_network` and `split_axes`).  

**Evidence**  
- Trajectory R09 confirmed the sequence:  
  `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish`.  
- Observations ruled out reusing `stitch_sheets` or recalibrating fragments (starting_stock already included `assembled_plan`, `east_metric`, `west_metric`).  

**Note**: A single trajectory cannot confirm universal rules. Reordering steps (e.g., `trace_rooms` after `extrude_walls`) may be valid in other contexts.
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

<trajectory_skill id="R11">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rule:**  
To deliver `door_positions` in model coordinates, the following sequence is required:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to resolve axis crossings.  
3. **Weld endpoints** (`weld_endpoints`) to form continuous wall networks.  
4. **Trace rooms** (`trace_rooms`) to identify enclosed boundaries.  
5. **Resolve door positions** (`resolve_door_positions`) using the processed geometry.  

**Applicability:**  
- **Starting prerequisites:** `assembled_plan`, `east_metric`, `west_metric` (supplied in starting_stock).  
- **Inventory requirements:** All intermediate outputs (`wall_axes`, `split_axes`, `wall_network`, `room_boundaries`) must be confirmed before invoking `resolve_door_positions`.  

**Unresolved Cases:**  
- **Untested possibility:** Could `resolve_door_positions` bypass earlier steps (e.g., use raw `assembled_plan` directly)?  
- **Ruled out:** No evidence supports skipping `extract_wall_axes` or `weld_endpoints` for this task.  

**Observations from Trajectory R11:**  
- All steps earned rewards, confirming their necessity for this instance.  
- `publish` succeeded only after `door_positions` was confirmed in inventory.  

**Alternative Explanations Preserved:**  
- Other workflows (e.g., using `calibrate_mosaic` first) are not excluded by this evidence.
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

<trajectory_skill id="R13">


### Provisional Skill: **Wall Opening Delivery Workflow**

**Supported Rules:**  
- To deliver `walls_with_openings`, **extrude_walls** and **cut_openings** must be executed in sequence.  
- **Stitch_sheets** and **calibrate_*_sheet** operations alone are insufficient for publication, as observed in trajectory R13 (publication rejected despite assembled_plan, east_metric, and west_metric).  

**Applicability:**  
- This rule applies when the target is `walls_with_openings` and the starting_stock includes `source_sheets`.  
- Trajectory R13 confirms that missing **extrude_walls** and **cut_openings** voids the candidate for publication.  

**Unresolved Cases:**  
- Alternative dependencies (e.g., `trace_rooms` or `build_wall_footprints`) are not tested in this trajectory and cannot be ruled out.  
- The role of `resolve_door_positions` or `weld_endpoints` in enabling `cut_openings` remains unverified.  

**Observations from R13:**  
- After calibrating sheets and stitching, the inventory lacked `wall_solids` (required for `cut_openings`).  
- Publication failed because `walls_with_openings` was not in the confirmed inventory.  

**Evidence-Ruled-Out Possibility:**  
- Publishing without completing `extrude_walls` and `cut_openings` is invalid (trajectory R13 outcome).  

**Untested Possibility:**  
- Whether `trace_rooms` or `build_wall_footprints` could generate intermediate outputs to enable `extrude_walls` (not addressed in R13).  

---  
This skill prioritizes completing the wall-solid pipeline (`extrude_walls` → `cut_openings`) for publication, while preserving alternative pathways not confirmed by this trajectory.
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

<trajectory_skill id="R15">


### Provisional Skill: Resolve Door Positions for Publication

**Supported Rule**:  
To deliver the scheduled door positions in model coordinates (`door_positions`), the `resolve_door_positions` tool **must be executed** before publication. This step is required to generate the target output, as confirmed by the rejected publication attempt in trajectory **R15** (step 4), which occurred despite completing `split_intersections`, `weld_endpoints`, and `build_wall_footprints`.

**Applicability**:  
- The `resolve_door_positions` tool is the **only producer** of `door_positions`, which is the required output for this work order.  
- The trajectory shows that publication failed because `door_positions` was not in the confirmed inventory (available_outputs did not include it after step 3).  

**Unresolved Cases**:  
- Whether `resolve_door_positions` depends on prior steps (e.g., `wall_network` or `wall_footprints`) is untested in this trajectory.  
- Alternative paths (e.g., skipping `split_intersections` or `weld_endpoints`) are not ruled out but remain unvalidated.  

**Observations from R15**:  
- `resolve_door_positions` was **not executed**, leading to missing `door_positions` in the inventory.  
- Publication was rejected, confirming that the required output was absent.  

**Actionable Insight**:  
Future tasks in this instance should prioritize `resolve_door_positions` immediately after generating `wall_network` or `wall_footprints` to ensure `door_positions` is available for publication.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Wall Model with Openings

**Supported Rule**:  
To deliver `walls_with_openings`, perform the following sequence:  
1. **Build wall footprints** (`build_wall_footprints`) to establish foundational geometry.  
2. **Extrude walls** (`extrude_walls`) to create full-height solids.  
3. **Resolve door positions** (`resolve_door_positions`) to map openings in model coordinates.  
4. **Cut openings** (`cut_openings`) using the resolved positions to finalize the wall structure.  
5. **Publish** the result once `walls_with_openings` is confirmed in inventory.  

**Applicability**:  
- This sequence was validated in trajectory **R16** (observed steps 1–5).  
- Starting stock included `wall_network` and `split_axes`, but `walls_with_openings` was missing, requiring the above steps.  
- The order ensures dependencies are met: `extrude_walls` requires `wall_footprints`, and `cut_openings` depends on `wall_solids` and `door_positions`.  

**Unresolved Cases**:  
- **Untested possibility**: Could `resolve_door_positions` be deferred until after `cut_openings`? (Not ruled out; depends on whether door data is static.)  
- **Evidence rules out**: Reusing `wall_solids` from prior steps (trajectory explicitly built them via `extrude_walls`).  

**Alternative Explanations**:  
- If `door_positions` were precomputed in starting stock, `resolve_door_positions` could be skipped.  
- Other paths (e.g., using `stitch_sheets` or `calibrate_mosaic`) are unrelated to this deliverable.  

**Observation**:  
Trajectory R16 confirmed that the sequence completes the task with 5 steps and 12 work units. No conflicts arose from reusing `wall_network` or `split_axes` from starting stock.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Wall Model Delivery (Instance FP03-R17)

**Supported Rule:**  
To deliver `walls_with_openings`, **resolve_door_positions** (producing `door_positions`) and **cut_openings** (producing `walls_with_openings`) must be executed after **extrude_walls** (producing `wall_solids`). This sequence is required because `cut_openings` depends on both `wall_solids` (from extrusion) and `door_positions` (from resolving scheduled openings).

**Applicability:**  
- Observed in this trajectory: `extrude_walls` was completed (output `wall_solids` confirmed), but `resolve_door_positions` and `cut_openings` were skipped.  
- Publication failed because `walls_with_openings` was missing from the inventory, despite `publish` being called.  

**Unresolved Cases:**  
- Alternative paths (e.g., reordering `resolve_door_positions` before `extrude_walls`) are untested.  
- No evidence confirms whether `cut_openings` could bypass `resolve_door_positions` if door positions were precomputed.  

**Cited Trajectory:**  
- R17: Steps 1–7 completed up to `extrude_walls`, but `resolve_door_positions` and `cut_openings` were not executed.  
- Observation: `publish` failed due to missing `walls_with_openings`, confirming the dependency on `cut_openings`.  

**Actionable Insight:**  
Future tasks requiring `walls_with_openings` must include `resolve_door_positions` → `cut_openings` after `extrude_walls`. Skipping these steps, as in R17, voids the candidate for publication.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Floor-Plan Model Assembly

**Established Rules from Observations (Trajectory R18):**  
1. **Required Sequence for `complete_model`:**  
   - `build_floor_slabs` (creates `floor_slabs`) must precede `publish`.  
   - `build_wall_footprints` → `extrude_walls` (produces `wall_solids`) → `resolve_door_positions` → `cut_openings` (produces `walls_with_openings`) are required for wall construction with openings.  
   - All artifacts (`floor_slabs`, `walls_with_openings`) must be in `available_outputs` before `publish` is valid.  

2. **Starting Stock Utilization:**  
   - Pre-existing outputs like `assembled_plan`, `wall_network`, and `room_boundaries` were reused without reprocessing.  
   - No need to repeat operations already in `starting_stock` (e.g., `split_axes`, `east_metric`).  

3. **Dependency Order:**  
   - `extrude_walls` depends on `build_wall_footprints`.  
   - `cut_openings` depends on `resolve_door_positions` and `wall_solids`.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `calibrate_mosaic` or `stitch_sheets` are required if `assembled_plan` were missing (not applicable here, as it was in `starting_stock`).  
- **Ruled Out:** Repeating operations like `build_wall_footprints` (already in `starting_stock`) would void the candidate.  

**Alternative Explanations:**  
- If `wall_solids` were missing, `extrude_walls` would be required.  
- `resolve_door_positions` might be reordered after `cut_openings` in some configurations, but this trajectory confirms the observed sequence.  

**Applicability:**  
This skill applies to tasks requiring `complete_model` with floors and walls with openings, given a `starting_stock` containing `assembled_plan`, `wall_network`, and `room_boundaries`.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Floor-Plan Model Completion

**Supported Rule:**  
To deliver the `complete_model` (room floors and walls with door openings), **extrude walls** to generate `wall_solids`, **resolve door positions** (`door_positions`), **cut openings** in walls (`walls_with_openings`), and **build floor slabs** (`floor_slabs`) **before publishing**.  

**Applicability:**  
- Observed in trajectory **R19**: The attempt to `publish` failed after only `wall_footprints` were built. This establishes that **`wall_footprints` alone are insufficient** for the deliverable.  
- The required output `complete_model` likely depends on **`walls_with_openings`** (walls with cut openings) and **`floor_slabs`**, which were not produced in R19.  

**Evidence Rules Out:**  
- Publishing before **`extrude_walls`** (to create `wall_solids`) and **`cut_openings`** (to create `walls_with_openings`) is invalid.  
- The failure in R19 confirms that **`wall_footprints`** are not the final wall state required for the deliverable.  

**Untested Possibility:**  
Whether **`build_floor_slabs`** is strictly required or if `room_boundaries` (from `trace_rooms`) could suffice for floor delivery. However, the task explicitly requests "room floors," which aligns with `floor_slabs`.  

**Alternative Explanations:**  
- The `complete_model` might require **`metric_mosaic`** (from `calibrate_mosaic`), but this was not attempted in R19.  
- The order of operations (e.g., `resolve_door_positions` before `cut_openings`) may vary, but **`door_positions`** must precede `cut_openings`.  

**Trajectory Context:**  
- R19 failed at step 7 (`publish`) due to missing `walls_with_openings` and `floor_slabs`.  
- The process score of 0.5 suggests **3/6 required operations** were completed (e.g., `stitch_sheets`, `split_intersections`, `build_wall_footprints`).  

**Action Plan for Future Tasks:**  
1. After `wall_footprints`, run `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
2. Concurrently, run `build_floor_slabs`.  
3. Confirm all required outputs (`walls_with_openings`, `floor_slabs`) are present before `publish`.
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