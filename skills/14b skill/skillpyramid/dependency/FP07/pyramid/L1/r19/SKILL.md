---
name: dependency-fp07-r19
description: |
  Provisional Skill: Floor-Plan Assembly Workflow
---

### Provisional Skill: Floor-Plan Assembly Workflow

**Established Rules from Observations (Trajectory R19):**  
1. **Calibration and Assembly Sequence**:  
   - Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching them (`stitch_sheets`) produces an `assembled_plan`, which is required before extracting wall axes (`extract_wall_axes`).  
   - [reuse skill: wall-network-and-room-boundary-processing-pipeline | when: wall_axes + assembled_plan available | provides: room_boundaries + wall_footprints]  

2. **Publication Requirements**:  
   - The `publish` tool failed because the required `complete_model` output (rooms + walls with openings) was not confirmed. The inventory lacked `floor_slabs` and `walls_with_openings` at submission.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled Out**:  
  - Publishing without `floor_slabs` and `walls_with_openings` is invalid (observed in R19).  
  - Repeating completed operations (e.g., re-calibrating sheets) voids the candidate (per public instructions).  

- **Untested Possibilities**:  
  - Whether `extrude_walls` (to generate `wall_solids`) and `cut_openings` (requiring `door_positions` from `resolve_door_positions`) are mandatory for `walls_with_openings`.  
  - Alternative paths to `complete_model` (e.g., skipping `wall_network` if `wall_footprints` suffice).  

**Constraints and Alternatives**:  
- A single trajectory cannot confirm if `build_wall_footprints` alone satisfies wall requirements or if `extrude_walls` and `cut_openings` are also needed.  
- The `trace_rooms` tool (producing `room_boundaries`) and `build_floor_slabs` may be required for floors but were not executed in R19.  

**Applicability**:  
This skill applies to tasks requiring floor-wall assembly with openings. Future steps should verify if `walls_with_openings` depends on `resolve_door_positions` and `cut_openings`, and whether `floor_slabs` requires `trace_rooms`.
