---
name: dependency-fp01-r02
description: |
  Provisional Skill: Building Floor Slabs Requires Sequential Wall and Room Analysis
---

### Provisional Skill: Building Floor Slabs Requires Sequential Wall and Room Analysis  
**Supported Rules**:  
1. **Calibration and Assembly**: To produce `floor_slabs`, the east and west fragments must first be calibrated (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitched into an assembled plan (`stitch_sheets`).  
2. **Wall Network Construction**: Wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and welded endpoints (`weld_endpoints`) are prerequisites for forming a coherent wall network (`wall_network`).  
3. **Room Boundaries**: Tracing rooms (`trace_rooms`) generates `room_boundaries`, which are required to build floor slabs (`build_floor_slabs`).  

**Observations**:  
- The trajectory successfully completes the task by following this sequence, confirming the necessity of each step.  
- The `floor_slabs` output is only produced after `room_boundaries` are traced, establishing a dependency.  

**Untested Possibilities**:  
- Could `trace_rooms` be omitted if room boundaries are inferred from other data? The evidence here rules this out, as `room_boundaries` is explicitly required.  
- Could wall network steps be skipped? The trajectory shows `wall_network` is a prerequisite for `floor_slabs`, but this may depend on specific instance rules.  

**Reservations**:  
- This sequence works for `FP01`, but alternative workflows (e.g., using `extrude_walls` before `trace_rooms`) might exist in other instances.  
- The role of `calibrate_mosaic` or `resolve_door_positions` is unresolved in this trajectory.  

**Applicability**: Valid for cases where `starting_stock` includes `source_sheets` and at least one metric fragment (e.g., `west_metric`).
