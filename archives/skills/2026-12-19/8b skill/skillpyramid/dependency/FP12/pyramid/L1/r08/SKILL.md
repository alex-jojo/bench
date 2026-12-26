---
name: dependency-fp12-r08
description: |
  Skill: **Room Boundaries to Floor Slabs with Door Positioning**
---

### Skill: **Room Boundaries to Floor Slabs with Door Positioning**
**Purpose**  
Construct floor slabs for enclosed rooms after resolving door positions and tracing room boundaries.

**When to Use**  
After wall axes are split and welded into a coherent network, room boundaries are traced, and door positions are resolved.

**Inputs / Expected Context**  
- `wall_network` (from `weld_endpoints` or `split_intersections`)  
- `room_boundaries` (from `trace_rooms`)  
- `split_axes` (from `split_intersections`)  
- `door_positions` (from `resolve-door-positions`)  

**Workflow**  
1. Validate wall network completeness via `weld_endpoints` and `split_intersections`.  
2. [reuse skill: resolve-door-positions | when: wall network and room boundaries are available | provides: door positions]  
3. Execute `build_floor_slabs` to create floor slabs for all enclosed rooms.  

**Verification**  
Confirm `floor_slabs` appears in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires valid wall network geometry and resolved door positions; fails if inputs are incomplete.  
- Single-use tool; cannot be repeated without voiding the workflow.  

**Output**  
`floor_slabs` for all enclosed rooms, with door positions integrated into the workflow.
