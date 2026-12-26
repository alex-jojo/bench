<trajectory_skill id="R01">


### Provisional Skill: Door Position Resolution via Assembled Plan and Wall Network  
**Supported Rules**:  
1. **Sequence Dependency**: To resolve door positions (`door_positions`), the assembled plan (`assembled_plan`) and wall network (`wall_network`) must first be generated. This is confirmed by the trajectory's steps, where `resolve_door_positions` is executed after `stitch_sheets`, `extract_wall_axes`, `split_intersections`, and `weld_endpoints`.  
2. **Calibration Prerequisite**: Calibrating both fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) is required to produce the assembled plan, as evidenced by the `stitch_sheets` step relying on `east_metric` and `west_metric`.  
3. **Wall Network Necessity**: The wall network (`wall_network`) derived from splitting axes and welding endpoints is critical for accurate door position calculation, as the trajectory explicitly uses `wall_network` as an input to `resolve_door_positions`.  

**Observations**:  
- The trajectory successfully completes all steps in the sequence above, culminating in a publication-accepted deliverable (`door_positions`).  
- The process score increases incrementally with each step, confirming that each operation was valid and contributed to the final outcome.  

**Unresolved Cases**:  
- **Alternative Order**: Could `resolve_door_positions` be executed earlier if wall axes were directly used? The evidence rules this out, as the trajectory explicitly requires the wall network (`wall_network`) as an input, not just `wall_axes`.  
- **Missing Inputs**: If `assembled_plan` or `wall_network` were absent, `resolve_door_positions` would fail. This is validated by the trajectory’s failure to produce `door_positions` without these dependencies.  

**Applicability**: This skill applies to work orders requiring door position tables where the input includes fragmented drawings (e.g., east/west sheets) and wall-based geometry. It does not apply to cases where door positions are derived from non-wall-based data (e.g., direct 3D modeling).  

**Citation**: Trajectory `R01` (FP09 instance) demonstrates this sequence as a valid path to task success.
</trajectory_skill>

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

<trajectory_skill id="R12">


### Provisional Skill: Door Position Resolution via Wall Network Construction  
**Supported Rules**:  
1. **Sequence Dependency**: To produce `door_positions`, the steps `extract_wall_axes`, `split_intersections`, `weld_endpoints`, and `resolve_door_positions` must be executed in order. This sequence constructs a coherent wall network (`wall_network`) required for resolving door positions.  
2. **Intermediate Outputs**: The outputs `wall_axes`, `split_axes`, and `wall_network` are critical intermediates for `resolve_door_positions`. Their absence would prevent the final step.  

**Observations Established**:  
- The trajectory confirms that `resolve_door_positions` (step 4) succeeds only after `weld_endpoints` (step 3) completes, producing `wall_network`.  
- The required output `door_positions` is generated in step 4, validated by the publication acceptance (step 5).  

**Untested Possibilities**:  
- Alternative sequences (e.g., skipping `split_intersections`) might still yield `door_positions`, but this instance does not test such paths.  
- The necessity of `wall_network` for `resolve_door_positions` is inferred here but not universally proven.  

**Ruled Out Cases**:  
- Reusing incomplete intermediates (e.g., `wall_axes` without `split_intersections`) would fail, as evidenced by the trajectory’s success relying on full wall network construction.  

**Alternative Explanations**:  
- The workflow might work with fewer steps in other contexts, but this instance’s success depends on the observed sequence. A single example cannot confirm or deny broader applicability.  

**Applicability**: Valid for this instance’s conditions (assembled_plan, east/west metrics). Not a universal rule.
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