---
name: dependency-fp09-r18
description: |
  Sequential construction of floor and wall elements with door openings, reusing wall network calibration
---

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

## Workflow
1. **Floor Slabs:** Execute `build_floor_slabs` to create foundational floor surfaces.  
2. **Wall Footprints:** Use `build_wall_footprints` to establish base wall outlines.  
3. **Wall Solids:** Run `extrude_walls` to generate full-height wall solids (`wall_solids`).  
4. **Wall Network Construction:**  
   [reuse skill: wall-network-calibration-and-construction | when: wall_solids available | provides: wall_network]  
5. **Door Positioning:** Call `resolve_door_positions` to determine opening locations in model coordinates.  
6. **Cut Openings:** Apply `cut_openings` to create openings in wall solids.  
7. **Finalize:** Use `publish` to export completed artifacts once all dependencies are satisfied.

## Inputs / Expected Context
- `assembled_plan` from sheet registration  
- `split_axes` for intersection analysis  
- Calibrated fragments (`east_metric`, `west_metric`)  
- Wall solids (`wall_solids`) from extrusion  

## Verification
Confirm presence of `walls_with_openings` and all required outputs in inventory after execution.

## Constraints / Guardrails
- Requires wall_solids as input for network calibration  
- Cannot be applied without calibrated fragments or assembled plan  
- Must precede door resolution and final publication
