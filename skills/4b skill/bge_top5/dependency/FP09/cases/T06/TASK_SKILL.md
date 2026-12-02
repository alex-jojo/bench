<trajectory_skill id="R01">


**Provisional Skill:**  
The trajectory establishes that resolving door positions (`door_positions`) is achievable by sequentially calibrating fragments (`calibrate_west_sheet`, `calibrate_east_sheet`), stitching them into an assembled plan (`stitch_sheets`), extracting and splitting wall axes (`extract_wall_axes`, `split_intersections`), welding endpoints into a coherent wall network (`weld_endpoints`), and finally resolving door positions in model coordinates (`resolve_door_positions`). This sequence ensures the required output (`door_positions`) is generated and validated through intermediate steps.  

**Supported Rules:**  
1. **Tool Dependency Chain:** `resolve_door_positions` requires prior outputs like `wall_network`, `split_axes`, and `assembled_plan` (confirmed in step 6).  
2. **Single-Use Processing:** All tools in the trajectory were applied once, with no repeated or missing inputs (e.g., `calibrate_west_sheet` and `calibrate_east_sheet` were not repeated).  
3. **Publish Condition:** `publish` was called only after all required outputs (`door_positions`) were confirmed in `available_outputs`.  

**Untested Possibility:**  
Could `resolve_door_positions` succeed without prior `weld_endpoints` or `split_intersections`? The trajectory assumes these steps are necessary for accurate door positioning, but this remains untested.  

**Evidence-Ruled-Out Case:**  
Failure to calibrate fragments (`calibrate_west_sheet`, `calibrate_east_sheet`) would prevent `stitch_sheets` from producing `assembled_plan`, thereby invalidating subsequent steps. The trajectory’s success confirms calibration is critical.  

**Unresolved Case:**  
If `door_positions` were generated without `wall_network` (e.g., via alternative axis processing), would it still meet the target? The trajectory’s success does not rule out this alternative explanation.  

**Trajectory ID:** R01 | **Observations:** All steps completed without failure, `door_positions` confirmed in `available_outputs`, and `publish` accepted.
</trajectory_skill>

<trajectory_skill id="R05">


**Provisional Skill:**  
The sequence of operations `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings` reliably produces `walls_with_openings` when executed in order, given the starting stock includes `wall_axes`, `split_axes`, and `wall_network`.  

**Observations Establish:**  
- The required output `walls_with_openings` is generated via `cut_openings` after resolving door positions (`resolve_door_positions`) and extruding walls (`extrude_walls`).  
- The starting stock includes `wall_axes` and `split_axes`, which are prerequisites for wall modeling, confirming the feasibility of the workflow.  
- The final `publish` action succeeds, validating that all artifacts for the deliverable are present.  

**Untested Possibility:**  
Could `cut_openings` produce `walls_with_openings` without first resolving door positions? The trajectory relies on `resolve_door_positions` to generate `door_positions`, which are necessary for accurate cutting. However, this dependency is not explicitly tested in the evidence.  

**Ruled Out Explanation:**  
Reusing `wall_solids` without `resolve_door_positions` would lack positional data for openings, making `cut_openings` ineffective. The trajectory’s success hinges on resolving door positions to define opening locations.  

**Alternative Explanation:**  
The workflow assumes `wall_axes` and `split_axes` provide sufficient geometric context for `extrude_walls` and `cut_openings`, but alternative axis configurations (e.g., unsplit axes) might yield different results untested here.
</trajectory_skill>

<trajectory_skill id="R12">


**Skill:**  
The sequence of processing steps—`extract_wall_axes`, `split_intersections`, `weld_endpoints`, and `resolve_door_positions`—is required to generate `door_positions` in model coordinates when `assembled_plan`, `east_metric`, and `west_metric` are available.  

**Observations:**  
- **Confirmed:** `door_positions` was successfully produced via `resolve_door_positions` (step 4) after earlier steps (steps 1–3) completed without failure.  
- **Rules out:** Repeating prior steps (e.g., `extract_wall_axes` again) or skipping `split_intersections` would void the candidate, as processing is single-use and irreversible.  
- **Unresolved:** Alternative paths (e.g., using `calibrate_mosaic` or `trace_rooms` instead of `split_intersections`) could theoretically yield `door_positions`, but no evidence confirms this.  

**Applicability:**  
This skill applies when `assembled_plan`, `east_metric`, and `west_metric` are in the inventory, and the target is `door_positions`. The trajectory confirms that the specified steps are sufficient to achieve the goal.  

**Trajectory ID:** R12  
**Key Output:** `door_positions` (step 4)  
**Work Units Consumed:** 12 (initial: 12 → final: 8).
</trajectory_skill>

<trajectory_skill id="R14">


**Provisional Skill: Wall Model Preparation Sequence**  
**Supported Rules:**  
1. **Order of Operations:** `split_intersections` and `weld_endpoints` must precede `resolve_door_positions` to ensure accurate door positioning.  
2. **Dependency Chain:** `extrude_walls` requires `wall_axes` and `wall_network` (from prior steps) to generate `wall_solids`.  
3. **Final Output Dependency:** `cut_openings` is only valid after `extrude_walls` and `resolve_door_positions` to ensure openings are aligned with walls.  

**Observations Establish:**  
- The trajectory successfully produced `walls_with_openings` via the sequence:  
  `split_intersections` → `weld_endpoints` → `resolve_door_positions` → `extrude_walls` → `cut_openings`.  
- Starting stock included `wall_axes` and `assembled_plan`, enabling the workflow without missing inputs.  
- `publish` was triggered only after all required outputs (including `walls_with_openings`) were confirmed in the inventory.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `resolve_door_positions` be applied before `split_intersections`? The trajectory’s success does not rule this out, but the evidence confirms that the tested order (split → weld → resolve) is valid.  
- **Ruled Out:** Reusing `wall_solids` without `wall_network` (e.g., skipping `weld_endpoints`) would fail, as the inventory lacked `wall_network` in the initial steps.  

**Alternative Explanations:**  
- The success of `cut_openings` relies on `wall_solids` being fully formed, which depends on `extrude_walls` and `wall_network`.  
- `assembled_plan` (from starting stock) may have been used implicitly in `stitch_sheets` or `calibrate_mosaic`, but this is unconfirmed.  

**Trajectory ID:** R14  
**Key Output:** `walls_with_openings` (required_output) was confirmed in the final inventory.
</trajectory_skill>

<trajectory_skill id="R16">


**Provisional Skill:**  
The trajectory establishes that the sequence of processing operations (weld_endpoints → resolve_door_positions → trace_rooms → build_floor_slabs → build_wall_footprints → extrude_walls → cut_openings → publish) is necessary to produce the `complete_model` deliverable. The final `publish` action confirms that all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `wall_network`, etc.) are in the inventory, satisfying the work order's target.  

**Observed Rules:**  
1. **Sequential Dependency:** `weld_endpoints` (producing `wall_network`) must precede `resolve_door_positions` (needing `wall_network` for door positioning).  
2. **Required Outputs:** `assembled_plan` (from starting_stock) and `split_axes`, `wall_axes` (from starting_stock) are reused to enable subsequent steps.  
3. **Final Validation:** `publish` is only triggered when all artifacts (e.g., `floor_slabs`, `walls_with_openings`) are confirmed in `available_outputs`.  

**Untested Possibility:**  
Could `calibrate_mosaic` (producing `metric_mosaic`) be used instead of `stitch_sheets` (producing `assembled_plan`) to achieve the final deliverable? The trajectory uses `assembled_plan` from starting_stock, but the evidence does not rule out alternative calibration workflows.  

**Ruled Out:**  
The need to calibrate the mosaic (`calibrate_mosaic`) is unnecessary here, as `assembled_plan` is already available in the starting_stock, eliminating the requirement to register fragments via `stitch_sheets`.  

**Alternative Explanations:**  
- The order of `trace_rooms` and `build_floor_slabs` could theoretically be reversed, but the trajectory’s success implies the current sequence is valid.  
- `cut_openings` depends on `wall_solids` (from `extrude_walls`), which is explicitly produced in the trajectory.
</trajectory_skill>