---
name: dependency-fp09-r02
description: |
  Provisional Skill: Floor Slab Construction Workflow with Reused Wall Openings
---

### Provisional Skill: Floor Slab Construction Workflow with Reused Wall Openings  
**Supported Rules**:  
1. **Calibration and Assembly**: To generate `floor_slabs`, the east fragment must first be calibrated (`calibrate_east_sheet`) and stitched with the west fragment (`stitch_sheets`) to produce an `assembled_plan`. This establishes a unified coordinate system for subsequent operations.  
2. **Wall Network Formation**: Extracting wall axes (`extract_wall_axes`), splitting intersections (`split_intersections`), and welding endpoints (`weld_endpoints`) are required to create a coherent `wall_network`, which is prerequisites for identifying room boundaries.  
3. **Room Boundaries and Slab Generation**: Tracing rooms (`trace_rooms`) produces `room_boundaries`, which directly enables `build_floor_slabs` to generate the final deliverable.  

**Applicability**:  
- This sequence is valid for instances where the starting stock includes `source_sheets` and `west_metric`, and the east fragment requires calibration.  
- The `publish` tool can only be used after `floor_slabs` is confirmed in the inventory.  

**Unresolved Cases**:  
- **Alternative Paths**: If the starting stock already includes a calibrated east fragment or an assembled plan, steps like `calibrate_east_sheet` or `stitch_sheets` might be skipped. However, this trajectory rules out such shortcuts for the recorded conditions.  
- **Missing Inputs**: If `west_metric` is absent, the `stitch_sheets` step would fail, but this is not tested in the provided example.  

**Cited Evidence**:  
- Trajectory `R02` (FP09) demonstrates the sequence’s success, with all steps completing without irreversible failures.  
- The final `publish` action confirms `floor_slabs` as the sole required output, validating the workflow’s completeness.  

**Note**: This skill is instance-specific and cannot generalize to all scenarios. Other workflows may exist depending on starting stock or tool availability.

[reuse skill: wall-openings-workflow | when: wall_network is available | provides: walls_with_openings]
