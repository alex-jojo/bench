---
name: dependency-fp07-r01
description: |
  Provisional Skill: Floor Slab Construction Workflow
---

### Provisional Skill: Floor Slab Construction Workflow  
**Supported Rules:**  
1. **Sequence Dependency:** Building floor slabs (`build_floor_slabs`) requires prior completion of room boundary tracing (`trace_rooms`) and wall footprint construction (`build_wall_footprints`). This is evidenced by trajectory R01, where `trace_rooms` (step 6) and `build_wall_footprints` (step 5) precede `build_floor_slabs` (step 7).  
2. **Intermediate Steps:** The workflow necessitates assembling sheets (`stitch_sheets`), extracting wall axes (`extract_wall_axes`), splitting intersections (`split_intersections`), and welding endpoints (`weld_endpoints`) to form a coherent wall network (`wall_network`). These steps are validated in R01, where these tools are executed sequentially to enable subsequent operations.  
3. **Calibration Prerequisite:** The starting stock includes pre-calibrated fragments (`east_metric`, `west_metric`), suggesting that calibration (`calibrate_east_sheet`, `calibrate_west_sheet`) is not required in this instance. However, this does not rule out its necessity in other cases.  

**Unresolved Cases:**  
- **Extrusion Necessity:** The trajectory does not involve `extrude_walls` or `cut_openings`, yet floor slabs are completed. This implies that wall footprints alone may suffice in some scenarios, but alternative workflows involving extruded walls or openings might exist.  
- **Alternative Calibration Paths:** While pre-calibrated sheets are used here, other instances might require explicit calibration steps (e.g., `calibrate_mosaic`) to align fragments.  

**Observations:**  
- Trajectory R01 successfully completes the task without irreversible failures, confirming the validity of the sequence.  
- The `publish` tool is applied only after `floor_slabs` is generated, ensuring all required outputs are present.  

**Applicability:** This workflow applies to instances with pre-calibrated fragments and where wall footprints and room boundaries are directly derivable from the plan. It does not generalize to cases requiring extrusion or additional calibration.
