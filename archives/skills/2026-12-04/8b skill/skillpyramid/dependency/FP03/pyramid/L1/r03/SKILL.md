---
name: dependency-fp03-r03
description: |
  Provisional Skill: Door Position Resolution via Sequential Wall and Room Analysis with Reused Room Tracing
---

### Provisional Skill: Door Position Resolution via Sequential Wall and Room Analysis with Reused Room Tracing

**Purpose**  
Resolve door positions in model coordinates by leveraging a reusable room tracing operation to establish spatial boundaries before finalizing door placements.

**When to Use**  
After wall axes are split and endpoints are welded into a coherent network. Requires the `trace-rooms` skill to generate `room_boundaries` for downstream operations.

**Inputs / Expected Context**  
- A fully formed wall network (`wall_network`) derived from `split_intersections` and `weld_endpoints`.  
- Implicit dependency on the `trace-rooms` skill to generate `room_boundaries` for downstream operations.  

**Workflow**  
1. [reuse skill: trace-rooms | when: wall_network is available | provides: room_boundaries]  
2. Validate `room_boundaries` presence in `available_outputs` before proceeding.  
3. Execute `resolve_door_positions` using the established room boundaries and wall network.  

**Verification**  
Confirm `room_boundaries` is listed in `available_outputs` after the trace-rooms reuse step. Ensure `resolve_door_positions` completes successfully with valid door placements.  

**Constraints / Guardrails**  
- Requires a valid `wall_network` input; fails if walls are disconnected or incomplete.  
- Relies on the existence of the `trace-rooms` skill for room boundary inference.  
- Single-use: Cannot reapply `resolve_door_positions` to the same wall network without re-tracing rooms.  

**Output**  
`door_positions` - Scheduled door placements aligned with room boundaries and wall structures.
