---
name: dependency-fp09-r02
description: |
  Provisional Skill: Floor Slab Construction Workflow
---

### Provisional Skill: Floor Slab Construction Workflow  
**Supported Rules:**  
1. **Calibration and Assembly**: To generate `floor_slabs`, the east and west fragments must first be calibrated (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitched into an `assembled_plan`. This ensures alignment of coordinate systems.  
2. **Wall Network Formation**: Extracting wall axes (`extract_wall_axes`), splitting intersections (`split_intersections`), and welding endpoints (`weld_endpoints`) are required to create a coherent `wall_network`, which is a prerequisite for tracing rooms.  
3. **Room Boundaries and Floor Slabs**: Tracing rooms (`trace_rooms`) produces `room_boundaries`, which directly feeds into building floor slabs (`build_floor_slabs`).  

**Observations Establish:**  
- The trajectory confirms that calibrating both fragments (`east_metric`, `west_metric`) and stitching them (`assembled_plan`) is critical for subsequent steps.  
- The sequence `extract_wall_axes → split_intersections → weld_endpoints` is necessary to form a valid `wall_network` before tracing rooms.  
- `trace_rooms` and `build_floor_slabs` are consecutive steps, with no alternative tools listed in the tools list for room boundary detection or slab construction.  

**Unresolved Cases:**  
- **Alternative Calibration**: If starting stock included pre-calibrated fragments (e.g., `east_metric` and `west_metric`), the `calibrate_east_sheet`/`calibrate_west_sheet` steps could be omitted. However, this trajectory explicitly requires calibration.  
- **Direct Floor Slab Construction**: The `build_floor_slabs` tool depends on `room_boundaries`, which may theoretically be derived from other methods (e.g., `wall_solids` + `cut_openings`), but the evidence here only validates the `trace_rooms` pathway.  

**Tested vs. Untested Possibilities:**  
- **Tested**: The workflow in this trajectory succeeds, confirming the necessity of the ordered steps.  
- **Untested**: Using `wall_solids` with `cut_openings` to infer room boundaries (instead of `trace_rooms`) remains unvalidated in this instance.  

**Applicability**: This skill applies to work orders requiring `floor_slabs` as the deliverable, provided the starting stock includes source sheets and at least one calibrated fragment.
