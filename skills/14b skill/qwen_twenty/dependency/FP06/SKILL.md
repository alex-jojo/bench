<trajectory_skill id="R01">


### Provisional Skill: Door Position Workflow

**Supported Rule**:  
To deliver door positions in model coordinates (`door_positions`), the following sequence is required:  
1. **Calibrate the assembled drawing** (`calibrate_mosaic`) to establish a metric reference.  
2. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
3. **Split axes at intersections** (`split_intersections`) to refine geometry.  
4. **Weld endpoints into a wall network** (`weld_endpoints`) to form coherent walls.  
5. **Resolve door positions** (`resolve_door_positions`) using the processed geometry.  
6. **Publish** once `door_positions` is confirmed in inventory.  

**Applicability**:  
This sequence was successful in trajectory **R01** (observed in steps 1–6). The starting inventory included `assembled_plan` and `source_sheets`, which bypassed earlier steps like `stitch_sheets`. The required output `door_positions` was achieved by chaining geometric processing tools.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `calibrate_east_sheet`/`calibrate_west_sheet` replace `calibrate_mosaic` if fragments were unaligned?  
- **Evidence-Ruled Out**: Reusing `wall_footprints` or `floor_slabs` was unnecessary here, as the task focused on door positioning, not structural modeling.  

**Alternative Explanations**:  
The order of `split_intersections` and `weld_endpoints` might be flexible if wall networks are already topologically complete. However, this trajectory confirms the listed sequence as valid.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Floor Slab Generation Workflow

**Supported Rules**  
For tasks requiring `floor_slabs` delivery:  
1. **Wall Network Construction**:  
   - Extract wall axes (`extract_wall_axes`) → split intersections (`split_intersections`) → weld endpoints (`weld_endpoints`) to form a connected wall network (`wall_network`).  
   - *Observation R02*: These steps enabled `wall_footprints` creation (Step 4) and subsequent room boundary identification (Step 5).  

2. **Room Boundary Dependency**:  
   - `trace_rooms` requires `wall_network` and `assembled_plan` (from starting_stock).  
   - *Observation R02*: `room_boundaries` were generated after `wall_network` (Step 5), enabling `build_floor_slabs` (Step 6).  

3. **Submission Triggers**:  
   - `publish` succeeds only when `floor_slabs` and all prerequisite outputs (e.g., `room_boundaries`, `wall_footprints`) are confirmed.  
   - *Observation R02*: Submission (Step 7) occurred after `floor_slabs` were explicitly listed in `available_outputs`.  

**Unresolved Cases**  
- **Untested Alternatives**:  
  - Could `calibrate_east_sheet`/`calibrate_west_sheet` be bypassed if `metric_mosaic` (from starting_stock) already provides sufficient calibration?  
  - *Evidence*: Trajectory R02 did not use these tools, but starting_stock included `metric_mosaic` (produced by `calibrate_mosaic`).  

- **Ruled-Out Possibilities**:  
  - Repeating prior operations (e.g., re-running `extract_wall_axes`) is invalid and voids the candidate.  
  - *Evidence*: Trajectory R02’s steps never reused completed operations, adhering to single-use rules.  

**Applicability**  
This workflow applies to tasks where `assembled_plan` and `metric_mosaic` are preloaded, and `floor_slabs` are the target. Alternative paths (e.g., recalibrating fragments) remain untested but are not contradicted by this evidence.  

**Trajectory Reference**  
- *R02*: Confirmed dependencies: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs` → `publish`.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: **Build Floor Slabs for Complete Model Delivery**

**Observations from Trajectory R03**  
- The work order required a `complete_model` combining **room floors** and **walls with door openings**.  
- The trajectory executed wall-related steps (`extract_wall_axes`, `extrude_walls`, `cut_openings`) but **never invoked `build_floor_slabs`**.  
- At publication, the inventory included `walls_with_openings` but **not `floor_slabs`**, and the deliverable was rejected (`publication_rejected`).  

**Supported Rule**  
- To satisfy a `complete_model` target requiring **room floors**, the `build_floor_slabs` operation must be completed **before submission**.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Ruled out**: The deliverable cannot be accepted without `floor_slabs` (evidenced by R03’s rejection despite walls being complete).  
- **Untested**: Whether alternative outputs (e.g., reusing `assembled_plan` for floors) could fulfill the requirement—this trajectory did not explore such paths.  

**Applicability**  
- This rule applies when the target explicitly requires **room floors** (as in this case). If the target were walls-only, `build_floor_slabs` might be unnecessary.  

**Unresolved Cases**  
- No evidence confirms whether `floor_slabs` is always required for `complete_model` (single example cannot establish an "always" rule). Alternative workflows (e.g., deriving floors from `assembled_plan`) remain untested.  

Cite: Trajectory R03 (steps 1–8, outcome `task_success: false`).
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: **Wall Opening Preparation Workflow**

**Supported Rule**:  
To deliver `walls_with_openings`, the sequence **extrude_walls → cut_openings** is required. This is inferred from the failure to submit in trajectory R04, where `walls_with_openings` was absent despite completing `resolve_door_positions` (producing `door_positions`) and `trace_rooms` (producing `room_boundaries`). These steps did not contribute to the required output, confirming they are not part of the critical path for `walls_with_openings`.

**Applicability**:  
- **Required Operations**:  
  - `extrude_walls` (produces `wall_solids`) must precede `cut_openings` (produces `walls_with_openings`).  
  - `resolve_door_positions` is unnecessary for this deliverable (observed in R04, where it earned a reward but did not enable submission).  

- **Untested Possibility**:  
  The trajectory does not confirm whether `extrude_walls` alone (without `cut_openings`) would produce a valid intermediate state.  

- **Evidence-Ruled-Out Cases**:  
  - Building floor slabs (`build_floor_slabs`) or tracing rooms (`trace_rooms`) are not required for `walls_with_openings` (observed in R04, where these steps did not enable submission).  

**Unresolved Cases**:  
- Whether `wall_footprints` or `wall_network` (present in starting_stock) are prerequisites for `extrude_walls` remains untested.  
- The role of `split_axes` or `wall_axes` in enabling `extrude_walls` is not clarified by this trajectory.  

**Cited Trajectory**: R04 (outcome: `task_success`: false, missing `walls_with_openings`).
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Model Construction Workflow

**Supported Rule:**  
To deliver `walls_with_openings`, the following sequence is required:  
1. **Extract wall axes** (`extract_wall_axes`) from the assembled plan.  
2. **Split axes at intersections** (`split_intersections`) to define wall segments.  
3. **Weld endpoints** (`weld_endpoints`) to form a connected wall network.  
4. **Build wall footprints** (`build_wall_footprints`) from the network.  
5. **Extrude walls** (`extrude_walls`) to create full-height solids.  
6. **Resolve door positions** (`resolve_door_positions`) using the extruded walls.  
7. **Cut openings** (`cut_openings`) in the wall solids to finalize `walls_with_openings`.  

**Observations from Trajectory R05:**  
- Starting inventory included `assembled_plan`, so `stitch_sheets` and calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`) were unnecessary.  
- All steps from `extract_wall_axes` to `cut_openings` were executed in order, confirming dependencies.  
- Submission via `publish` succeeded only after `walls_with_openings` was confirmed in inventory.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** Calibration of fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) was unnecessary because `metric_mosaic` and `assembled_plan` were already provided.  
- **Untested:** Whether `split_intersections` and `weld_endpoints` could be reordered or optimized (e.g., using `wall_axes` directly without splitting).  

**Alternative Explanations:**  
- The success might depend on the `assembled_plan` being pre-calibrated, bypassing fragment-level calibration.  
- `resolve_door_positions` could theoretically precede `extrude_walls` if door coordinates are independent of wall height, but the trajectory confirms the observed order.  

**Applicability:**  
This rule applies to tasks requiring `walls_with_openings` when `assembled_plan` is already available. Adjustments may be needed if fragment calibration is required.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Resolve Door Positions After Wall Extrusion

**Supported Rule**:  
To deliver door positions in model coordinates, the `resolve_door_positions` tool must be executed **after** generating `wall_solids` via `extrude_walls`. This ensures door positions are computed relative to fully extruded wall geometry.

**Applicability**:  
- Observed in trajectory **R06**: The team extruded walls (`extrude_walls`) but **omitted** `resolve_door_positions`, leading to a failed publication. The required output `door_positions` was never generated.  
- The `resolve_door_positions` tool is the **only** producer of `door_positions` (per tool definitions), making it a necessary step for task success.

**Unresolved Cases**:  
- No evidence confirms whether `resolve_door_positions` depends on other intermediate steps (e.g., `wall_network` or `wall_axes`). Alternative paths (e.g., using `wall_footprints` instead of `wall_solids`) remain untested.  
- The failure in R06 does not rule out scenarios where `resolve_door_positions` might fail independently of prior steps (e.g., invalid input geometry).

**Key Observations**:  
- Trajectory R06’s publication failed because `door_positions` was missing from `available_outputs` despite completing `extrude_walls`.  
- The `inspect` tool could have validated inventory before submission but was not used.  

**Actionable Insight**:  
Always execute `resolve_door_positions` immediately after `extrude_walls` to ensure `door_positions` is available for publication. Reorder steps if necessary to prioritize this dependency.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Floor Slab Construction Dependency

**Supported Rule**:  
To deliver `floor_slabs` for enclosed rooms, the `build_floor_slabs` operation must be executed **after** `wall_network` and `wall_footprints` are confirmed in the inventory. This is inferred from the trajectory where `build_wall_footprints` (producing `wall_footprints`) and `weld_endpoints` (producing `wall_network`) were completed, but `build_floor_slabs` was omitted, leading to a failed publication.

**Applicability**:  
- **Required Prerequisites**:  
  - `wall_network` (from `weld_endpoints`)  
  - `wall_footprints` (from `build_wall_footprints`)  
  - `room_boundaries` (implied by `trace_rooms`, though untested in this trajectory)  

- **Critical Missing Step**:  
  The trajectory failed because `build_floor_slabs` was never called, despite `wall_footprints` and `wall_network` being present. This confirms that `build_floor_slabs` is a required operation for the deliverable `floor_slabs`.

**Unresolved Cases**:  
- Whether `room_boundaries` (from `trace_rooms`) is a prerequisite for `build_floor_slabs` remains untested. The evidence does not rule out this dependency, as `trace_rooms` was not executed in this trajectory.  
- The role of `split_axes` (from `split_intersections`) in enabling `build_floor_slabs` is unclear but not ruled out.

**Observations from Trajectory R07**:  
- `publish` failed because `floor_slabs` was not in the inventory.  
- `build_floor_slabs` was never invoked, even though its prerequisites (`wall_network`, `wall_footprints`) were present.  
- The starting stock included `assembled_plan` and `metric_mosaic`, but these were not used in the steps leading to the failed delivery.  

**Alternative Explanations**:  
- If `trace_rooms` is required to define room boundaries before `build_floor_slabs`, its omission could also explain the failure. However, this is speculative and not confirmed by the trajectory.  

**Actionable Insight**:  
Always invoke `build_floor_slabs` after confirming `wall_network` and `wall_footprints` are in the inventory, and ensure `room_boundaries` (via `trace_rooms`) is completed if required.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Wall Model Construction Workflow

**Supported Rules:**
- **Stitching & Calibration:** `stitch_sheets` (to combine fragments) and `calibrate_mosaic` (to align the plan) are required prerequisites for geometric processing. Observed in trajectory **R08** (steps 1–2), these steps successfully produced `assembled_plan` and `metric_mosaic`.
- **Axis Network Preparation:** `extract_wall_axes` → `split_intersections` → `weld_endpoints` (steps 3–5 in R08) establishes a valid wall axis network (`wall_network`). This sequence is confirmed by the inventory updates and process_score increments.

**Applicability:**
- To achieve the target `walls_with_openings`, the required pipeline is:  
  `extrude_walls` (to generate `wall_solids`) → `resolve_door_positions` (to locate openings) → `cut_openings` (final output).  
  This sequence was **not executed** in R08, where `trace_rooms` (unrelated to openings) was attempted instead, causing a void.

**Unresolved Cases:**
- **Untested Possibility:** Whether `extrude_walls` depends on `wall_network` (produced in step 5 of R08). This dependency is inferred but not validated in the trajectory.
- **Evidence-Ruled-Out Path:** `trace_rooms` is irrelevant for `walls_with_openings`. Its failure in R08 confirms it is not part of the required workflow.

**Alternative Explanations:**  
The failure in R08 may stem from missing `extrude_walls` (requires `wall_network` from step 5) or incorrect ordering of operations. Future tasks should prioritize `extrude_walls` → `resolve_door_positions` → `cut_openings` after axis network completion.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules:**
1. **Wall Network Construction:**  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` establishes wall footprints.  
   - Observed in trajectory R09 (steps 1–3), these steps create `wall_network` and `wall_footprints`, required for subsequent wall operations.  

2. **Door Positioning Precedence:**  
   - `resolve_door_positions` must precede `cut_openings` to align openings with model coordinates.  
   - Trajectory R09 (step 4) confirms `door_positions` are generated before wall modification, but `cut_openings` was never executed.  

3. **Floor Slab Dependency:**  
   - `build_floor_slabs` requires `room_boundaries` (produced by `trace_rooms`).  
   - Trajectory R09 (step 5–6) validates this chain, but `floor_slabs` alone is insufficient for publication.  

**Applicability:**  
- To deliver `complete_model`, **`walls_with_openings`** (produced by `cut_openings`) is mandatory. Trajectory R09 failed publication despite `floor_slabs` because `cut_openings` was unexecuted.  
- `extrude_walls` (producing `wall_solids`) is likely a prerequisite for `cut_openings` (untested in this case).  

**Unresolved Cases:**  
- Whether `extrude_walls` is required before `cut_openings` (trajectory R09 did not test this).  
- Whether `metric_mosaic` or `assembled_plan` directly contributes to `complete_model` (their role remains unvalidated here).  

**Evidence-Ruled-Out Possibilities:**  
- `door_positions` alone (from `resolve_door_positions`) do not satisfy the "scheduled door openings" requirement; `cut_openings` is explicitly needed.  
- Reusing `wall_axes` from starting_stock without `split_intersections`/`weld_endpoints` is invalid (trajectory R09’s steps 1–3 confirm this chain).  

**Alternative Explanations:**  
- The publication failure might also stem from missing `wall_solids` (if `extrude_walls` is required).  
- `metric_mosaic` could be a red herring for this deliverable, as it was present in starting_stock but unused.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Model Completion Workflow

**Supported Rule:**  
To deliver a complete floor-plan model with rooms, floors, and door openings, perform the following sequence:  
1. **Resolve door positions** (`resolve_door_positions`) to locate openings in model coordinates.  
2. **Cut openings** (`cut_openings`) in wall solids to create `walls_with_openings`.  
3. **Trace rooms** (`trace_rooms`) to define `room_boundaries`.  
4. **Build floor slabs** (`build_floor_slabs`) to generate `floor_slabs`.  
5. **Publish** (`publish`) when all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are confirmed in inventory.  

**Observations from Trajectory R10:**  
- The initial inventory included `wall_solids`, `wall_network`, and `assembled_plan`, but `door_positions` and `room_boundaries` were missing.  
- Steps 1–4 filled these gaps, enabling submission.  
- The process score increased incrementally with each required operation, confirming their necessity for acceptance.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Alternative sequences (e.g., `trace_rooms` before `cut_openings`) or reuse of pre-existing `wall_footprints` for floor slabs.  
- **Ruled Out:** Repeating operations (e.g., re-running `extrude_walls`) or submitting without `walls_with_openings`/`room_boundaries` (as these would void the candidate).  

**Limitations:**  
This trajectory does not confirm whether `trace_rooms` depends on `wall_network` or if `build_floor_slabs` could be deferred. Future tasks should validate these dependencies.  

**Cited Trajectory:** R10 (successful outcome with `task_success: true`).
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Wall Model Assembly Sequence

**Established Dependencies**  
The trajectory confirms that to deliver `walls_with_openings`, the following sequence is required:  
1. **`split_intersections`** (processes `wall_axes` into `split_axes`)  
2. **`weld_endpoints`** (joins `split_axes` into `wall_network`)  
3. **`build_wall_footprints`** (creates `wall_footprints` from `wall_network`)  
4. **`extrude_walls`** (generates `wall_solids` from `wall_footprints`)  
5. **`resolve_door_positions`** (maps openings to `door_positions`)  
6. **`cut_openings`** (applies `door_positions` to `wall_solids`, producing `walls_with_openings`).  

**Observations**  
- Starting stock included `assembled_plan`, `metric_mosaic`, `source_sheets`, and `wall_axes`, indicating prior calibration and assembly.  
- Each step in the sequence added a required intermediate output to the inventory, enabling subsequent operations.  
- Submission via `publish` succeeded only after `walls_with_openings` was confirmed in the inventory.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**: Alternative orders (e.g., `extrude_walls` before `weld_endpoints`) or shortcuts (e.g., skipping `split_intersections` if `wall_axes` are already clean).  
- **Ruled Out**: Repeating prior steps (e.g., re-running `split_intersections`) or submitting before `walls_with_openings` was completed (as per the "single-use" rule).  

**Limitations**  
This trajectory shows one valid path, but other sequences or starting conditions might yield equivalent results. For example, `stitch_sheets` or `calibrate_mosaic` were not used here but could be relevant in other contexts. Always verify inventory completeness before submission.  

**Trajectory ID**: R11  
**Key Rule**: `walls_with_openings` requires a pipeline from axis processing (`split_intersections`, `weld_endpoints`) through wall extrusion and opening placement.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Floor Slab Fabrication Workflow  
**Rule**: To deliver floor slabs for enclosed rooms, first weld wall endpoints into a network (`weld_endpoints`), then build wall footprints (`build_wall_footprints`), trace room boundaries (`trace_rooms`), and finally construct floor slabs (`build_floor_slabs`). Submit only when `floor_slabs` is confirmed.  

**Applicability**:  
- **Observations from R12**: The trajectory successfully completed `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs` in sequence, with each step's output enabling the next. The `floor_slabs` artifact was required for submission (`publish`).  
- **Dependencies**: `weld_endpoints` (wall_network) → `build_wall_footprints` (wall_footprints) → `trace_rooms` (room_boundaries) → `build_floor_slabs` (floor_slabs).  

**Unresolved Cases**:  
- **Untested Possibility**: Could `trace_rooms` be skipped if room boundaries are inferred from `assembled_plan` or `split_axes`? The evidence does not rule this out but does not confirm it either.  
- **Excluded Pathways**: Calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`) and sheet-stitching (`stitch_sheets`) were not needed here, as `assembled_plan` and `metric_mosaic` were already in `starting_stock`.  

**Constraints**: This rule applies only when `assembled_plan`, `wall_axes`, and `split_axes` are pre-existing (as in R12). Alternative workflows may exist for cases where these inputs are missing.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Resolve Door Positions Before Publication

**Supported Rules:**
- To deliver `door_positions`, **resolve_door_positions** must be executed after `wall_solids` are available (observed in trajectory R13: `extrude_walls` → `wall_solids` confirmed, but `resolve_door_positions` was untested).
- **Publication requires `door_positions`** in inventory (trajectory R13 failed at `publish` due to missing `door_positions`).

**Applicability:**
- If `wall_solids` are confirmed (via `extrude_walls`), **resolve_door_positions** should be executed next to generate `door_positions`.
- Only after `door_positions` is available can `publish` be used (trajectory R13’s failed submission confirms this dependency).

**Unresolved Cases:**
- Alternative paths (e.g., reordering `split_intersections` or `trace_rooms`) are not tested here. The evidence does not rule out their potential relevance to `door_positions` derivation.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Wall Network Initialization**: `weld_endpoints` must precede wall footprint operations (`build_wall_footprints`) to establish connected wall segments.  
2. **Wall Solids Pipeline**: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` is required to generate `walls_with_openings`.  
3. **Floor Slab Dependency**: `build_floor_slabs` requires `room_boundaries` (produced by `trace_rooms`), which depends on `walls_with_openings`.  
4. **Publication Readiness**: `publish` succeeds only when `floor_slabs` and `walls_with_openings` are confirmed in inventory.  

**Applicability**  
- Observed in trajectory **R14** with starting_stock: `assembled_plan`, `split_axes`, `wall_axes`.  
- Confirmed dependencies: `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish`.  

**Unresolved Cases**  
- **Untested Possibility**: Could `trace_rooms` be executed before `cut_openings`? The evidence does not rule this out, but the observed sequence prioritizes door positioning before room boundary analysis.  
- **Alternative Paths**: `stitch_sheets` or `calibrate_mosaic` were not used here, but their necessity depends on whether `assembled_plan` and `metric_mosaic` are sufficient for publication.  

**Caveats**  
- A single trajectory cannot confirm universal rules (e.g., `weld_endpoints` might be redundant if `wall_axes` are already connected).  
- Repeating steps (e.g., re-running `extrude_walls`) would void the candidate, as per the "single-use processing" rule.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Floor Slab Construction Dependency

**Observed Rule:**  
To deliver floor slabs for enclosed rooms, the `build_floor_slabs` operation must be executed **after wall preparations** (including `extrude_walls`, `resolve_door_positions`, and `cut_openings`) and **before submission**.  

**Applicability:**  
- The trajectory (R15) shows that `extrude_walls`, `resolve_door_positions`, and `cut_openings` were completed, but `build_floor_slabs` was never invoked.  
- The `floor_slabs` output was absent from `available_outputs` during the final `publish` attempt, leading to rejection.  
- Starting stock included `wall_footprints`, which may be required for `build_floor_slabs` (implied by the tool’s description).  

**Untested Possibility:**  
- The `build_floor_slabs` tool might require additional inputs (e.g., `room_boundaries`) not present in the starting stock.  

**Evidence-Ruled-Out Cases:**  
- The failure to submit `floor_slabs` cannot be attributed to missing `wall_solids` or `walls_with_openings`, as these were confirmed in `available_outputs`.  
- Repeating prior steps (e.g., `extrude_walls`) would void the candidate, as per the "single-use processing" rule.  

**Alternative Explanations:**  
- The `trace_rooms` tool (which produces `room_boundaries`) might be a prerequisite for `build_floor_slabs`, but its absence in the trajectory leaves this unresolved.  

**Trajectory Reference:**  
- R15: `publish` failed due to missing `floor_slabs` despite completed wall operations.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Floor-Plan Model Completion

**Supported Rule:**  
To deliver the complete_model (room floors and walls with door openings), perform the sequence:  
1. **`extrude_walls`** → produces `wall_solids` (required for door positioning).  
2. **`resolve_door_positions`** → locates door coordinates using `wall_solids`.  
3. **`cut_openings`** → applies door positions to `wall_solids`, producing `walls_with_openings`.  
4. **`trace_rooms`** → identifies room boundaries for floor slab alignment.  
5. **`build_floor_slabs`** → constructs floors using room boundaries.  
6. **`publish`** → exports the deliverable only when `floor_slabs` and `walls_with_openings` are confirmed in inventory.  

**Applicability:**  
- Trajectory **R16** successfully followed this sequence, achieving `task_success`.  
- Starting_stock already included `wall_footprints`, `wall_network`, and `assembled_plan`, bypassing earlier calibration/stitching steps (e.g., `stitch_sheets`, `calibrate_east_sheet`).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `trace_rooms` be deferred until after `cut_openings`? The evidence does not rule this out.  
- **Alternative Paths:** Calibration steps (`calibrate_mosaic`, `calibrate_west_sheet`) were not required here, as `metric_mosaic` was already in starting_stock.  

**Observations from R16:**  
- `process_score` incremented with each required operation (extrude_walls, cut_openings, build_floor_slabs).  
- `publish` was only called after all artifacts (`walls_with_openings`, `floor_slabs`) were confirmed.  

**Note:** This rule is provisional and context-dependent. It does not claim universality but reflects the validated dependencies in this instance.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Floor Slab Dependency for Model Completion

**Observations from Trajectory R17**  
- The `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` sequence successfully generated `walls_with_openings`, a required component of `complete_model`.  
- However, the final `publish` attempt failed, indicating missing artifacts. The starting_stock and intermediate outputs did **not** include `floor_slabs`, which are explicitly required by the work order target ("Deliver the room floors and walls...").  

**Established Rule**  
- The `complete_model` deliverable **requires** both `floor_slabs` and `walls_with_openings`. The trajectory confirms that `walls_with_openings` alone is insufficient for publication.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Ruled out**: The `complete_model` cannot be achieved without `floor_slabs` (evidenced by the failed publication in R17).  
- **Untested**: Whether other components (e.g., `room_boundaries`, `metric_mosaic`) might also be required for `complete_model`—these were present in starting_stock but unverified as sufficient.  

**Alternative Explanations Preserved**  
- The failure could theoretically stem from an untested dependency (e.g., missing `room_boundaries` validation), but the trajectory explicitly demands "room floors," making `floor_slabs` the most direct missing artifact.  

**Actionable Insight**  
Always verify the presence of `floor_slabs` in inventory before final publication when the work order targets room floors. A single trajectory cannot confirm universal dependencies, but this case establishes a critical conditional rule.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Wall Model Construction Sequence

**Supported Rule**:  
To deliver walls with scheduled openings (target: `walls_with_openings`), execute **`build_wall_footprints` → `extrude_walls` → `cut_openings`** in sequence. This was confirmed in trajectory **R18**, where these steps completed the required output and enabled successful publication.

**Applicability**:  
- **Observations**: The starting inventory included `wall_network` (from `starting_stock`), but `build_wall_footprints` was explicitly executed before `extrude_walls`, suggesting it is a prerequisite for generating `wall_solids`.  
- **Dependencies**: `cut_openings` requires `wall_solids` (produced by `extrude_walls`) and `door_positions` (already in `starting_stock`).  

**Unresolved Cases**:  
- **Untested Possibility**: Could `extrude_walls` bypass `build_wall_footprints` if `wall_network` alone sufficed? The evidence does not rule this out.  
- **Alternative Paths**: If `wall_network` were missing, steps to generate it (e.g., `weld_endpoints` or `trace_rooms`) might be required first.  

**Evidence**:  
- Trajectory **R18** confirmed the sequence `build_wall_footprints` → `extrude_walls` → `cut_openings` completed the task with 3 calls (excluding inspection).  
- Repeating or skipping steps (e.g., reusing `wall_network` directly) is not tested here.  

**Note**: This rule applies to this instance but cannot be generalized as an "always" rule without further evidence.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Floor Slab Delivery (Instance FP06)

**Supported Rule:**  
When the target is to deliver floor slabs for enclosed rooms (`required_output: floor_slabs`), the `build_floor_slabs` operation must be executed **after** `trace_rooms` to generate the required output. This step is critical for publication success.

**Applicability:**  
- Observed in trajectory **R19**: `trace_rooms` was completed (producing `room_boundaries`), but `build_floor_slabs` was never invoked. The failed `publish` indicates that `floor_slabs` was absent from the inventory, confirming this as a required dependency.  
- The starting stock included `assembled_plan`, `wall_network`, and `split_axes`, which are prerequisites for `trace_rooms` but not directly for `build_floor_slabs`.

**Unresolved Cases:**  
- **Untested possibility**: Does `build_floor_slabs` require additional inputs (e.g., `wall_footprints` or `walls_with_openings`)? The evidence does not confirm this, as the trajectory did not attempt the operation.  
- **Evidence rules out**: The failure of `publish` in R19 confirms that `floor_slabs` is strictly required for acceptance, and no alternative output (e.g., `room_boundaries`) can substitute it.  

**Action Plan:**  
1. After `trace_rooms` (producing `room_boundaries`), invoke `build_floor_slabs` to generate `floor_slabs`.  
2. Confirm `floor_slabs` is in the inventory before using `publish`.  

**Cited Trajectory:** R19 (failed `publish` due to missing `floor_slabs`).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor-Plan Model Assembly Sequence

**Established Dependencies (from trajectory R20):**  
1. **Wall Footprints → Wall Solids → Openings → Room Boundaries → Floor Slabs**  
   - `build_wall_footprints` (step 1) precedes `extrude_walls` (step 2) to generate `wall_solids`, which are then cut with `cut_openings` (step 3) to produce `walls_with_openings`.  
   - `trace_rooms` (step 4) depends on `walls_with_openings` to define `room_boundaries`, which are required for `build_floor_slabs` (step 5).  

2. **Publication Requires**  
   - `floor_slabs` (from step 5) and `walls_with_openings` (from step 3) must be in the inventory before `publish` (step 6).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `stitch_sheets` or calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`) are necessary if `assembled_plan` and `metric_mosaic` are absent from starting_stock.  
- **Ruled Out:** No evidence supports that `split_intersections` or `weld_endpoints` are required here, as `wall_network` was already in starting_stock.  

**Limitations:**  
- This sequence applies only to the case where `assembled_plan`, `door_positions`, and `wall_network` are pre-existing. Alternative paths may exist if starting_stock differs.  
- A single trajectory cannot confirm universal dependencies (e.g., whether `trace_rooms` could precede `cut_openings` in other configurations).  

**Cited Evidence:**  
- Trajectory R20 steps 1–6, with `process_score` progression confirming successful completion.
</trajectory_skill>