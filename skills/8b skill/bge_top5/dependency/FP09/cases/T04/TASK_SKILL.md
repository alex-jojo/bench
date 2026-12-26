<trajectory_skill id="R03">


### Provisional Skill: **Floor Slabs Construction as a Required Step**

#### **Established Observations**  
The trajectory demonstrates that resolving door positions, tracing rooms, building wall footprints, extruding walls, and cutting openings are sufficient to generate intermediate outputs (`door_positions`, `room_boundaries`, `wall_solids`, `walls_with_openings`). However, **publication was rejected**, indicating that the `complete_model` required additional steps not executed in this instance.  

The **starting_stock** included `assembled_plan`, `wall_network`, and calibrated fragments (`east_metric`, `west_metric`), but **`floor_slabs`** were absent. This absence aligns with the rejection, as the target deliverable explicitly requires "room floors and walls with all scheduled door openings."  

#### **Tested Possibility**  
The sequence of steps up to `cut_openings` is valid and contributes to the required deliverable. However, the **missing `floor_slabs`** (produced by `build_floor_slabs`) directly correlates with the publication rejection. This establishes that **floor slabs are a required component** of the final model.  

#### **Unconfirmed Possibility**  
The trajectory did not execute `calibrate_mosaic` or `build_floor_slabs`, leaving uncertainty about whether **calibration of the assembled plan** is mandatory. While `assembled_plan` exists, the absence of `metric_mosaic` (produced by `calibrate_mosaic`) could imply a dependency. However, the rejection in this case **does not definitively rule out** the possibility that calibration is optional, as the error may stem solely from missing floor slabs.  

#### **Alternative Explanations**  
1. **Floor Slabs as Mandatory**: The rejection confirms that `floor_slabs` are required for `complete_model`.  
2. **Calibration as Optional**: The absence of `calibrate_mosaic` does not conclusively invalidate its necessity, as the trajectory did not test this path.  
3. **Interdependency of Steps**: The workflow assumes `floor_slabs` must be built after `walls_with_openings`, but this order is not explicitly validated in the evidence.  

#### **Applicability**  
This skill applies to instances where the target deliverable includes "room floors and walls" and where `floor_slabs` are not already present in the starting stock. It does **not** apply to cases where `floor_slabs` are pre-existing or where calibration is explicitly required by the work order.  

#### **Citation**  
Trajectory `R03` (FP09) confirms that missing `floor_slabs` leads to publication rejection, while the absence of `calibrate_mosaic` remains untested.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Wall Openings Require Extrusion and Cutting  
**Supported Rules**:  
1. **Extrusion Precedes Openings**: To produce `walls_with_openings`, the intermediate output `wall_solids` must first be generated via `extrude_walls`.  
2. **Cutting Depends on Door Positions**: The `cut_openings` tool requires `door_positions` (already in starting_stock) and `wall_solids` to execute.  
3. **Missing Steps Cause Rejection**: The trajectory failed to execute `extrude_walls` or `cut_openings`, leaving `walls_with_openings` unproduced, leading to publication rejection.  

**Observations**:  
- The trajectory included `build_wall_footprints` (producing `wall_footprints`) but skipped `extrude_walls`, which is critical for generating `wall_solids`.  
- `door_positions` was present in starting_stock, but without `wall_solids`, `cut_openings` could not proceed.  
- The final `publish` action failed because `walls_with_openings` was missing from the inventory.  

**Unresolved Cases**:  
- **Alternative Path**: Could `wall_network` or `split_axes` bypass the need for `extrude_walls`? The evidence rules this out, as `wall_solids` is explicitly required for `cut_openings`.  
- **Redundant Steps**: The `trace_rooms` and `build_floor_slabs` steps, while valid, were irrelevant to the required output and did not contribute to the task success.  

**Applicability**: This skill applies to workflows requiring `walls_with_openings` as a deliverable, where `extrude_walls` and `cut_openings` must be executed in sequence after `build_wall_footprints`.  

**Trajectory ID**: R04 (FP09)  
**Outcome**: Task failure due to missing critical steps, not due to invalid actions.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Wall Openings Workflow  
**Rule:** To produce `walls_with_openings`, first execute `build_wall_footprints`, then `extrude_walls`, followed by `resolve_door_positions`, and finally `cut_openings`. This sequence ensures wall solids are generated, door positions are resolved, and openings are cut.  

**Applicability:**  
- **Required Inputs:** `wall_footprints` (from `build_wall_footprints`), `wall_solids` (from `extrude_walls`), and `door_positions` (from `resolve_door_positions`) are prerequisites for `cut_openings`.  
- **Observations:** Trajectory R05 (FP09) validates this sequence, with each step incrementally adding necessary outputs to the inventory. The `cut_openings` step directly produces the target output `walls_with_openings`, confirmed by the publication acceptance.  

**Unresolved Cases:**  
- **Alternative Order:** Could `resolve_door_positions` be executed before `extrude_walls`? The evidence does not test this, so it remains untested.  
- **Dependencies:** The role of `wall_network` (present in starting_stock) in `resolve_door_positions` is implicit but not explicitly validated.  

**Excluded Possibility:**  
- **Missing Precedence:** Attempting `cut_openings` without `wall_solids` or `door_positions` would fail, as shown by the irreversible failure rule in the context.  

**Note:** This skill is provisional and applies to cases with similar starting_stock and target outputs. Single examples cannot establish universal rules.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: Completing a Floor-Plan Model  
**Supported Rules**:  
1. **Stitch Sheets → Extract Wall Axes → Split Intersections → Weld Endpoints**: These steps establish a coherent wall network (`wall_network`) by aligning fragments and resolving axis intersections.  
2. **Resolve Door Positions → Cut Openings**: Door positions (`door_positions`) must be applied to wall solids to generate `walls_with_openings`, a required artifact for the final model.  
3. **Trace Rooms → Build Floor Slabs**: Room boundaries (`room_boundaries`) are prerequisites for constructing floor slabs (`floor_slabs`).  

**Applicability**:  
- The trajectory **R08** demonstrates that stitching sheets and extracting axes are foundational but insufficient.  
- The rejection of publication in **R08** rules out skipping **`cut_openings`** (to create `walls_with_openings`) and **`extrude_walls`** (to generate `wall_solids`). These steps are critical for integrating door openings into walls.  
- **Unresolved Case**: The trajectory omitted `extrude_walls` and `cut_openings`, leaving `wall_network` without solid geometry. This suggests that `wall_solids` must precede `cut_openings` to enable openings.  

**Alternative Explanations**:  
- The rejection might also stem from missing `metric_mosaic` (calibration of the assembled plan), though the trajectory’s starting stock included `east_metric` and `west_metric`.  
- `build_floor_slabs` could depend on `wall_solids` and `room_boundaries`, both of which were incomplete in **R08**.  

**Citation**: Trajectory **R08** (failed publication) confirms that `cut_openings` and `extrude_walls` are required but untested in this instance.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Sequential Construction of Floor and Wall Elements with Door Openings  

**Supported Rules:**  
1. **Floor and Wall Foundation:**  
   - `build_floor_slabs` must precede `extrude_walls` to establish floor slabs and wall solids.  
   - `build_wall_footprints` and `extrude_walls` are required to generate wall solids (`wall_solids`) before cutting openings.  
   - **Observation (R18):** The trajectory confirms that `build_floor_slabs` (step 1) and `extrude_walls` (step 3) are critical for producing `floor_slabs` and `wall_solids`, which are prerequisites for `cut_openings` (step 5).  

2. **Door Positioning and Openings:**  
   - `resolve_door_positions` must occur before `cut_openings` to locate openings in model coordinates.  
   - **Observation (R18):** The sequence `resolve_door_positions` (step 4) → `cut_openings` (step 5) successfully produces `walls_with_openings`, validating this dependency.  

3. **Publication Dependency:**  
   - `publish` requires all artifacts (`floor_slabs`, `wall_solids`, `walls_with_openings`, etc.) to be present.  
   - **Observation (R18):** The final `publish` (step 6) is accepted only after all required outputs are available, confirming this rule.  

**Untested Possibilities:**  
- Alternative ordering of `build_wall_footprints` and `extrude_walls` (e.g., extruding walls before footprints) might be viable but is not tested here.  
- Using `split_intersections` or `weld_endpoints` could modify wall networks but is not required in this trajectory.  

**Evidence Rules Out:**  
- Skipping `resolve_door_positions` would prevent accurate opening placement (confirmed by the successful `cut_openings` in R18).  
- Reusing uncalibrated sheets (e.g., `source_sheets`) without `stitch_sheets` or `calibrate_*` tools would fail, as the starting stock includes calibrated metrics (`east_metric`, `west_metric`).  

**Applicability:**  
This skill applies to work orders requiring floor slabs, wall solids, and door openings, provided starting stock includes `assembled_plan`, `split_axes`, and calibrated fragments.  

**Unresolved Cases:**  
- Whether `trace_rooms` or `extract_wall_axes` could replace `build_wall_footprints` in certain configurations.  
- The necessity of `weld_endpoints` for wall networks in scenarios with fewer intersections.
</trajectory_skill>