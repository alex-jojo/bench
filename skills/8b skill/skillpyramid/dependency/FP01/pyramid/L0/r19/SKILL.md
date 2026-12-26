---
name: dependency-fp01-r19
description: |
  Provisional Skill: **Wall Network Assembly and Calibration Workflow**
---

### Provisional Skill: **Wall Network Assembly and Calibration Workflow**

**Supported Rules:**  
1. **Sequential Calibration:** Calibrate fragmented sheets (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`) before stitching to create an `assembled_plan`.  
2. **Axis Processing Pipeline:** Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to form a coherent `wall_network`.  
3. **Publication Dependency:** The `publish` tool requires **all** required outputs (e.g., `floor_slabs`, `wall_solids_with_openings`, `door_positions`) to be present in the inventory. Missing steps like `build_floor_slabs`, `extrude_walls`, `cut_openings`, or `resolve_door_positions` will result in publication rejection.  

**Applicability:**  
This workflow applies when the starting stock includes source sheets and at least one calibrated fragment (e.g., `west_metric`). It establishes that assembling the plan and creating a wall network are **necessary but insufficient** steps for final publication.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `calibrate_mosaic` or `metric_mosaic` be required in scenarios with more than two fragments?  
- **Evidence Rules Out:** In this case, the absence of `floor_slabs` and `walls_with_openings` directly caused publication failure, confirming these steps are critical for the `complete_model` deliverable.  

**Caveat:** A single trajectory cannot confirm whether intermediate steps like `trace_rooms` or `build_wall_footprints` are always required. Alternative explanations (e.g., different starting stocks) may alter dependencies.  

**Trajectory Reference:** R19 (FP01) demonstrates that the workflow up to `weld_endpoints` achieves 5/12 required operations, but publication fails without additional steps.
