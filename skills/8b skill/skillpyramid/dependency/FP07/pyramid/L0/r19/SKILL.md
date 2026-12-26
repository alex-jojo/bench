---
name: dependency-fp07-r19
description: |
  Provisional Skill: Floor-Plan Completion Workflow
---

### Provisional Skill: Floor-Plan Completion Workflow  
**Supported Rules:**  
1. **Calibration and Assembly:** Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching sheets (`stitch_sheets`) are prerequisites for assembling the plan (`assembled_plan`).  
2. **Wall Network Construction:** Extracting axes (`extract_wall_axes`), splitting intersections (`split_intersections`), welding endpoints (`weld_endpoints`), and building wall footprints (`build_wall_footprints`) are required to form a valid wall network (`wall_network`).  
3. **Missing Components:** The trajectory lacks steps to generate floor slabs (`build_floor_slabs`) and wall solids (`extrude_walls`), which are critical for the `complete_model` deliverable.  

**Applicability:**  
- Valid for workflows requiring calibration, assembly, and wall network construction.  
- **Rules Out:** The absence of `build_floor_slabs` and `extrude_walls` directly explains the publication rejection (`process_score = 0.5`), as these steps are necessary for the `complete_model`.  
- **Unresolved Cases:** The order of operations (e.g., whether `resolve_door_positions` or `cut_openings` should precede wall extrusion) remains untested.  

**Observations from Trajectory R19:**  
- `assembled_plan` and `wall_network` were successfully generated but incomplete without floor/wall solids.  
- `publish` failed due to missing `floor_slabs` and `wall_solids`, which are not produced in this trajectory.  

**Alternative Explanations:**  
- The workflow might require additional steps (e.g., `trace_rooms` or `cut_openings`) not included here.  
- The rejection could stem from missing calibration (e.g., `calibrate_west_sheet` was not used, though `west_metric` was in starting stock).  

**Citation:** Trajectory R19 (FP07) demonstrates that calibration, assembly, and wall network construction are sufficient for partial progress but insufficient for final delivery without floor/wall solids.
