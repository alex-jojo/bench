---
name: dependency-fp09-r01
description: |
  Provisional Skill: Door Position Resolution via Assembled Plan and Wall Network
---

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

## Workflow
1. [reuse skill: wall-network-calibration-and-construction | when: calibrated fragments and assembled plan are available | provides: wall_network]  
2. Execute `resolve_door_positions` using the produced `wall_network` and `assembled_plan` to determine door placements.
