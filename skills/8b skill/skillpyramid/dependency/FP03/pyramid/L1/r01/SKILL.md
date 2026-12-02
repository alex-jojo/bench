---
name: dependency-fp03-r01
description: |
  Provisional Skill: Room Boundaries Precedence for Floor Slabs with Reused Trace Rooms
---

### Provisional Skill: Room Boundaries Precedence for Floor Slabs  
**Purpose**  
Ensure `room_boundaries` is generated via `trace-rooms` before invoking `build_floor_slabs` for floor slab construction.  

**When to Use**  
When producing `floor_slabs` and wall networks are fully formed (`wall_network`). Required in workflows involving fragment calibration, sheet stitching, and wall axis processing.  

**Inputs / Expected Context**  
- A valid `wall_network` from `split_intersections` and `weld_endpoints`.  
- No direct dependency on `assembled_plan` or calibration outputs.  

**Workflow**  
1. [reuse skill: trace-rooms | when: wall network is ready | provides: room boundaries] to generate `room_boundaries` from the existing wall network.  
2. Validate `room_boundaries` presence in `available_outputs`.  
3. Invoke `build_floor_slabs` using confirmed `room_boundaries`.  

**Verification**  
Confirm `room_boundaries` appears in `available_outputs` after `trace-rooms` execution.  

**Constraints / Guardrails**  
- Requires a complete, connected `wall_network`; fails on disconnected walls.  
- Does not handle boundary inference from external data (e.g., `assembled_plan`).  
- Single-use: Cannot reapply to the same wall network after execution.  

**Output**  
`floor_slabs` - Constructed floor slabs defined by room boundaries.
