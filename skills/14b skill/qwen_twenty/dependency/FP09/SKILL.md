<trajectory_skill id="R01">


### Provisional Skill: Resolve Door Positions via Structured Wall Network

**Supported Rule**:  
To resolve door positions in model coordinates (`door_positions`), the following sequence is required:  
1. Calibrate both east and west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) to produce `east_metric` and `west_metric`.  
2. Stitch fragments into an assembled plan (`stitch_sheets`) to create `assembled_plan`.  
3. Extract wall axes (`extract_wall_axes`) and split intersections (`split_intersections`) to generate `split_axes`.  
4. Weld coincident endpoints into a wall network (`weld_endpoints`) to produce `wall_network`.  
5. Resolve door positions (`resolve_door_positions`) using the structured wall network.  

**Applicability**:  
This sequence was validated in trajectory **R01** (observed in steps 1–6). The `wall_network` (step 5) likely provides the structural context required for `resolve_door_positions` to map openings to model coordinates.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `resolve_door_positions` bypass the wall network if given direct access to `assembled_plan` or `split_axes`?  
- **Evidence-Ruled-Out Case**: Repeating prior steps (e.g., recalibrating sheets or re-extracting axes) after `wall_network` is formed would void the candidate (per public rules), so such reordering is invalid.  

**Alternative Explanations**:  
- The `wall_network` might not be strictly necessary if `resolve_door_positions` could use `split_axes` directly. However, this trajectory confirms the wall network is part of the successful path.  

**Cited Trajectory**: R01 (steps 1–6).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Floor Slab Construction Workflow

**Supported Rule**:  
To deliver floor slabs for enclosed rooms, the sequence `calibrate_east_sheet → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` is required. This chain establishes room boundaries (`room_boundaries`) as a prerequisite for slab generation, which depends on a complete wall network (`wall_network`) derived from processed axes (`split_axes`).

**Observations**:  
- Trajectory **R02** confirms that `floor_slabs` could only be produced after `trace_rooms` completed room boundary detection, which itself required `wall_network` (from `weld_endpoints`).  
- `stitch_sheets` was necessary to merge fragments (`east_metric`, `west_metric`) into an `assembled_plan`, enabling axis extraction.  
- No alternative paths were tested in this instance (e.g., skipping `split_intersections` or reordering `weld_endpoints`).

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: Whether `split_intersections` could be omitted if axes were already non-intersecting (e.g., in simpler plans).  
- **Ruled Out**: Direct construction of `floor_slabs` without `room_boundaries` (trajectory R02 failed when attempting to submit before `trace_rooms` completed).  

**Applicability**:  
This rule applies to work orders requiring floor slabs from fragmented plans with known metrics. It does not address cases where wall networks are pre-defined or where calibration steps are unnecessary (e.g., if `assembled_plan` is already available).  

**Unresolved Cases**:  
- Whether `calibrate_east_sheet` is redundant if `west_metric` alone suffices for plan registration.  
- If `trace_rooms` could operate on incomplete wall networks (e.g., with missing endpoints).  

**Cited Trajectory**:  
- R02 (success): Confirms dependency chain from `calibrate_east_sheet` to `publish`.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: **Build Floor Slabs Before Final Publication**

**Observations from Trajectory R03:**  
- The trajectory completed wall-related steps (`resolve_door_positions`, `trace_rooms`, `build_wall_footprints`, `extrude_walls`, `cut_openings`) but **did not execute `build_floor_slabs`**, which was required for the target "Deliver the room floors and walls with all scheduled door openings."  
- The `publish` attempt failed, indicating that the `complete_model` deliverable required **both floor slabs and walls_with_openings** (which were present).  

**Supported Rule:**  
- To satisfy the target, **`build_floor_slabs` must be executed** after `cut_openings` (or earlier, if dependencies allow) to ensure all components of the `complete_model` are present before submission.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Whether `build_floor_slabs` could be reordered earlier in the workflow (e.g., before wall extrusion) without conflicts.  
- **Ruled Out:** The assumption that `floor_slabs` were already in `starting_stock` (they were not listed in the initial inventory).  

**Alternative Explanations:**  
- The failure might also stem from missing `metric_mosaic` or other calibration steps, but the trajectory’s `starting_stock` already included `assembled_plan`, which likely satisfies calibration requirements.  

**Applicability:**  
- This rule applies to instances where the deliverable explicitly requires room floors (e.g., `complete_model` in this case). Future tasks should prioritize `build_floor_slabs` if floors are part of the target.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: **Extrude Walls Before Cutting Openings**

**Supported Rule**:  
To produce `walls_with_openings`, the workflow must first generate `wall_solids` via `extrude_walls` using `wall_footprints` (produced by `build_wall_footprints`), then apply `cut_openings` to introduce scheduled openings. This sequence is required because `cut_openings` depends on `wall_solids` as input, and `wall_footprints` are necessary for `extrude_walls`.

**Applicability**:  
- Observed in trajectory **R04**: The attempt to submit via `publish` failed because `walls_with_openings` was not present. The inventory included `wall_footprints` (from step 3) but not `wall_solids` or `walls_with_openings`, indicating the missing steps `extrude_walls` → `cut_openings`.  
- The starting stock already contained `door_positions`, confirming scheduled openings exist but were not processed into the wall model.

**Untested Possibilities**:  
- Could `wall_network` (from starting stock) bypass `wall_footprints` and `extrude_walls`? Unlikely, as `extrude_walls` explicitly generates `wall_solids`, which is a prerequisite for `cut_openings`.  
- Could `stitch_sheets` or `calibrate_mosaic` indirectly influence this workflow? No evidence in the trajectory links these tools to wall geometry processing.

**Unresolved Cases**:  
- The role of `trace_rooms` (executed in step 1) is unclear. It produced `room_boundaries`, but the trajectory does not confirm whether this output is used elsewhere or if it affects wall extrusion logic.  
- No feedback explains why `build_wall_footprints` (step 3) did not generate `wall_solids` directly, implying `extrude_walls` is a separate required step.  

**Actionable Insight**:  
Future tasks requiring `walls_with_openings` must prioritize `extrude_walls` after `build_wall_footprints`, followed by `cut_openings`, to satisfy submission criteria.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: **Cutting Scheduled Openings in Walls**

**Supported Rule**:  
To deliver `walls_with_openings`, the required sequence is:  
1. **Build wall footprints** (`build_wall_footprints`) to establish foundational geometry.  
2. **Extrude walls** (`extrude_walls`) to generate `wall_solids`.  
3. **Resolve door positions** (`resolve_door_positions`) to map openings in model coordinates.  
4. **Cut openings** (`cut_openings`) to produce `walls_with_openings`.  

**Applicability**:  
- Confirmed by trajectory **R05**, where these steps succeeded with no voided candidates.  
- `extrude_walls` depends on prior wall geometry (e.g., `wall_network` in starting_stock).  
- `resolve_door_positions` must precede `cut_openings` to ensure openings are mapped to the correct wall solids.  

**Unresolved Cases**:  
- **Untested possibility**: Could `resolve_door_positions` be reordered before `extrude_walls` if door positions are pre-defined?  
- **Evidence rules out**: Repeating `cut_openings` after `extrude_walls` (as `wall_solids` are single-use and irreversible).  

**Alternative Explanations**:  
- If `wall_footprints` were already in starting_stock, `build_wall_footprints` could be skipped.  
- `split_axes` or `trace_rooms` might influence wall boundaries but were not explicitly required here.  

**Observations**:  
- Trajectory **R05** confirmed that `cut_openings` requires `wall_solids` (produced by `extrude_walls`) and `door_positions` (produced by `resolve_door_positions`).  
- No conflicts arose from reusing `assembled_plan` or `room_boundaries` from starting_stock.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Room Floor Slab Preparation

**Supported Rules:**
- **Trace Rooms First:** To generate `room_boundaries` via `trace_rooms`, which is required before building floor slabs. The trajectory failed at `publish` because `floor_slabs` were not yet produced, indicating `trace_rooms` (and its dependency on `assembled_plan`) was incomplete or missing.
- **Stitch Sheets Early:** `stitch_sheets` must precede `extract_wall_axes` to ensure a unified `assembled_plan` is available for axis extraction. This was correctly executed in the trajectory (steps 2–3).
- **Avoid Premature Publication:** `publish` requires all deliverables (e.g., `floor_slabs`) to be confirmed in inventory. The attempt at step 4 failed because `floor_slabs` were never generated.

**Applicability:**
- This skill applies to tasks requiring `floor_slabs` from enclosed rooms. The trajectory shows that `trace_rooms` is a critical missing step in this instance, as `room_boundaries` were not observed in available outputs.

**Unresolved Cases:**
- **Untested Possibility:** Could `build_wall_footprints` or `extrude_walls` indirectly contribute to room boundary inference? Not ruled out, but untested here.
- **Ruled Out:** Direct publication without `floor_slabs` is invalid (step 4). Also, `calibrate_east_sheet` was unnecessary here, as `east_metric` was already in `starting_stock`.

**Citations:**
- Trajectory R06: Failed `publish` due to missing `floor_slabs`, despite `assembled_plan` and `wall_axes` being present.  
- Observations confirm `trace_rooms` (producing `room_boundaries`) is a prerequisite for `build_floor_slabs`.  

**Alternative Explanations Preserved:**  
Other workflows (e.g., using `wall_network` from `weld_endpoints`) might achieve similar outcomes, but this instance’s failure highlights the necessity of explicit room boundary tracing.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Door Position Calibration Workflow

**Supported Rule**:  
To generate `door_positions`, the following sequence is required:  
1. Calibrate both east (`calibrate_east_sheet`) and west (`calibrate_west_sheet`) fragments.  
2. Stitch sheets into an `assembled_plan` (`stitch_sheets`).  
3. Extract wall axes (`extract_wall_axes`).  
4. Split axes at intersections (`split_intersections`).  
5. Resolve door positions in model coordinates (`resolve_door_positions`).  

**Applicability**:  
- Observed in trajectory **R07**: Steps 1–4 were completed, but `resolve_door_positions` was omitted, leading to a failed `publish` attempt.  
- The required output `door_positions` is only produced by `resolve_door_positions`, which was not executed.  

**Untested Possibility**:  
- Could `split_intersections` be skipped if no wall crossings exist? (Not ruled out by evidence.)  

**Evidence-Ruled-Out Cases**:  
- Publishing before `resolve_door_positions` is invalid (trajectory R07’s failed `publish` confirms this).  
- Reusing incomplete outputs (e.g., `split_axes` without `resolve_door_positions`) does not satisfy deliverables.  

**Alternative Explanations**:  
- Missing `calibrate_west_sheet` in starting_stock might require explicit calibration (trajectory R07’s starting_stock included `west_metric`, implying prior calibration).  

**Trajectory Reference**:  
- R07: `door_positions` absent despite `split_intersections` completion; `resolve_door_positions` untested.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Assemble Complete Model with Door Openings

**Observations from Trajectory R08:**  
- The `publish` action failed despite completing `floor_slabs`, `room_boundaries`, and `door_positions`.  
- The required `complete_model` likely demands both `floor_slabs` **and** `walls_with_openings` (produced by `cut_openings`).  
- The trajectory omitted `extrude_walls` (to generate `wall_solids`) and `cut_openings` (to produce `walls_with_openings`), which are prerequisites for a valid `complete_model`.  

**Supported Rule:**  
To fulfill the `complete_model` target, **`extrude_walls` must precede `cut_openings`** to ensure wall solids are prepared for openings. This sequence ensures `walls_with_openings` is available for publication.  

**Untested Possibility vs. Evidence-Ruled-Out Cases:**  
- **Untested:** Whether `stitch_sheets` or `trace_rooms` could indirectly generate wall data (unlikely, as their outputs are `assembled_plan` and `room_boundaries`, not wall geometry).  
- **Ruled Out:** The assumption that `floor_slabs` alone satisfies the `complete_model` requirement (publication explicitly rejected the partial state).  

**Alternative Explanations Preserved:**  
- The `complete_model` might require additional unmentioned artifacts (e.g., ceiling structures).  
- The `cut_openings` tool might depend on `door_positions` being finalized, but this dependency was not explicitly tested here.  

**Applicability:**  
This rule applies to instances where the deliverable requires both floor and wall elements with openings. Reuse `floor_slabs` and ensure `walls_with_openings` is generated via `extrude_walls` → `cut_openings`.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: **Construct Floor and Wall Elements for Model Completion**

**Supported Rules:**  
- **`build_floor_slabs`** and **`cut_openings`** (via **`extrude_walls`** → **`walls_with_openings`**) are required to produce the `complete_model` deliverable.  
- **`publish`** can be invoked only when `floor_slabs` and `walls_with_openings` are confirmed in the inventory (observed in trajectory **R09**, steps 2–5).  
- Initial stock containing `assembled_plan`, `door_positions`, and `wall_network` bypasses earlier calibration/stitching steps (e.g., **`stitch_sheets`**, **`calibrate_east_sheet`**).  

**Applicability:**  
- This sequence applies when starting_stock includes pre-processed plan elements (e.g., `assembled_plan`, `split_axes`, `wall_axes`) but lacks final outputs like `floor_slabs` or `walls_with_openings`.  

**Unresolved Cases:**  
- **Untested:** Whether **`calibrate_mosaic`** or **`trace_rooms`** (which produced `room_boundaries`) are strictly necessary if `assembled_plan` is already present.  
- **Evidence Rules Out:** Repeating operations like **`extrude_walls`** or **`build_wall_footprints`** after their outputs are confirmed (trajectory R09 voids candidate on repeat attempts).  

**Alternative Explanations:**  
- If `wall_solids` were missing, **`extrude_walls`** might depend on **`weld_endpoints`** (untested here).  
- `door_positions` might require **`resolve_door_positions`** if not pre-calibrated (untested here).  

**Trajectory Reference:**  
- **R09** confirms success via `build_floor_slabs` → `extrude_walls` → `cut_openings` → `publish`.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: **Extrude Walls and Resolve Openings Before Cutting**

**Supported Rules:**  
- To achieve `walls_with_openings`, the sequence **extrude_walls → resolve_door_positions → cut_openings** is required.  
- `build_wall_footprints` is invalid in this context (ruled out by failure in trajectory R10, step 7).  

**Applicability:**  
- This rule applies when the target is `walls_with_openings` and the inventory includes `assembled_plan` (from stitching fragments) and `wall_network` (from welding endpoints).  

**Unresolved Cases:**  
- Whether `extrude_walls` depends on prior steps like `trace_rooms` or `build_floor_slabs` (not tested here).  
- Alternative paths involving `wall_footprints` remain unconfirmed but are invalid in this case due to the irreversible failure observed.  

**Citations:**  
- Trajectory R10: `build_wall_footprints` failed (step 7), confirming it is not part of the valid path.  
- Required outputs for `cut_openings` (`wall_solids` and `door_positions`) are untested but inferred from the task's goal.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Room Floor Slab Generation from Fragmented Plans

**Supported Rules**  
1. **Stitching fragments first**: When starting with `east_metric` and `west_metric` (as in R11), use `stitch_sheets` to create `assembled_plan` before further processing.  
2. **Wall network dependency**: `trace_rooms` (required for `room_boundaries`) depends on `wall_network`, which requires:  
   - `split_axes` (from `split_intersections` on `wall_axes` from `extract_wall_axes`).  
   - `weld_endpoints` to join wall segments.  
3. **Direct slab generation**: Once `room_boundaries` is confirmed, `build_floor_slabs` produces the required `floor_slabs` output.  

**Applicability**  
- Confirmed for tasks requiring floor slabs from fragmented plans with pre-calibrated metrics (`east_metric`, `west_metric`).  
- Assumes `assembled_plan` is the sole source for wall axes extraction.  

**Unresolved Cases**  
- **Untested**: Whether `calibrate_mosaic` (on `assembled_plan`) is redundant here (R11 skipped it).  
- **Evidence rules out**: No need for `resolve_door_positions` or `cut_openings` when the target is only floor slabs (not wall solids).  

**Observations**  
- R11 successfully used `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` (steps 1–6).  
- `publish` was valid after `floor_slabs` was in inventory (step 7).  

**Alternative Explanations**  
- If `assembled_plan` had missing geometry, `calibrate_mosaic` might be required.  
- `split_intersections` could theoretically be replaced by `weld_endpoints` alone, but R11’s success confirms the current sequence.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Door Position Resolution Workflow  
**Supported Rule**: To deliver door positions in model coordinates, process wall axes (`extract_wall_axes`), split intersections (`split_intersections`), weld endpoints into a wall network (`weld_endpoints`), then resolve door positions (`resolve_door_positions`). This sequence is validated by trajectory **R12**, where these steps succeeded with the required output `door_positions` confirmed in the inventory before submission.  

**Applicability**:  
- **Required Inputs**: `assembled_plan` (from starting_stock) to initiate wall-axis extraction.  
- **Intermediate Dependencies**: `split_axes` → `wall_network` → `door_positions`.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `resolve_door_positions` bypass `weld_endpoints` if wall-network topology is already implicit in `split_axes`?  
- **Evidence-Ruled-Out**: No need to recalibrate fragments (`calibrate_east_sheet`/`calibrate_west_sheet`) or stitch sheets (`stitch_sheets`) since `assembled_plan` is already in starting_stock.  

**Caveat**: A single trajectory cannot confirm this as an *always* rule. Alternative paths (e.g., using `wall_footprints` instead of `wall_axes`) remain untested.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Room Floor Slab Generation Dependency

**Established Rule:**  
To produce `floor_slabs`, the `trace_rooms` operation must first generate `room_boundaries` from the processed wall network. This is inferred from the failure to submit in trajectory **R13**, where `floor_slabs` were never created despite completing wall-axis processing. The required output `floor_slabs` depends on room boundary data, which is only generated by `trace_rooms`.

**Applicability:**  
- **Required Precondition:** `wall_network` (from `weld_endpoints`) must be confirmed in inventory before invoking `trace_rooms`.  
- **Direct Dependency:** `trace_rooms` → `room_boundaries` → `build_floor_slabs` → `floor_slabs`.  
- **Inventory Check:** Submission via `publish` is only valid when `floor_slabs` is present, as per the work order's `required_output`.

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Whether `trace_rooms` could be skipped if room boundaries are implicitly derived from `assembled_plan` (though this contradicts the observed failure in R13).  
- **Ruled Out:** The assumption that `floor_slabs` can be generated without `room_boundaries` (evidenced by the rejected `publish` attempt in R13, which lacked `floor_slabs` in `available_outputs`).  

**Alternative Explanations Preserved:**  
- The `trace_rooms` tool might require additional inputs (e.g., `split_axes`) not explicitly listed in the starting stock.  
- The `build_floor_slabs` tool might have implicit dependencies on unmentioned metrics (e.g., `metric_mosaic`).  

**Trajectory Evidence Cited:**  
- R13: `publish` failed due to missing `floor_slabs`, despite completing `weld_endpoints` and `resolve_door_positions`.  
- Starting stock included `assembled_plan` and `wall_axes`, but no `room_boundaries` or `floor_slabs`.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Wall Model Assembly Sequence

**Supported Rule:**  
To deliver `walls_with_openings`, process the following sequence after confirming `assembled_plan`, `wall_axes`, and `door_positions` are available:  
1. **`split_intersections`** (from `wall_axes` → `split_axes`)  
2. **`weld_endpoints`** (from `split_axes` → `wall_network`)  
3. **`resolve_door_positions`** (→ `door_positions`)  
4. **`trace_rooms`** (uses `assembled_plan` and `wall_network` → `room_boundaries`)  
5. **`build_wall_footprints`** (uses `wall_network` → `wall_footprints`)  
6. **`extrude_walls`** (from `wall_footprints` → `wall_solids`)  
7. **`cut_openings`** (uses `wall_solids` and `door_positions` → `walls_with_openings`)  

**Applicability:**  
- Confirmed by trajectory **R14**, which successfully executed this sequence with no voided candidates.  
- Starting_stock already includes `assembled_plan`, `wall_axes`, and `door_positions` (via `resolve_door_positions`).  

**Unresolved Cases:**  
- **Untested:** Whether `trace_rooms` could be skipped if `room_boundaries` are not explicitly required for `walls_with_openings`.  
- **Evidence Rules Out:** Repeating operations (e.g., re-running `split_intersections` after `weld_endpoints`) would void the candidate, as observed in the "processing is single-use" rule.  

**Alternative Explanations:**  
- `build_wall_footprints` might depend on `room_boundaries` (as inferred from trajectory R14’s step 5, which occurs after `trace_rooms`).  
- `extrude_walls` requires `wall_footprints` but does not explicitly depend on `room_boundaries`.  

**Citations:**  
- Trajectory **R14** steps 1–7 confirm the sequence’s validity.  
- Starting_stock includes `assembled_plan`, `wall_axes`, and `source_sheets` (per initial state).
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Resolve Door Positions for Submission

**Supported Rule**:  
To generate the required `door_positions` output, the `resolve_door_positions` tool **must** be executed. This is inferred from the failed submission in trajectory **R15**, where the required deliverable (`door_positions`) was absent from the final inventory despite completing steps like `build_wall_footprints`. The `publish` action was rejected, confirming that the missing `door_positions` output blocked submission.

**Applicability**:  
This rule applies when the target deliverable explicitly requires `door_positions`. The trajectory shows that completing structural steps (e.g., `split_intersections`, `weld_endpoints`) does not automatically produce `door_positions`; the dedicated `resolve_door_positions` tool is necessary.

**Unresolved Cases**:  
- **Untested Possibility**: Whether `resolve_door_positions` alone suffices for submission (e.g., if no other dependencies exist). The trajectory does not test this directly.  
- **Alternative Explanations**: The failure in R15 could theoretically stem from missing prerequisites for `resolve_door_positions` (e.g., uncalibrated metrics or unresolved axes), though the starting stock included `wall_axes` and `assembled_plan`, which may suffice.  

**Cited Evidence**:  
- Trajectory **R15** failed submission due to missing `door_positions` despite completing 5 steps.  
- The `resolve_door_positions` tool was never invoked in the trajectory.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules:**  
1. **Wall Network First:** `weld_endpoints` must precede wall operations (`extrude_walls`, `cut_openings`) to establish connected wall structures.  
2. **Door Positioning Dependency:** `resolve_door_positions` is required before `cut_openings` to define opening locations in wall solids.  
3. **Room Boundaries for Floors:** `trace_rooms` must run before `build_floor_slabs` to ensure floors align with enclosed room geometries.  
4. **Sequential Wall Processing:** `build_wall_footprints` → `extrude_walls` → `cut_openings` is necessary to generate walls with scheduled openings.  

**Applicability:**  
- This sequence applies when starting with `assembled_plan`, `split_axes`, and calibrated fragments (`east_metric`, `west_metric`).  
- Required for deliverables needing `floor_slabs` and `walls_with_openings`.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `stitch_sheets` or `calibrate_mosaic` be omitted if `assembled_plan` is already provided? (Not ruled out by this instance.)  
- **Alternative Paths:** Might `trace_rooms` be bypassed if room boundaries are inferred from `wall_network`? (Not confirmed here.)  

**Evidence from Trajectory R16:**  
- Successful completion relied on `wall_network` (from `weld_endpoints`), `door_positions` (from `resolve_door_positions`), and `room_boundaries` (from `trace_rooms`) as prerequisites for floors and walls.  
- `calibrate_mosaic` and `build_wall_footprints` were not required in this instance, as `assembled_plan` and `wall_axes` were already present.  

**Note:** A single trajectory cannot confirm universal rules (e.g., "always run `trace_rooms` before floors"). Alternative dependencies may exist in other instances.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Wall Model Assembly Sequence

**Supported Rule:**  
To deliver `walls_with_openings`, the following sequence is required:  
1. **Extrude walls** (`extrude_walls`) to generate `wall_solids` from `wall_network` or `wall_footprints`.  
2. **Resolve door positions** (`resolve_door_positions`) to obtain `door_positions` from the plan.  
3. **Cut openings** (`cut_openings`) using `wall_solids` and `door_positions` to produce `walls_with_openings`.  

**Applicability:**  
- Observed in trajectory R17: The attempt to publish failed because `walls_with_openings` was not in the inventory. The available outputs included `assembled_plan` and `wall_axes`, but not `wall_solids` or `door_positions`, which are prerequisites for cutting openings.  
- The starting stock included `east_metric` and `source_sheets`, but no wall-related outputs (e.g., `wall_footprints`, `wall_network`).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `wall_footprints` could be derived from `assembled_plan` or `wall_axes` without explicit processing (e.g., via `trace_rooms` or `weld_endpoints`).  
- **Ruled Out:** Direct generation of `walls_with_openings` without first creating `wall_solids` (as `cut_openings` requires this input).  

**Alternative Explanations Preserved:**  
- The missing `wall_footprints` or `wall_network` might have been generated by unexecuted tools (e.g., `build_wall_footprints`, `weld_endpoints`).  
- The `assembled_plan` might implicitly contain wall geometry, but no tool in the inventory directly maps it to `wall_solids`.  

**Trajectory Evidence:**  
- R17 failed at step 4 (`publish`) due to missing `walls_with_openings`. Available outputs included `assembled_plan` and `wall_axes` but not `wall_solids` or `door_positions`.  
- No prior execution of `extrude_walls`, `resolve_door_positions`, or `cut_openings` was recorded.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Floor and Wall Construction with Openings

**Supported Rules:**  
- **Observations establish** that building floor slabs (`build_floor_slabs`) and generating walls with scheduled openings (`cut_openings` after `extrude_walls` and `resolve_door_positions`) are critical for delivering the complete model. The successful publication in trajectory **R18** confirms these steps were necessary when starting from `assembled_plan`, `wall_network`, and `room_boundaries`.  

**Applicability:**  
- This sequence applies when the starting inventory includes `assembled_plan`, `wall_network`, and `room_boundaries` (as in R18). The steps reuse existing outputs (`wall_axes`, `split_axes`) without reprocessing them.  

**Unresolved Cases:**  
- **Untested possibility:** Could `build_wall_footprints` be omitted if `wall_network` already encodes footprint data? The evidence does not rule this out.  
- **Alternative explanations:** The order of `resolve_door_positions` and `extrude_walls` might be flexible, but R18’s success does not confirm this.  

**Cited Evidence:**  
- Trajectory **R18** shows `build_floor_slabs`, `extrude_walls`, `resolve_door_positions`, and `cut_openings` were required to achieve `walls_with_openings` and `floor_slabs` for publication.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Assemble Plan and Process Axes for Structural Base

**Supported Rules**  
1. **Calibration and Assembly**: Calibrating east/west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching them into an assembled plan (`stitch_sheets`) is required to establish a common reference frame for structural elements (Observed in R19 steps 1–2).  
2. **Axis Extraction and Splitting**: Extracting wall axes (`extract_wall_axes`) and splitting intersections (`split_intersections`) produces `split_axes`, a prerequisite for defining wall networks (Observed in R19 steps 3–4).  

**Applicability**  
- These steps are necessary to prepare the structural layout but **do not suffice for final submission**. The `publish` attempt in R19 failed because critical outputs like `walls_with_openings` or `floor_slabs` were missing from the inventory.  

**Unresolved Cases**  
- **Untested Possibility**: The trajectory does not confirm whether `split_axes` must be followed by `weld_endpoints` to form a `wall_network` before extruding walls (`extrude_walls`).  
- **Evidence-Ruled-Out Possibility**: The failure of `publish` in R19 rules out the assumption that `assembled_plan` + `split_axes` alone meet the `complete_model` requirements.  

**Alternative Explanations**  
- The missing `floor_slabs` and `walls_with_openings` suggest that post-axis processing (e.g., `extrude_walls`, `cut_openings`, `build_floor_slabs`) is required but untested in this trajectory.  

**Cited Observations**  
- R19: `publish` rejected despite `assembled_plan` and `split_axes` being present, confirming incomplete artifact inventory.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Room Floor Slab Generation Workflow

**Supported Rule:**  
When delivering floor slabs for enclosed rooms (`floor_slabs`), the required sequence is:  
1. **`weld_endpoints`** (to generate `wall_network` from existing `wall_axes`/`split_axes`).  
2. **`trace_rooms`** (to derive `room_boundaries` from `wall_network`).  
3. **`build_floor_slabs`** (to produce `floor_slabs` using `room_boundaries`).  

**Applicability:**  
This workflow applies when `assembled_plan`, `wall_axes`, and `split_axes` are present in `starting_stock` (as in trajectory **R20**). The `inspect` tool confirms prior processing of `wall_axes`/`split_axes` via `episode_completed_operations`.

**Unresolved Cases:**  
- **Untested Possibility:** Could `weld_endpoints` bypass `split_axes` if `wall_axes` are already topologically complete?  
- **Evidence-Ruled-Out Case:** Repeating `build_floor_slabs` after submission voids the candidate (trajectory R20’s final step confirms `publish` is valid only when `floor_slabs` is newly generated).  

**Alternative Explanations:**  
Other workflows (e.g., using `extract_wall_axes` → `split_intersections` → `weld_endpoints`) might achieve the same outcome but were not tested here.  

**Cited Trajectory:** R20 (observed `available_outputs` after each step).
</trajectory_skill>