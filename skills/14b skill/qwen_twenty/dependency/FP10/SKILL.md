<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution Workflow

**Supported Rule:**  
To deliver door positions in model coordinates, the workflow requires:  
1. Calibrating the assembled plan (`calibrate_mosaic`) to establish metric references.  
2. Extracting wall axes (`extract_wall_axes`) from the calibrated plan.  
3. Splitting axes at intersections (`split_intersections`) to refine wall geometry.  
4. Welding coincident endpoints into a connected wall network (`weld_endpoints`).  
5. Resolving door positions (`resolve_door_positions`) using the finalized wall network.  

**Applicability:**  
This sequence was successful in **trajectory R01** (observed in steps 1–5). The `door_positions` output was confirmed as available after step 5, enabling submission via `publish`.  

**Unresolved Cases:**  
- **Untested Possibility:** Could door positions be resolved without calibrating the mosaic (e.g., using raw `assembled_plan` or fragment calibrations like `calibrate_east_sheet`/`calibrate_west_sheet`)?  
- **Evidence-Ruled-Out Case:** Building wall footprints (`build_wall_footprints`) or extruding walls (`extrude_walls`) were unnecessary here, as the wall network was derived directly from axes processing.  

**Alternative Explanations:**  
The success of this workflow depends on the `assembled_plan` being fully calibrated and the wall axes being topologically complete. Other trajectories might require fragment-level calibrations or different axis-splitting strategies if intersections are undefined.  

**Cited Observations:**  
- Trajectory R01 steps 1–5 confirm the sequence `calibrate_mosaic → extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions` produces valid `door_positions`.  
- The `wall_network` (produced by `weld_endpoints`) is a prerequisite for `resolve_door_positions`, per step 5.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: **Cut Openings in Wall Solids After Extrusion**

**Supported Rules and Observations**  
- **Required Output**: `walls_with_openings` depends on `cut_openings`, which requires `wall_solids` (produced by `extrude_walls`) and `door_positions` (produced by `resolve_door_positions`).  
- **Trajectory R02** executed `extrude_walls` (step 7) and `resolve_door_positions` (step 3), but **did not invoke `cut_openings`** before attempting submission. This omission explains the `publication_rejected` outcome, as `walls_with_openings` was not in the inventory.  
- **Confirmed Inventory** after step 7 included `wall_solids` and `door_positions`, making `cut_openings` the next logical step.  

**Untested Possibility vs. Evidence-Ruled-Out Cases**  
- **Evidence Rules Out**: Submitting without `cut_openings` (as observed in R02) fails to meet the required output.  
- **Untested Possibility**: Alternative sequences (e.g., reordering `resolve_door_positions` after `extrude_walls`) are not validated here but remain permissible under the task’s flexibility to reorder independent operations.  

**Applicability**  
This rule applies when `wall_solids` and `door_positions` are confirmed, and `cut_openings` is the missing step to achieve `walls_with_openings`. Prior steps like `split_intersections`, `weld_endpoints`, and `trace_rooms` are contextually relevant but not strictly required for this specific deliverable.  

**Cited Trajectory**  
- R02: Steps 1–7 completed `extrude_walls` and `resolve_door_positions`, but `cut_openings` was unexecuted, leading to failed submission.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: **Room Floor Slab Generation Workflow**

**Supported Rules:**  
- To deliver `floor_slabs`, process `wall_axes` through `split_intersections` → `weld_endpoints` → `trace_rooms` to generate `room_boundaries` and `wall_network` as prerequisites.  
- `build_floor_slabs` requires `room_boundaries` and `wall_network` (confirmed via trajectory **R03**, steps 3–4).  

**Applicability:**  
- This sequence applies when starting with `assembled_plan`, `wall_axes`, and `source_sheets` (as in R03's starting_stock).  
- `split_intersections` and `weld_endpoints` are mandatory for structuring walls and rooms in this context.  

**Unresolved Cases:**  
- **Untested possibility:** Could `trace_rooms` be bypassed if `room_boundaries` are already present? (Not ruled out by evidence.)  
- **Evidence rules out:** Skipping `split_intersections` or `weld_endpoints` (R03’s steps 1–2 were required to produce `wall_network`, which `build_floor_slabs` depends on).  

**Trajectory Basis:**  
- **R03** confirms the workflow: `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish`.  
- Observations show `room_boundaries` and `wall_network` are critical for `floor_slabs` (step 4 output).  

**Alternative Explanations Preserved:**  
- Other paths (e.g., using `metric_mosaic` directly) are not tested here.  
- The role of `assembled_plan` and `source_sheets` in this workflow remains unexplored.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: **Complete Model Requirements**

**Supported Rule:**  
To deliver the `complete_model`, both `walls_with_openings` **and** `floor_slabs` must be present in the confirmed inventory. The trajectory shows that `walls_with_openings` were successfully generated (step 6), but `floor_slabs` were never produced, leading to the `publish` rejection. This establishes that the deliverable requires **both components**.

**Applicability:**  
- **Required Outputs:** The `complete_model` target explicitly demands room floors and walls with door openings. The absence of `floor_slabs` in the final inventory (observed in step 7) directly caused the failed submission.  
- **Processing Order:** The trajectory followed a logical sequence for walls (weld → extrude → cut), but `build_floor_slabs` was never invoked. This suggests that floor slab generation is an independent, required step not tied to wall processing.

**Unresolved Cases:**  
- **Untested Possibility:** Could `build_floor_slabs` have been executed earlier (e.g., before wall operations)? The evidence does not rule this out, but the starting_stock did not include `floor_slabs`, and the trajectory did not attempt this step.  
- **Alternative Explanations:** The failure might also depend on missing dependencies for `build_floor_slabs` (e.g., uncalibrated metrics or unresolved room boundaries). However, the trajectory’s `room_boundaries` were confirmed (step 3), which could theoretically support floor slab generation.

**Observations Cited:**  
- Trajectory **R04** step 7: `publish` failed despite `walls_with_openings` being present, confirming the missing `floor_slabs` as a critical barrier.  
- Starting_stock included `assembled_plan` and `split_axes` but not `floor_slabs`, indicating the need for explicit `build_floor_slabs` processing.  

**Actionable Insight:**  
Future tasks must prioritize generating `floor_slabs` **after** confirming all wall-related outputs (e.g., `walls_with_openings`) to meet the `complete_model` requirement.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Opening Preparation Workflow

**Supported Rules:**  
- To deliver `walls_with_openings`, first generate `wall_solids` via `extrude_walls` after creating `wall_footprints` with `build_wall_footprints`.  
- Use `cut_openings` immediately after `wall_solids` is available to finalize the openings.  

**Applicability:**  
- This sequence is valid when `wall_footprints` (from starting_stock) can be extruded into `wall_solids`, and `door_positions` (from starting_stock) are already resolved for scheduled openings.  

**Observations from Trajectory R05:**  
- `build_wall_footprints` → `extrude_walls` → `cut_openings` successfully produced `walls_with_openings` (confirmed in step 3 observation).  
- The starting_stock included `door_positions`, ensuring `cut_openings` had valid input for scheduled openings.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** Reordering `extrude_walls` before `build_wall_footprints` (as `wall_footprints` is a prerequisite for `extrude_walls`).  
- **Untested:** Whether alternative tools (e.g., `weld_endpoints` or `split_intersections`) could influence this workflow if `wall_network` or `split_axes` were modified.  

**Note:** This rule is provisional; other valid sequences may exist depending on starting_stock contents or tool dependencies not observed here.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Room Floor Slab Construction

**Supported Rule:**  
To generate `floor_slabs`, the system must first execute `trace_rooms` to produce `room_boundaries`. This is required because the trajectory failed at `publish` due to missing `floor_slabs`, and `room_boundaries` were never generated in the observed steps (trajectory R06). The available outputs after step 3 included `wall_network` but not `room_boundaries`, indicating that `trace_rooms` was not completed before attempting to build slabs.

**Applicability:**  
This rule applies when the target deliverable is `floor_slabs` and the starting stock includes `assembled_plan` (as in R06). The absence of `room_boundaries` in the inventory directly prevents `build_floor_slabs` from being executed, as inferred from the rejected publication attempt.

**Unresolved Cases:**  
- Whether `wall_network` alone could substitute for `room_boundaries` in `build_floor_slabs` (untested in this trajectory).  
- If `trace_rooms` is optional when `assembled_plan` already encodes room boundaries (not confirmed here).  

**Evidence:**  
- Trajectory R06: `trace_rooms` was never called, and `room_boundaries` were absent when `publish` was attempted.  
- The system’s rejection of `publish` confirms that `floor_slabs` were not in the inventory, ruling out the possibility of building slabs without `room_boundaries`.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Resolve Door Positions After Wall Network Construction

**Supported Rule:**  
To generate the required `door_positions` output, the `resolve_door_positions` tool must be executed **after** the `wall_network` is confirmed in the inventory. This is inferred from the trajectory where `wall_network` was produced in step 2 (via `weld_endpoints`), but `resolve_door_positions` was never called, leading to a failed submission attempt when `door_positions` were missing.

**Applicability:**  
- **Prerequisite:** `wall_network` must be in the inventory (produced by `weld_endpoints` or equivalent).  
- **Action:** Execute `resolve_door_positions` to generate `door_positions`.  
- **Outcome:** `door_positions` becomes available for submission via `publish`.

**Unresolved Cases:**  
- The trajectory does not confirm whether `resolve_door_positions` requires additional inputs (e.g., `wall_solids`, `room_boundaries`) beyond `wall_network`.  
- Alternative paths (e.g., using `extrude_walls` → `cut_openings` → `resolve_door_positions`) remain untested.  

**Evidence:**  
- Trajectory **R07** failed submission because `door_positions` were absent despite `wall_network` being available.  
- No prior execution of `resolve_door_positions` is recorded in the steps.  

**Alternative Explanations:**  
- The tool `resolve_door_positions` might depend on `wall_solids` (produced by `extrude_walls`), which was not used in this trajectory.  
- The `door_positions` output might also require calibration data (e.g., `metric_mosaic`), but this is speculative.  

**Conclusion:**  
The trajectory establishes that `resolve_door_positions` is necessary for `door_positions`, but its full input dependencies remain unverified. Future tasks should prioritize calling `resolve_door_positions` after confirming `wall_network` to avoid submission failure.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Wall Model Assembly Sequence

**Supported Rules:**
- **Post-Weld Endpoint Processing:** After obtaining `wall_network` (via `weld_endpoints`), the next step must be `extrude_walls` to generate `wall_solids`, not `build_wall_footprints`. The attempt to use `build_wall_footprints` in trajectory R08 caused irreversible failure, confirming this invalid transition.
- **Calibration Dependency:** Calibrating the assembled drawing (`calibrate_mosaic`) is required before extracting wall axes (`extract_wall_axes`). This is evident from R08's successful sequence: `stitch_sheets` → `calibrate_mosaic` → `extract_wall_axes`.
- **Opening Cutting Prerequisites:** To cut openings (`cut_openings`), both `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) are required. These steps were untested in R08 but inferred as necessary for the final `walls_with_openings` output.

**Unresolved Cases:**
- **Fragment Calibration Necessity:** Whether `calibrate_east_sheet`/`calibrate_west_sheet` is redundant when `calibrate_mosaic` is used remains untested. The evidence does not rule out their necessity in other configurations.
- **Alternative Paths to `wall_solids`:** No evidence confirms if `build_wall_footprints` could ever produce `wall_solids` (the tool's description implies it produces `wall_footprints`, not `wall_solids`).

**Applicability:**
This skill applies to tasks requiring `walls_with_openings` when starting from fragmented sheets. Prioritize `stitch_sheets` → `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`. Avoid `build_wall_footprints` after `wall_network`.

**Cited Trajectory:**
- R08: Failed attempt to use `build_wall_footprints` after `wall_network` (step 6).
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Wall Processing Required for Complete Model

**Observations from Trajectory R09:**  
- The trajectory successfully generated `floor_slabs` (via `build_floor_slabs`) and intermediate wall data (`wall_network`, `door_positions`), but publication failed.  
- The `complete_model` target requires "room floors and walls with all scheduled door openings."  
- The inventory at submission lacked `walls_with_openings`, which is produced by `cut_openings` (dependent on `extrude_walls` → `wall_solids`).  

**Supported Rule:**  
To fulfill the `complete_model` deliverable, **walls with openings** (`walls_with_openings`) must be generated via the sequence:  
`extrude_walls` (→ `wall_solids`) → `resolve_door_positions` (→ `door_positions`) → `cut_openings` (→ `walls_with_openings`).  

**Applicability:**  
- This rule applies when the starting_stock includes `assembled_plan` (as in R09) but lacks `walls_with_openings`.  
- The failure to publish in R09 confirms that omitting `extrude_walls`/`cut_openings` invalidates the deliverable.  

**Unresolved Cases:**  
- No evidence rules out alternative paths (e.g., `build_wall_footprints` → `cut_openings`).  
- The necessity of `trace_rooms` or `room_boundaries` for wall processing remains untested.  

**Caveat:**  
A single trajectory cannot confirm this as an *always* rule. Other instances might bypass `extrude_walls` via different toolchains (e.g., direct generation of `wall_solids`).
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Model Assembly Workflow

**Observed Rule**:  
To deliver a complete floor-plan model with rooms, floors, and walls with scheduled door openings, the following sequence is effective:  
1. **Resolve door positions** (`resolve_door_positions`) to locate openings.  
2. **Trace rooms** (`trace_rooms`) to define boundaries.  
3. **Build floor slabs** (`build_floor_slabs`) and **construct wall footprints** (`build_wall_footprints`) for foundational elements.  
4. **Extrude walls** (`extrude_walls`) to create full-height solids.  
5. **Cut openings** (`cut_openings`) using prelocated door positions.  
6. **Publish** (`publish`) when all required outputs (e.g., `floor_slabs`, `walls_with_openings`) are confirmed.  

**Applicability**:  
- This sequence worked in trajectory **R10** with starting stock including `assembled_plan`, `wall_network`, and `split_axes`.  
- Assumes `resolve_door_positions` must precede `cut_openings` to ensure openings align with model coordinates.  

**Unresolved Cases**:  
- **Untested possibilities**: Could `trace_rooms` be deferred until after `extrude_walls`? Is `build_wall_footprints` redundant if `wall_network` is already present?  
- **Ruled out**: Reusing `metric_mosaic` or `assembled_plan` directly for publication was unnecessary here, as the deliverable required physical model components (`floor_slabs`, `walls_with_openings`).  

**Note**: This workflow is provisional. Alternative sequences (e.g., reordering `trace_rooms` or `build_wall_footprints`) may exist and require testing.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Room Floor Slab Workflow

**Supported Rule**:  
To deliver `floor_slabs` for enclosed rooms, first generate `wall_network` via `weld_endpoints` and identify `room_boundaries` via `trace_rooms`. These prerequisites enable `build_floor_slabs` to execute successfully.  

**Applicability**:  
- **Observed Conditions**: In trajectory R11, `weld_endpoints` (producing `wall_network`) and `trace_rooms` (producing `room_boundaries`) were required before `build_floor_slabs` could generate `floor_slabs`. The starting inventory lacked `wall_network` and `room_boundaries`, necessitating these steps.  
- **Inventory Dependency**: If `wall_network` and `room_boundaries` are already present in `starting_stock`, `build_floor_slabs` may bypass prior steps.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: Whether `extrude_walls` or `build_wall_footprints` are redundant here (not executed in R11).  
- **Ruled Out**: No evidence supports that `calibrate_east_sheet`/`calibrate_west_sheet` are required for this task (they were not used in R11).  

**Unresolved Cases**:  
This single example does not confirm if alternative sequences (e.g., reordering `weld_endpoints` and `trace_rooms`) or additional steps (e.g., `split_intersections`) could also succeed.  

**Cited Trajectory**: R11 (steps 1–3).
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Wall Opening Workflow

**Supported Rule:**  
To deliver `walls_with_openings`, execute the sequence:  
1. `build_wall_footprints` (requires no prior output in this case)  
2. `extrude_walls` (requires `wall_footprints`)  
3. `cut_openings` (requires `wall_solids` from `extrude_walls`)  

**Applicability:**  
This sequence was confirmed in trajectory **R12** where:  
- `build_wall_footprints` generated `wall_footprints` (needed for `extrude_walls`).  
- `extrude_walls` produced `wall_solids` (needed for `cut_openings`).  
- `cut_openings` directly yielded the required `walls_with_openings`.  

**Observations:**  
- Starting stock included `assembled_plan`, `door_positions`, and `wall_network`, but `wall_footprints` was missing and needed explicit construction.  
- The workflow assumes `wall_footprints` is not pre-supplied; if it were available, `build_wall_footprints` could be skipped.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Could `trace_rooms` or `split_intersections` be omitted if `room_boundaries` or `split_axes` are already in starting stock? (Not evaluated here.)  
- **Ruled Out:** Reusing incomplete wall data (e.g., skipping `extrude_walls`) would fail to produce `wall_solids`, which is required for `cut_openings`.  

**Note:** This rule applies to this instance but may require adjustment if starting stock varies. Alternative paths (e.g., reusing existing `wall_solids`) remain untested.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Resolve Door Positions Before Publication

**Supported Rules:**  
- To deliver `door_positions`, the `resolve_door_positions` tool must be executed. This is the only tool producing `door_positions` (per tool definitions).  
- Publication fails if `door_positions` is not in the confirmed inventory (observed in trajectory R13, step 6).  

**Applicability:**  
- Required when the target deliverable is `door_positions`.  
- Must precede `publish` and cannot be inferred from other operations (e.g., `wall_network` or `assembled_plan` do not imply door positions).  

**Unresolved Cases:**  
- No evidence confirms whether `resolve_door_positions` depends on prior steps (e.g., `wall_solids` or `room_boundaries`).  
- Alternative paths untested: Could `door_positions` be derived from `metric_mosaic` or `split_axes`? (Tool definitions do not support this.)  

**Observations from R13:**  
- Attempted publication failed due to missing `door_positions` (trajectory R13, step 6).  
- `resolve_door_positions` was never invoked, ruling out its omission as a valid shortcut.  

**Untested Possibility:**  
- Whether `resolve_door_positions` requires `wall_solids` or `room_boundaries` as inputs (not confirmed by this trajectory).  

**Conclusion:**  
Always execute `resolve_door_positions` before publishing when `door_positions` is required. Do not assume dependencies on untested operations.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Trace Rooms First**: `trace_rooms` must precede floor and wall construction to define room boundaries (`room_boundaries`), which are required for `build_floor_slabs` and `build_wall_footprints`.  
2. **Sequential Wall Processing**:  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` (using `door_positions` from starting stock) to produce `walls_with_openings`.  
3. **Reuse Starting Stock**: Pre-existing `assembled_plan`, `metric_mosaic`, and `door_positions` are sufficient for door placement and calibration, avoiding redundant steps like `stitch_sheets` or recalibrating fragments.  
4. **Publish When Complete**: Submission requires all deliverables (`floor_slabs`, `walls_with_openings`, and confirmed `room_boundaries`) in inventory.  

**Applicability**  
- This sequence applies when starting stock includes `assembled_plan`, `door_positions`, and wall/network data (`wall_network`, `split_axes`).  
- Assumes no need for recalibration (`calibrate_east_sheet`, `calibrate_west_sheet`) or mosaic adjustment (`calibrate_mosaic`) due to pre-validated inputs.  

**Unresolved Cases**  
- **Untested Possibility**: Could `extrude_walls` be skipped if `wall_footprints` suffice for the deliverable?  
- **Evidence-Ruled Out**: No need for `stitch_sheets` or fragment calibration here, as `assembled_plan` is already provided.  

**Trajectory Reference**  
- **R14**: Confirmed `trace_rooms` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `cut_openings` → `publish` workflow succeeds with starting stock.  

**Alternative Explanations**  
- If `door_positions` were missing, `resolve_door_positions` would be required before `cut_openings`.  
- Other instances might require `split_intersections` or `weld_endpoints` if wall axes/networks are incomplete.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Floor Slab Production Workflow

**Supported Rule:**  
To deliver `floor_slabs` for enclosed rooms, execute `build_floor_slabs` **after** `trace_rooms` has generated `room_boundaries`. This ensures the room boundaries are defined before constructing floor slabs.

**Applicability:**  
- Observed in trajectory **R15** where `trace_rooms` (step 1) produced `room_boundaries`, but `build_floor_slabs` was never executed. The attempt to `publish` failed because `floor_slabs` were missing from the inventory.  
- The `starting_stock` already included `wall_network` and other derived outputs, but `floor_slabs` require explicit processing via `build_floor_slabs`.

**Unresolved Cases:**  
- No evidence confirms whether `build_floor_slabs` depends on other outputs (e.g., `wall_solids` or `wall_footprints`). Alternative workflows (e.g., reordering steps) remain untested.  
- The failure in R15 does not rule out scenarios where `build_floor_slabs` might be redundant if `room_boundaries` are already implicitly defined by other operations.

**Key Constraints:**  
- `build_floor_slabs` must be executed **before** `publish` to satisfy the required output `floor_slabs`.  
- Repeating or skipping `build_floor_slabs` would void the candidate (per public rules).  

**Cited Observations:**  
- Trajectory R15: `publish` failed due to missing `floor_slabs` despite `room_boundaries` being present.  
- `build_floor_slabs` is the **only** tool producing `floor_slabs` (per tool definitions).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Wall Model Assembly

**Supported Rules:**
- To deliver `walls_with_openings`, the sequence **`extrude_walls` → `cut_openings`** is required after establishing `wall_network` and `door_positions`.  
- `build_wall_footprints` alone is insufficient for final wall solids; `extrude_walls` must be used to generate `wall_solids` (confirmed by rejected publication in R16, where `walls_with_openings` was absent despite `wall_footprints`).  
- `resolve_door_positions` must precede `cut_openings` to align openings with model coordinates (observed in R16 steps 4–8).  

**Applicability:**  
This applies to work orders targeting `walls_with_openings` when `wall_network` and `door_positions` are confirmed.  

**Unresolved Cases:**  
- Alternative paths (e.g., bypassing `extrude_walls` via direct modification of `wall_footprints`) are untested.  
- Whether `metric_mosaic` or `assembled_plan` influences `cut_openings` remains unspecified.  

**Cited Evidence:**  
- Trajectory R16: Publication failed due to missing `walls_with_openings`, despite completing `build_wall_footprints` (step 7).  
- `extrude_walls` and `cut_openings` were not executed in R16, confirming their necessity for the deliverable.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Cut Wall Openings After Extrusion for Complete Model**

**Supported Rules:**  
- **Applicability:** To deliver a `complete_model` requiring scheduled door openings, **`cut_openings`** must be executed **after** `extrude_walls` and **after** `resolve_door_positions` (which provides `door_positions`).  
- **Observations from Trajectory R17:**  
  - Steps up to `extrude_walls` (producing `wall_solids`) were completed successfully.  
  - `resolve_door_positions` was executed, yielding `door_positions`, but **`cut_openings`** was never called.  
  - The final `publish` failed, indicating the required `walls_with_openings` (output of `cut_openings`) was missing from the inventory.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Ruled Out:** The trajectory confirms that `cut_openings` is **required** for `complete_model` (as its absence caused publication failure).  
- **Untested:** Whether alternative sequences (e.g., reordering `cut_openings` earlier) could work—though the rules do not prohibit such reordering, the failure here suggests the step was omitted.  

**Alternative Explanations Preserved:**  
- The failure might also stem from missing dependencies for `cut_openings` (e.g., incomplete `wall_solids`), but the trajectory shows `wall_solids` was confirmed. Thus, the most direct missing link is the `cut_openings` step itself.  

**Actionable Insight:**  
Always execute `cut_openings` **after** `extrude_walls` and **after** `resolve_door_positions` when `walls_with_openings` is required for submission.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Wall Opening Workflow**

**Supported Rule:**  
To deliver `walls_with_openings`, the sequence **build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings** is effective. Observations from trajectory **R18** confirm that this chain produces the required output when starting from `assembled_plan` and `wall_network` in the inventory. 

**Applicability:**  
This rule applies when the starting stock includes `assembled_plan`, `wall_network`, and other foundational elements (e.g., `split_axes`, `room_boundaries`). The steps reuse existing outputs (e.g., `wall_axes` from starting_stock) and avoid redundant processing.

**Unresolved Cases:**  
- **Untested Possibility:** Could `resolve_door_positions` be omitted if openings are pre-defined in `assembled_plan`?  
- **Evidence-Ruled-Out Case:** Attempting `cut_openings` without prior `resolve_door_positions` would fail, as `door_positions` is a required input for `cut_openings` (per trajectory R18's step 4).  

**Alternative Explanations:**  
Other sequences (e.g., reordering `extrude_walls` and `resolve_door_positions`) might work if `door_positions` can be derived independently. However, R18’s success depends on resolving positions before cutting.  

**Cited Trajectory:** R18 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Sequence for Structural Components**:  
   - *Build floor slabs* (requires `room_boundaries` from starting stock) must precede wall operations.  
   - *Extrude walls* (requires `wall_network` from starting stock) generates `wall_solids`, which are prerequisites for *cut_openings*.  
   - *Resolve_door_positions* must occur before *cut_openings* to ensure openings align with model coordinates.  

2. **Inventory Dependencies**:  
   - `assembled_plan` and `metric_mosaic` (from starting stock) are non-consumable artifacts; their presence confirms calibration and assembly are complete.  
   - `wall_footprints` (produced by *build_wall_footprints*) are intermediate but not required for final submission.  

**Applicability**  
- Trajectory **R19** succeeded by executing:  
  `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
- All required outputs (`floor_slabs`, `walls_with_openings`) were confirmed in the final inventory before submission.  

**Unresolved Cases**  
- **Untested Possibility**: Could `split_axes` or `trace_rooms` (available in starting stock) have been reused to validate room boundaries pre-floor slab construction?  
- **Ruled Out**: No evidence supports reordering `extrude_walls` before `build_wall_footprints` (trajectory R19’s success depends on `wall_network` from starting stock, implying footprints are foundational).  

**Alternative Explanations**  
- The success might depend on hidden constraints (e.g., `wall_network` implicitly requiring `wall_axes` from starting stock).  
- `resolve_door_positions` could theoretically precede `extrude_walls`, but this trajectory’s steps suggest door positioning depends on finalized wall solids.  

**Cited Evidence**  
- Trajectory R19 steps 1–6, with final inventory confirming `walls_with_openings` and `floor_slabs` before `publish`.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
In this instance, the required deliverable (`complete_model`) depends on:  
1. **`build_floor_slabs`** to generate room floor slabs (observed in trajectory R20, step 1).  
2. **`build_wall_footprints`** to construct wall footprints (trajectory R20, step 2).  
3. **`extrude_walls`** to create full-height wall solids (trajectory R20, step 3).  
4. **`cut_openings`** to finalize wall solids with scheduled door openings (trajectory R20, step 4).  

**Applicability**  
These steps were necessary because the starting inventory lacked `floor_slabs` and `walls_with_openings`, which are critical for the `complete_model`. The existing inventory included preprocessed elements like `assembled_plan`, `wall_network`, and `door_positions`, allowing reuse of these artifacts without recalibrating fragments or re-extracting axes.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**: Calibration of fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or re-splitting axes (`split_intersections`) was not required here, as `assembled_plan` and `split_axes` were already present. However, these steps might be necessary in cases where fragment alignment or axis integrity is unverified.  
- **Ruled Out**: Repeating prior operations (e.g., re-running `trace_rooms` or `weld_endpoints`) was unnecessary, as the starting inventory already included `room_boundaries` and `wall_network`. Repeating these would void the candidate.  

**Unresolved Cases**  
This trajectory does not confirm whether `metric_mosaic` or `east_metric`/`west_metric` are strictly required for publication, as they were present in the starting stock but unused. Alternative paths involving calibration or reassembly remain plausible in other contexts.  

**Cited Trajectory**  
- R20: Steps 1–4 confirm the sequence `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `cut_openings` as valid for completing the model.
</trajectory_skill>