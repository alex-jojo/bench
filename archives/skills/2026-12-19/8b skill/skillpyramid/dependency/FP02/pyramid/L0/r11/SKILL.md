---
name: dependency-fp02-r11
description: |
  Provisional Skill: Room Boundary Tracing Precedes Floor Slab Construction
---

### Provisional Skill: Room Boundary Tracing Precedes Floor Slab Construction  
**Supported Rule**:  
In the context of this instance, **`trace_rooms`** (producing `room_boundaries`) must be completed **before** **`build_floor_slabs`** can be executed. This is evidenced by the trajectory where `room_boundaries` appears in the `available_outputs` list **immediately prior** to the successful invocation of `build_floor_slabs` (Step 5). The sequence of operations (extracting axes → splitting intersections → welding endpoints → tracing rooms) establishes a dependency chain where room boundaries are required to generate floor slabs.  

**Observations**:  
- **Confirmed**: The trajectory validates that `trace_rooms` is a prerequisite for `build_floor_slabs` in this instance.  
- **Untested Possibility**: Alternative methods to derive room boundaries (e.g., using `wall_network` directly without `trace_rooms`) may exist but are not explored here.  
- **Ruled Out**: The evidence excludes the possibility of invoking `build_floor_slabs` without first producing `room_boundaries`, as the workflow explicitly requires it.  

**Applicability**:  
This rule applies **only** to instances where `room_boundaries` are derived via `trace_rooms` and `wall_network` is already established through prior steps (e.g., `extract_wall_axes`, `split_intersections`, `weld_endpoints`).  

**Caveat**:  
A single trajectory cannot confirm this as a universal rule. Other instances might involve different dependencies (e.g., using `wall_solids` or `door_positions` as inputs).  

**Cited Evidence**:  
- Trajectory `R11` (instance `FP02`): `room_boundaries` appears in `available_outputs` at Step 4, and `build_floor_slabs` succeeds in Step 5.  
- No prior invocation of `build_floor_slabs` occurs without `room_boundaries` in the inventory.
