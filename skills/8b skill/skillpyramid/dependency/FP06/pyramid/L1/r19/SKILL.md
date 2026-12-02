---
name: dependency-fp06-r19
description: |
  Skill: **Floor Slabs Require Explicit Construction**
---

### Skill: **Floor Slabs Require Explicit Construction**
**Supported Rule:**  
To produce `floor_slabs`, the `build_floor_slabs` tool must be executed. This step is mandatory and cannot be inferred from prior operations.  

**Applicability:**  
This rule applies when the target deliverable is `floor_slabs` and the starting inventory includes `room_boundaries` (derived from `trace_rooms`) and `wall_solids` (from `extrude_walls`). The tool is required even if other outputs like `wall_network` or `door_positions` are present.  

**Unresolved Cases:**  
- **Alternative Path:** Could `floor_slabs` be generated via an unlisted tool or derived from `metric_mosaic`? The evidence rules this out, as no tool in the provided context produces `floor_slabs` except `build_floor_slabs`.  
- **Missing Dependency:** If `room_boundaries` or `wall_solids` are absent, `build_floor_slabs` might fail, but this is not tested in the trajectory.  

**Observations from Trajectory R19:**  
- The trajectory failed to call `build_floor_slabs`, resulting in its absence from `available_outputs`.  
- `publish` rejected the deliverable due to missing `floor_slabs`, confirming the necessity of the tool.  

**Caveat:**  
This rule is specific to the instance and does not generalize to all scenarios. Other workflows might require different steps for `floor_slabs` if tools or constraints differ.

## Workflow
1. [reuse skill: validate-door-prerequisites | when: wall_solids required | provides: wall_solids and assembled_plan]
2. Confirm `room_boundaries` exists via `trace_rooms`.  
3. Confirm `wall_solids` exists via `extrude_walls`.  
4. Execute `build_floor_slabs` to generate `floor_slabs`.
