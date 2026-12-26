---
name: trace-rooms
description: |
  Identify room boundaries from wall networks using a reusable tracing operation.
---

### Trace Rooms for Boundary Definition  
**Purpose**  
Extract enclosed room boundaries from wall networks to enable downstream operations like floor slab construction and door position resolution.  

**When to Use**  
After wall axes are split and endpoints are welded into a coherent network. Required before `build_floor_slabs`, `resolve_door_positions`, and any room-aware operations.  

**Inputs / Expected Context**  
- A fully formed wall network (`wall_network`) derived from `split_intersections` and `weld_endpoints`.  
- No direct dependencies on `assembled_plan` or calibration outputs; focuses on spatial relationships within wall structures.  

**Workflow**  
1. [reuse skill: trace-rooms | when: wall_network is available | provides: room_boundaries]  
2. Validate output presence in `available_outputs` before proceeding to dependent tasks.  

**Verification**  
Confirm `room_boundaries` is listed in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires a valid `wall_network` input; fails if walls are disconnected or incomplete.  
- Does not handle room boundary inference from external data (e.g., `assembled_plan`).  
- Single-use: Cannot be reapplied to the same wall network once executed.  

**Output**  
`room_boundaries` - Enclosed room boundaries defining spatial limits for floor slabs and door placements.
