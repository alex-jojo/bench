---
name: dependency-fp09-r11
description: |
  Provisional Skill: Floor Slab Construction Workflow with Reused Wall Network Construction
---

### Provisional Skill: Floor Slab Construction Workflow with Reused Wall Network Construction  
**Supported Rules:**  
1. **Dependency Chain for Floor Slabs:**  
   - `floor_slabs` requires `room_boundaries`, which depend on a fully formed `wall_network`.  
   - `wall_network` is achieved by reusing the `wall-network-calibration-and-construction` skill, which handles fragment calibration, plan assembly, intersection splitting, and endpoint welding.  

2. **Publication Trigger:**  
   - `publish` is valid only when `floor_slabs` is in the inventory and all prior steps (stitching, axis extraction, network formation, room tracing) are completed.  

**Applicability:**  
This workflow applies to tasks requiring floor slabs for enclosed rooms, given calibrated drawing fragments and a plan assembled via `stitch_sheets`.  

**Unresolved Cases:**  
- **Alternative Order:** Could `trace_rooms` be executed before `split_intersections`? The evidence here rules out this possibility, as `split_intersections` is explicitly called before `trace_rooms` in the successful trajectory.  
- **Missing Inputs:** If `room_boundaries` were missing, `build_floor_slabs` would fail, but this case confirms the chain is valid for the recorded conditions.  

**Citation:**  
Trajectory `R11` (FP09) demonstrates this workflow’s success with a process score of 1.0, confirming the dependency chain and publication rules. A single example does not establish universal applicability but validates these steps for this instance.

## Workflow
1. **Reuse Wall Network Construction**: [reuse skill: wall-network-calibration-and-construction | when: east_metric, west_metric, and assembled_plan are available | provides: wall_network]  
2. **Trace Rooms**: Execute `trace_rooms` to identify room boundaries using the constructed `wall_network`.  
3. **Build Floor Slabs**: Use `build_floor_slabs` to generate floor slabs based on `room_boundaries`.  

## Inputs / Expected Context
- `east_metric` and `west_metric` from fragment calibration  
- `assembled_plan` from sheet registration  
- `wall_axes` for intersection analysis (prerequisite for wall network construction)  
- Validated `room_boundaries` from prior operations  

## Verification
Confirm presence of `wall_network`, `room_boundaries`, and `floor_slabs` in inventory after execution.  

## Constraints / Guardrails
- Requires calibrated fragments, assembled plan, and wall axes as prerequisites  
- Cannot be applied to non-fragmented drawings or incomplete calibration workflows  
- Must precede door resolution and room tracing operations
