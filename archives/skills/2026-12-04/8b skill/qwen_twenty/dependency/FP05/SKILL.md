<trajectory_skill id="R01">


### Skill: Resolving Door Positions Requires Wall Network Formation  
**Supported Rule**: In this instance, `resolve_door_positions` can only be executed after `weld_endpoints` completes, as evidenced by the trajectory where `door_positions` was produced only after `wall_network` existed.  
**Applicability**: This rule applies when the target output is `door_positions` and the inventory includes `wall_network`.  
**Unresolved Cases**:  
- **Alternative Path**: Could `resolve_door_positions` work without `wall_network` in other configurations? The evidence here rules out this possibility for this instance.  
- **Dependency Scope**: The sequence `calibrate_west_sheet → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions` is critical, but other workflows (e.g., using `extrude_walls` or `cut_openings`) might introduce divergent dependencies.  
**Citation**: Trajectory `R01` (steps 1–7) confirms `door_positions` was generated after `wall_network` (step 5).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill:  
**"To deliver floor slabs, first stitch the drawing fragments, extract and split wall axes, weld endpoints into a network, build wall footprints, trace room boundaries, and finally construct floor slabs."**  

---

### Observations & Applicability  
1. **Stitching Sheets**: The trajectory begins with `stitch_sheets` to combine east and west fragments into an `assembled_plan`, which is a prerequisite for subsequent wall-related processing. This step is necessary when starting stock includes separate fragments.  
2. **Axis Processing**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` creates a coherent `wall_network`, enabling wall footprints and room tracing. This sequence ensures geometric consistency for walls and rooms.  
3. **Room Boundaries**: `trace_rooms` identifies enclosed spaces, directly linking to the final `build_floor_slabs` step. This dependency is critical for aligning slabs with room boundaries.  

---

### Untested Possibilities vs. Ruled-Out Cases  
- **Untested**: Alternative orders (e.g., skipping `split_intersections` or `weld_endpoints`) might work in other contexts, but this trajectory confirms their necessity for the observed outcome.  
- **Ruled Out**: Skipping `stitch_sheets` would leave fragmented sheets uncalibrated, preventing wall axis extraction. Similarly, omitting `trace_rooms` would leave no basis for floor slab placement.  

---

### Alternative Explanations  
- **Tool Reuse**: Some steps (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`) are not used here, suggesting they are optional in this instance.  
- **Resource Constraints**: The workflow uses 5 work units for `build_floor_slabs`, implying resource allocation depends on prior steps.  

This skill applies to instances with split drawing fragments and requires room boundary tracing for floor slabs. It does not generalize to cases where sheets are already assembled or where room boundaries are inferred differently.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: **Build Floor Slabs as a Required Step**
**Supported Rule:**  
The `build_floor_slabs` tool must be executed to produce the `floor_slabs` output, which is a mandatory component of the `complete_model` deliverable. This is inferred from the trajectory's failure to meet the target, despite completing all other steps (e.g., `walls_with_openings`, `wall_solids`, `door_positions`). The absence of `floor_slabs` in the final inventory (`available_outputs`) directly correlates with the publication rejection.

**Applicability:**  
This rule applies when the starting_stock does not include `floor_slabs` and the deliverable explicitly requires "room floors and walls" (as stated in the work order). It is critical to execute `build_floor_slabs` after wall-related operations (e.g., `extrude_walls`, `cut_openings`) to ensure structural completeness.

**Unresolved Cases:**  
- **Alternative Explanation:** If the starting_stock already included `floor_slabs`, this step might be redundant. However, the provided trajectory's starting_stock explicitly lists `source_sheets`, `assembled_plan`, and other elements but not `floor_slabs`.  
- **Untested Possibility:** Could `floor_slabs` be derived from an unlisted intermediate output (e.g., `wall_solids`)? The evidence does not rule this out, but the trajectory’s failure suggests `floor_slabs` must be explicitly built.  

**Citation:**  
Trajectory `R03` (FP05) shows the absence of `floor_slabs` in `available_outputs` at publication, correlating with the `publication_rejected` outcome. The sequence of steps excludes `build_floor_slabs`, establishing its necessity in this context.
</trajectory_skill>

<trajectory_skill id="R04">


### Skill: **Extrude Walls Before Cutting Openings**  
**Supported Rule**: To produce `walls_with_openings`, the intermediate output `wall_solids` must first be generated via `extrude_walls`, and `door_positions` must be resolved via `resolve_door_positions`.  
**Applicability**: This rule applies when the target output is `walls_with_openings` and the inventory lacks `wall_solids` or `door_positions`.  
**Unresolved Case**: If `wall_solids` is already present (e.g., from prior steps), `cut_openings` could be applied directly. However, the evidence here rules out skipping `extrude_walls` in this instance.  
**Cited Observations**:  
- Trajectory R04 failed to call `extrude_walls` or `cut_openings`, leaving `walls_with_openings` absent at submission.  
- `door_positions` was generated but unused, indicating a missing dependency chain.  
**Alternative Explanation**: If `wall_solids` were already available in the starting stock, `cut_openings` might be valid without `extrude_walls`. However, the starting stock listed `wall_network` and `split_axes` but not `wall_solids`, confirming `extrude_walls` was required.
</trajectory_skill>

<trajectory_skill id="R05">


### Skill: Resolving Door Positions Requires Prior Wall and Opening Processing  
**Supported Rules:**  
1. **Dependency Chain:** To generate `door_positions`, the `resolve_door_positions` tool must be applied after creating wall solids (`wall_solids`) and cutting openings (`walls_with_openings`). This is inferred from the absence of `door_positions` in the trajectory despite completing steps like `stitch_sheets` and `split_intersections`.  
2. **Inventory Limitation:** The trajectory failed to produce `door_positions` because the required inputs for `resolve_door_positions` (e.g., `walls_with_openings`) were not generated. The existing steps only produced `assembled_plan`, `split_axes`, and `wall_axes`, which are insufficient for locating door positions.  

**Unresolved Cases:**  
- **Alternative Path:** It is untested whether `resolve_door_positions` could be applied directly to `wall_axes` or `split_axes` without prior wall extrusion or opening cuts. The evidence does not confirm or refute this.  
- **Tool Order Ambiguity:** The sequence of `extrude_walls` → `cut_openings` → `resolve_door_positions` is implied but not explicitly validated in this instance.  

**Observations:**  
- **Trajectory R05** failed to include `resolve_door_positions`, resulting in a `publication_rejected` outcome.  
- **Starting Stock** lacked `wall_solids` or `walls_with_openings`, which are prerequisites for door position resolution.  

**Applicability:** This rule applies to instances where `door_positions` is required as a deliverable, and the workflow must include wall extrusion and opening processing before resolving door positions.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Sequential Processing for Wall Openings  
**Supported Rule**: To produce `walls_with_openings`, the following steps must be executed in order:  
1. **Resolve door positions** (`resolve_door_positions`) to determine opening locations.  
2. **Extrude walls** (`extrude_walls`) to create full-height wall solids.  
3. **Build wall footprints** (`build_wall_footprints`) to establish foundational wall structures.  
4. **Cut openings** (`cut_openings`) using resolved door positions and extruded walls.  

**Observations Establish**:  
- The trajectory confirms that `walls_with_openings` is generated only after `door_positions`, `wall_solids`, and `wall_footprints` are available (steps 6–7).  
- The sequence is irreversible: prior steps (e.g., `extract_wall_axes`, `split_intersections`, `weld_endpoints`) prepare the wall network but do not directly enable `cut_openings`.  

**Untested Possibility**:  
- Could `cut_openings` be performed without `resolve_door_positions`? The evidence rules this out in this case, as `door_positions` is a prerequisite. However, alternative workflows (e.g., manual opening placement) are not excluded by this single example.  

**Applicability**: Valid when starting stock includes `assembled_plan`, `east_metric`, `source_sheets`, and `west_metric` (as in this instance).  
**Unresolved Case**: If door positions are missing, `cut_openings` cannot proceed, but the trajectory does not test this scenario.  

**Citation**: Trajectory `R06` (FP05) demonstrates the confirmed sequence, with `walls_with_openings` achieved via step 7.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Floor Slab Construction Dependency  
**Supported Rule**: To fulfill the "floor_slabs" deliverable, the `build_floor_slabs` tool must be executed **after** obtaining the prerequisite outputs `room_boundaries` and `wall_solids`.  
**Applicability**: This rule applies to instances where the target output is `floor_slabs` and the starting stock includes fragmented drawings (e.g., `east_metric`, `west_metric`).  
**Observations**:  
- In trajectory **R07**, the sequence failed to produce `floor_slabs`, as the `build_floor_slabs` tool was never invoked.  
- The available outputs at publication (`assembled_plan`, `wall_axes`, etc.) did not include `floor_slabs`, confirming the deliverable was unmet.  
- The `trace_rooms` and `extrude_walls` tools (required for `room_boundaries` and `wall_solids`) were also absent from the trajectory.  

**Untested Possibility**:  
- The `build_floor_slabs` tool might require additional inputs (e.g., `floor_plan` or `structural_grid`) not explicitly listed in the tool descriptions.  

**Evidence Rules Out**:  
- The trajectory’s failure to invoke `build_floor_slabs` directly invalidates the possibility that `floor_slabs` could be generated via alternative pathways (e.g., deriving them from `assembled_plan` or `wall_solids` alone).  
- The absence of `room_boundaries` (a prerequisite for `floor_slabs`) confirms that the workflow did not complete the room-identification step.  

**Alternative Explanations**:  
- The `calibrate_mosaic` tool (which produces `metric_mosaic`) might indirectly enable `floor_slabs` if integrated later, but this was not tested in the trajectory.  
- The `split_intersections` or `weld_endpoints` tools could influence wall networks, but their absence does not directly affect the `floor_slabs` deliverable.  

**Caveat**: A single trajectory cannot confirm whether `build_floor_slabs` is always required or if exceptions exist (e.g., pre-existing floor slabs in `source_sheets`).
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: Extrude Walls to Generate Wall Solids  
**Supported Rules**:  
- **Extrude walls** (`extrude_walls`) must be executed **after** building wall footprints (`build_wall_footprints`) to produce `wall_solids`, a required component for the `complete_model`.  
- **Publish** can only succeed if `wall_solids` is present in the inventory, as evidenced by the rejection of the final submission in trajectory R08.  

**Applicability**:  
- This rule applies when the target deliverable (`complete_model`) requires full-height wall solids, and `wall_solids` is not already in the starting stock.  
- It is necessary when `build_wall_footprints` has been executed but `extrude_walls` has not, leaving the wall structure incomplete.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `wall_solids` be derived from another tool (e.g., `cut_openings` or `resolve_door_positions`)? The evidence rules this out, as those tools produce unrelated outputs (`walls_with_openings`, `door_positions`).  
- **Alternative Explanation**: The failure might stem from missing intermediate steps (e.g., `stitch_sheets` or `calibrate_mosaic`), but the trajectory’s inventory includes `assembled_plan` and calibration outputs, suggesting these were already fulfilled.  

**Citation**:  
- Trajectory R08’s failed publication confirms `wall_solids` was absent, despite `build_wall_footprints` being completed. This establishes the necessity of `extrude_walls` for the final deliverable.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
1. **Extrude Walls Before Cut Openings:**  
   - *Applicability:* `extrude_walls` must precede `cut_openings` to generate `wall_solids` (required input for `cut_openings`).  
   - *Evidence:* Trajectory R09 shows `extrude_walls` (Step 1) produces `wall_solids`, which is then used in `cut_openings` (Step 3).  
   - *Unresolved:* Could `cut_openings` be performed without `wall_solids` if door positions were pre-defined? Not tested here.  

2. **Resolve Door Positions Before Cut Openings:**  
   - *Applicability:* `resolve_door_positions` must precede `cut_openings` to determine opening locations.  
   - *Evidence:* Trajectory R09 uses `resolve_door_positions` (Step 2) to produce `door_positions`, which is a prerequisite for `cut_openings` (Step 3).  
   - *Unresolved:* Could `cut_openings` bypass `resolve_door_positions` if openings are pre-specified? Not tested here.  

3. **Trace Rooms After Wall Network Formation:**  
   - *Applicability:* `trace_rooms` requires `wall_network` (already in starting_stock) to identify room boundaries.  
   - *Evidence:* Trajectory R09 executes `trace_rooms` (Step 4) after `wall_network` is available.  
   - *Unresolved:* Could `trace_rooms` be done earlier if `wall_network` is pre-formed? Not tested here.  

4. **Build Floor Slabs Last:**  
   - *Applicability:* `build_floor_slabs` is final to ensure all structural elements (`walls_with_openings`, `room_boundaries`) are in place.  
   - *Evidence:* Trajectory R09 completes `build_floor_slabs` (Step 5) before `publish` (Step 6).  
   - *Unresolved:* Could floor slabs be built earlier without affecting the final model? Not tested here.  

**Untested Possibilities:**  
- Reordering `trace_rooms` relative to `extrude_walls` or `resolve_door_positions`.  
- Skipping `resolve_door_positions` if openings are implicitly defined.  

**Evidence Rules Out:**  
- Reusing completed processing (e.g., re-extruding walls).  
- Performing `cut_openings` without `door_positions` or `wall_solids`.  

**Alternative Explanations:**  
- Starting_stock’s `wall_network` might allow skipping `weld_endpoints` or `split_intersections`, but trajectory R09 does not test this.  
- `calibrate_mosaic` or `stitch_sheets` could be redundant if `assembled_plan` is already present, but the trajectory does not explore this.  

This skill applies to workflows requiring structured assembly of architectural models, but alternative sequences may exist under different constraints.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill:  
**Sequence for Walls with Openings**  
To produce `walls_with_openings`, the required processing sequence involves:  
1. **Stitching sheets** (`stitch_sheets`) to align fragments.  
2. **Extracting wall axes** (`extract_wall_axes`) to define structural lines.  
3. **Splitting intersections** (`split_intersections`) to resolve axis crossings.  
4. **Welding endpoints** (`weld_endpoints`) to form a coherent wall network.  
5. **Extruding walls** (`extrude_walls`) to create full-height wall solids (`wall_solids`).  
6. **Resolving door positions** (`resolve_door_positions`) to determine opening locations.  
7. **Cutting openings** (`cut_openings`) to finalize `walls_with_openings`.  

**Observations Establish:**  
- The trajectory failed at `trace_rooms` (step 5), which is unrelated to the target output `walls_with_openings`. This rules out the necessity of room tracing for the deliverable.  
- The inventory after step 4 included `wall_network` but lacked `wall_solids` and `door_positions`, indicating missing steps (`extrude_walls`, `resolve_door_positions`) critical for the final output.  

**Untested Possibility vs. Ruled Out:**  
- **Untested:** Could `resolve_door_positions` be optional if openings are predefined?  
- **Ruled Out:** The failure at `trace_rooms` confirms that room boundary identification is not required for this task.  

**Alternative Explanations:**  
- The trajectory may have omitted `extrude_walls` and `resolve_door_positions`, which are essential for `walls_with_openings`.  
- The failure might stem from an invalid order of operations (e.g., attempting `trace_rooms` before wall solids exist).  

**Note:** This single example does not establish an "always" or "never" rule. Other instances might require additional steps or differ in dependencies.
</trajectory_skill>

<trajectory_skill id="R11">


### Skill: Door Position Resolution Dependency  
**Supported Rule**: To generate `door_positions`, the sequence `extract_wall_axes → split_intersections → weld_endpoints` must first create a `wall_network`, which is a prerequisite for `resolve_door_positions`.  
- **Applicability**: Valid in this instance (trajectory R11) where `door_positions` was successfully produced after completing the wall network.  
- **Unresolved Cases**:  
  - **Untested Possibility**: Could `resolve_door_positions` operate independently of `wall_network` in other configurations?  
  - **Evidence Rules Out**: The trajectory explicitly requires `wall_network` as an input to `resolve_door_positions` (step 4 depends on outputs from steps 1–3).  
- **Alternative Explanations**: The workflow assumes pre-existing `assembled_plan` and calibration outputs (`east_metric`, `west_metric`) from the starting stock, which may vary in other instances.  

**Citation**: Trajectory R11 (steps 1–5) confirms this sequence produces valid `door_positions` without conflicts.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Constructing Floor Slabs via Room Boundaries and Wall Footprints  
**Supported Rule**: To deliver `floor_slabs`, the sequence `trace_rooms → build_wall_footprints → build_floor_slabs` is valid, requiring prior completion of `split_intersections` and `weld_endpoints` to form `wall_network`.  
**Applicability**: This sequence applies when `assembled_plan`, `wall_axes`, and calibrated fragments (`east_metric`, `west_metric`) are available in the starting stock.  
**Unresolved Cases**: Alternative orderings (e.g., building walls before tracing rooms) may still be viable but are not tested here. The evidence does not rule out other dependencies, such as direct use of `wall_solids` instead of `wall_footprints`.  
**Citation**: Trajectory `R12` (steps 4–6) confirms `trace_rooms` and `build_wall_footprints` as prerequisites for `build_floor_slabs`, with `wall_network` (from steps 2–3) enabling wall structure integrity.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill:  
**"To produce `floor_slabs`, the workflow requires prior completion of `trace_rooms` and `weld_endpoints` to generate `room_boundaries` and `wall_network`, which are prerequisites for `build_floor_slabs`."**  

---

### Observations & Applicability:  
1. **Established via this instance**:  
   - The trajectory failed to produce `floor_slabs` (the required output) because the `build_floor_slabs` tool was never executed.  
   - The final inventory included `wall_axes` but not `room_boundaries` or `wall_network`, which are dependencies for `build_floor_slabs` (implied by tool relationships).  
   - The `publish` step was rejected due to missing `floor_slabs`, confirming that the workflow was incomplete.  

2. **Untested Possibility**:  
   - Could `build_floor_slabs` be executed directly from `assembled_plan` or `wall_axes` without `room_boundaries` and `wall_network`?  
   - This remains untested in this instance, as the trajectory did not attempt such a path.  

3. **Evidence Rules Out**:  
   - The absence of `room_boundaries` and `wall_network` in the final inventory rules out the possibility that `build_floor_slabs` was executed in this case.  
   - The failure of `publish` confirms that `floor_slabs` were not generated, validating the need for the missing prerequisites.  

---

### Unresolved Cases:  
- **Alternative Explanation**:  
  - Could `floor_slabs` be derived from `assembled_plan` or `wall_axes` through an unlisted tool or workflow?  
  - This cannot be ruled out, as the tools available do not explicitly state dependencies beyond the documented ones.  

- **Single Example Limitation**:  
  - This instance does not establish an "always" or "never" rule. Other workflows might bypass `trace_rooms` and `weld_endpoints` under different conditions.  

---

### Skill Context:  
This skill applies to workflows requiring `floor_slabs` as a deliverable. It is valid in cases where `room_boundaries` and `wall_network` are prerequisites, but alternative paths may exist. The trajectory’s failure highlights the necessity of these steps in this specific instance.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill:  
**Sequence for Producing `walls_with_openings`**  
- **Required Dependencies**:  
  - `door_positions` (from `resolve_door_positions`)  
  - `wall_solids` (from `extrude_walls`)  
- **Processing Order**:  
  1. Resolve door positions (`resolve_door_positions`) to locate openings.  
  2. Extrude walls (`extrude_walls`) to create full-height wall solids.  
  3. Cut openings (`cut_openings`) using resolved door positions and wall solids.  
- **Applicability**: Valid in this instance (trajectory R14) where these steps were executed successfully.  

### Observations:  
- **Confirmed**: The sequence `resolve_door_positions → extrude_walls → cut_openings` produces `walls_with_openings` without irreversible failures.  
- **Ruled Out**: Attempting `cut_openings` before `resolve_door_positions` would fail (missing `door_positions` input).  
- **Unresolved**: Other instances may vary; this sequence is specific to the conditions in R14.  

### Alternative Explanations:  
- If `wall_solids` were absent, `cut_openings` would fail, but this instance confirms `wall_solids` is prerequisite.  
- `split_intersections` and `weld_endpoints` (used earlier) may support wall network integrity but are not directly required for the final output.  

**Citation**: Trajectory R14 (steps 5–7) demonstrates this skill under the given constraints.
</trajectory_skill>

<trajectory_skill id="R15">


### Skill: Resolving Door Positions Requires Explicit Tool Use  
**Supported Rules**:  
- The `resolve_door_positions` tool is necessary to produce `door_positions`, the required deliverable for this work order.  
- The trajectory’s failure to include this tool in its steps (despite valid intermediate outputs like `wall_network` and `split_axes`) rules out the possibility that earlier steps alone suffice to derive door positions.  

**Observations**:  
- The trajectory’s final `publish` step failed because `door_positions` was absent from the inventory, despite completing steps like `split_intersections`, `weld_endpoints`, and `build_wall_footprints`.  
- The `resolve_door_positions` tool, which directly produces `door_positions`, was not invoked in this instance.  

**Unresolved Cases**:  
- Alternative explanations (e.g., using `calibrate_mosaic` or `trace_rooms` to infer door positions) remain untested.  
- The absence of `door_positions` does not definitively prove that `resolve_door_positions` is always required, but this case demonstrates its necessity for the specific deliverable.  

**Citation**: Trajectory `R15` (FP05) confirms that omitting `resolve_door_positions` leads to publication rejection, establishing its critical role in this context.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Wall Construction Hierarchy**:  
   - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` is required to generate `walls_with_openings`.  
   - This sequence ensures wall solids are created, door positions resolved, and openings cut before finalizing walls.  

2. **Room and Floor Integration**:  
   - `trace_rooms` must precede `build_floor_slabs` to establish room boundaries (`room_boundaries`) for floor slab creation.  
   - `build_floor_slabs` depends on room boundaries to produce valid floor slabs.  

3. **Final Publication Dependency**:  
   - `publish` requires all artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`, etc.) to be present in the inventory.  

**Applicability**:  
- Valid for instances where starting_stock includes `assembled_plan`, `wall_network`, `split_axes`, `wall_axes`, `east_metric`, and `west_metric`.  
- Assumes door openings are scheduled and require explicit resolution via `resolve_door_positions`.  

**Unresolved Cases**:  
- **Alternative Path**: If `trace_rooms` is omitted, `room_boundaries` might be inferred from other outputs (e.g., `wall_network`), but this is untested.  
- **Tool Redundancy**: `split_intersections` or `weld_endpoints` could theoretically replace parts of the wall network workflow, but their absence in this trajectory rules out their necessity for the current deliverable.  

**Citations**:  
- Trajectory `R16` confirms the sequence produces a valid `complete_model` with `floor_slabs`, `walls_with_openings`, and `room_boundaries`.  
- Observations show each step’s output is critical for subsequent operations (e.g., `cut_openings` depends on `door_positions`).  

**Note**: This skill is instance-specific and cannot generalize to all scenarios.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill:  
**Required Sequence for Walls with Openings**  
To generate `walls_with_openings`, the process necessitates first resolving door positions via `resolve_door_positions` and then cutting openings using `cut_openings` on wall solids. This sequence is inferred from the trajectory's failure to include these steps before publication, which led to a rejected deliverable.  

### Observations:  
- **Confirmed Applicability**: The trajectory successfully produced `wall_solids` (via `extrude_walls`) but omitted `resolve_door_positions` and `cut_openings`, directly preventing the final output.  
- **Evidence Rules Out**: The absence of `walls_with_openings` in the final inventory confirms that `cut_openings` was not executed, invalidating the possibility of bypassing door resolution.  
- **Unresolved Case**: The trajectory’s failure to include `resolve_door_positions` suggests a possible dependency gap, but alternative explanations (e.g., missing inputs) are not ruled out without further evidence.  

### Citation:  
Trajectory `R17` (FP05) demonstrates that `walls_with_openings` cannot be achieved without explicitly resolving door positions and cutting openings, as the publication rejection confirms the missing artifact.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Floor Slab Construction Workflow  
**Supported Rules:**  
1. **Sequence Dependency:** To produce `floor_slabs`, the following steps must occur in order:  
   - `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs`.  
   - This sequence ensures wall networks are formed, footprints are created, rooms are identified, and slabs are built.  
2. **Inventory Prerequisites:** The starting stock must include `assembled_plan`, `split_axes`, `wall_axes`, `east_metric`, and `west_metric` to enable calibration and alignment of walls.  

**Observations from Trajectory R18:**  
- The trajectory successfully generates `floor_slabs` by following the above sequence, confirming the validity of the steps.  
- Intermediate outputs like `wall_network` (from `weld_endpoints`) and `room_boundaries` (from `trace_rooms`) are critical for subsequent processing.  

**Unresolved Cases:**  
- **Alternative Pathways:** Could `trace_rooms` be bypassed if room boundaries are inferred from `assembled_plan`? The evidence does not rule this out, but the trajectory explicitly uses `trace_rooms`.  
- **Tool Redundancy:** Is `split_intersections` or `calibrate_mosaic` required for alignment? The trajectory does not use these tools, but their absence is not contradicted by the success of the workflow.  

**Applicability:** This skill applies to instances where `assembled_plan` and metric calibrations (`east_metric`, `west_metric`) are available, and the target is to generate `floor_slabs` from wall data.  

**Caveats:** A single successful trajectory does not confirm this sequence as universally optimal. Other workflows might achieve the same result with different steps.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Floor Slabs and Wall Extrusion are Required for Complete Model**

**Supported Rules:**  
1. **Floor Slabs and Wall Solids are Mandatory:** The trajectory's rejection upon `publish` indicates that the `complete_model` requires outputs from `build_floor_slabs` and `extrude_walls`, which were not executed in this instance. These steps are critical to satisfy the work order's target of delivering "room floors and walls with all scheduled door openings."  
   - *Evidence:* The final inventory included `wall_network` but not `floor_slabs` or `wall_solids`. The `publish` step failed, implying missing artifacts for the deliverable.  

2. **Door Openings Require Prior Steps:** The absence of `door_positions` or `walls_with_openings` in the final inventory suggests that resolving door positions (`resolve_door_positions`) and cutting openings (`cut_openings`) were not performed. These steps depend on prior wall solids (`wall_solids`) and door positions, which were not completed.  
   - *Evidence:* The trajectory omitted these steps, and the `complete_model` explicitly requires door openings.  

**Untested Possibilities:**  
- **Alternative Pathways:** It is untested whether other combinations of tools (e.g., `trace_rooms` or `calibrate_mosaic`) could substitute for missing steps. However, the trajectory’s failure rules out the possibility that the existing steps alone suffice for the deliverable.  
- **Dependency Order:** The sequence of `build_floor_slabs` and `extrude_walls` may not be fixed (e.g., walls could be extruded before floors), but the evidence does not confirm or refute this.  

**Resolving Ambiguity:**  
- The trajectory’s failure confirms that `build_floor_slabs` and `extrude_walls` are prerequisites for `complete_model`, but their order or interaction with other tools (e.g., `cut_openings`) remains unexplored.  
- The absence of `door_positions` and `walls_with_openings` highlights a dependency chain that must be explicitly addressed in future attempts.  

**Trajectory ID Reference:** R19 (FP05) demonstrates that omitting `build_floor_slabs`, `extrude_walls`, and related steps leads to publication rejection, establishing these as required but unexecuted operations.
</trajectory_skill>

<trajectory_skill id="R20">


### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `build_wall_footprints` → `extrude_walls` → `cut_openings` is required. This is validated by trajectory **R20**, where these steps generated the required output without conflicts.  

**Observations**:  
- `build_wall_footprints` (step 1) and `extrude_walls` (step 2) were necessary to create `wall_solids`, as the starting stock lacked this intermediate.  
- `cut_openings` (step 3) successfully used `door_positions` (from starting stock) to produce `walls_with_openings`, confirming the dependency chain.  
- The final `publish` (step 4) accepted the output, confirming validity.  

**Unresolved Case**:  
- **Alternative pathway**: Could `cut_openings` bypass `extrude_walls` if `wall_solids` were pre-existing? The evidence rules this out, as the starting stock did not include `wall_solids`, making `extrude_walls` indispensable.  

**Applicability**: This sequence applies when `assembled_plan`, `door_positions`, and `wall_axes` are available (as in R20). If `wall_solids` already exist, `extrude_walls` may be skipped, but this remains untested.  

**Citation**: Trajectory R20 (steps 1–4) demonstrates the rule’s success.
</trajectory_skill>