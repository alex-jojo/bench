<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution via Room Tracing and Calibration  
**Supported Rules:**  
1. **Sequential Dependency:** To produce `door_positions`, the steps `trace_rooms` (generating `room_boundaries`) and `resolve_door_positions` must be executed in sequence.  
2. **Calibration Prerequisite:** `calibrate_mosaic` (producing `metric_mosaic`) is required before `trace_rooms` to align the plan for room boundary detection.  
3. **Wall Network Preparation:** `split_intersections`, `weld_endpoints`, and `extract_wall_axes` must precede `trace_rooms` to ensure a coherent wall network (`wall_network`).  

**Applicability:**  
This sequence applies when the starting inventory includes `assembled_plan` and `source_sheets`, and the target output is `door_positions`. The trajectory (R01) validates this path, as all steps were executed without failure, culminating in a successful publication.  

**Unresolved Cases:**  
- **Alternative Calibration Paths:** The use of `calibrate_mosaic` might not always be necessary if `assembled_plan` already contains metric data. However, the trajectory rules out skipping this step in this instance.  
- **Parallel Processing:** The order of `split_intersections` and `weld_endpoints` could theoretically be reordered, but the trajectory’s success confirms the observed sequence.  

**Evidence-Ruled Out:**  
- `resolve_door_positions` cannot be executed without `room_boundaries` (produced by `trace_rooms`).  
- `trace_rooms` requires a fully resolved wall network (`wall_network`), invalidating shortcuts like omitting `split_intersections` or `weld_endpoints`.  

**Caveat:** This skill is provisional and derived from a single successful trajectory. Variations in starting inventory or target outputs may necessitate adjustments.
</trajectory_skill>

<trajectory_skill id="R02">


### Skill: **Cut Openings After Resolving Door Positions**  
**Applicability**: When the target deliverable requires `walls_with_openings`, ensure `resolve_door_positions` is completed before invoking `cut_openings`.  

**Observations**:  
- The trajectory failed to produce `walls_with_openings` (required output) despite completing `resolve_door_positions` (step 7).  
- The missing step `cut_openings` (which produces `walls_with_openings`) was never executed, leading to publication rejection (step 8).  
- The inventory at step 7 included `wall_solids` (prerequisite for `cut_openings`), but the tool was not applied.  

**Untested Possibility**:  
- Could alternative tools (e.g., `build_wall_footprints`, `extrude_walls`) implicitly handle openings?  
**Evidence Rules Out**:  
- The required output `walls_with_openings` is exclusively produced by `cut_openings`, as confirmed by tool definitions. No other tool generates this artifact.  

**Alternative Explanations**:  
- The sequence might require additional steps (e.g., calibrating sheets or tracing rooms) to validate door positions, but the trajectory’s failure isolates `cut_openings` as the critical missing operation.  

**Rule**:  
If `resolve_door_positions` is completed and `wall_solids` exist, execute `cut_openings` to generate `walls_with_openings`. This step is mandatory for the deliverable and cannot be inferred from prior operations.  

**Citation**: Trajectory `R02` (FP04) demonstrates the necessity of `cut_openings` for success, as its absence directly caused publication rejection.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill: **Resolving Door Positions Requires Explicit Tool Use**

**Supported Rules:**  
1. **Critical Step for Door Positions:** The `resolve_door_positions` tool is necessary to generate `door_positions`, which is the required output for the task. This step must be executed **before** publication.  
   - **Applicability:** When the target deliverable is `door_positions`, this tool must be used with valid inputs (e.g., `wall_solids` or `wall_network`).  
   - **Evidence:** The trajectory failed to produce `door_positions`, leading to a rejected publication. The missing `resolve_door_positions` step directly caused the task failure.  

2. **Dependency on Wall Network:** The `resolve_door_positions` tool requires prior processing to create a coherent wall structure (e.g., `wall_network` from `weld_endpoints`).  
   - **Applicability:** Ensure `wall_network` or equivalent is available before invoking `resolve_door_positions`.  
   - **Evidence:** The trajectory included `weld_endpoints` (producing `wall_network`) but skipped `resolve_door_positions`, leaving the required output unfulfilled.  

**Unresolved Cases:**  
- **Alternative Inputs:** Could `door_positions` be derived from other outputs (e.g., `wall_solids` or `assembled_plan`)? The evidence rules this out, as `resolve_door_positions` is the **only tool** producing `door_positions` in the toolset.  
- **Order of Operations:** While `split_intersections` and `weld_endpoints` are valid steps, their placement does not replace the necessity of `resolve_door_positions` for the task.  

**Trajectory Analysis (R06):**  
- **Observation:** The trajectory completed `split_intersections`, `weld_endpoints`, and `build_wall_footprints` but omitted `resolve_door_positions`, resulting in a missing required output.  
- **Outcome:** The publication was rejected due to the absence of `door_positions`, confirming the criticality of the missing step.  

**Recommendation:**  
Always verify the presence of `resolve_door_positions` in the workflow when `door_positions` is required. This step cannot be inferred from other outputs and must be explicitly executed.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Wall Openings Workflow  
**Rule**: To produce `walls_with_openings`, first execute `build_wall_footprints`, then `extrude_walls`, followed by `resolve_door_positions`, and finally `cut_openings`. This sequence ensures wall solids are generated, door positions are resolved, and openings are accurately cut.  

**Applicability**: Validated in trajectory **R19** (FP04), where this sequence successfully fulfilled the work order for "Deliver the walls with all scheduled openings cut." The steps were executed in order, and the final `publish` action was accepted.  

**Untested Possibilities**:  
- Alternative paths might exist (e.g., using `wall_network` directly instead of `build_wall_footprints`).  
- The role of `assembled_plan` or `metric_mosaic` in this workflow remains unexplored.  

**Ruled Out Cases**:  
- Repeating `cut_openings` after `walls_with_openings` is already produced would void the candidate (per the "single-use" constraint).  
- Skipping `resolve_door_positions` would leave openings unlocated, making `cut_openings` infeasible.  

**Preserved Alternatives**:  
- The dependency on `build_wall_footprints` may not always be required (e.g., if `wall_solids` is already available).  
- `resolve_door_positions` could theoretically be reordered relative to `extrude_walls` in some contexts.  

**Caveat**: This sequence works for the given instance but does not generalize to all scenarios.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Wall Openings Workflow  
**Rule:** To produce `walls_with_openings`, first extrude walls into `wall_solids`, resolve door positions via `resolve_door_positions`, then cut openings using `cut_openings`. This sequence is required when `door_positions` and `wall_solids` are not pre-existing in the inventory.  

**Applicability:**  
- **Established by observations:** Trajectory R20’s success confirms that `cut_openings` depends on both `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`). The step-by-step completion of these tools before `publish` aligns with the required output `walls_with_openings`.  
- **Untested possibility:** Could `resolve_door_positions` be bypassed if door placements are pre-defined? This case rules out such a shortcut, as `door_positions` was explicitly generated.  
- **Alternative explanations:** If `door_positions` were already available in starting_stock, `resolve_door_positions` might be skipped. However, this instance’s starting_stock lacks it, making the observed sequence mandatory here.  

**Limitation:** This rule applies to cases where `wall_solids` and `door_positions` are not pre-existing. Other workflows might vary based on initial inventory.  

**Citation:** Trajectory R20 (instance FP04) demonstrates the validated sequence, with `process_score` reaching 1.0 upon successful publication.
</trajectory_skill>