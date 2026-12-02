---
name: dependency-fp03-r06
description: |
  Resolve door positions as a prerequisite for publication with room boundaries
---

### Resolve Door Positions for Publication Readiness  
**Purpose**  
Generate `door_positions` output required for successful publication, dependent on room boundary data from `trace_rooms`.  

**When to Use**  
When publication requires `door_positions` but the inventory lacks it, and `wall_network` is available to enable room boundary tracing.  

**Inputs / Expected Context**  
- `wall_network` from `split_intersections` and `weld_endpoints`  
- No direct dependency on calibration outputs or assembled plans  
- Must occur after `trace_rooms` generates `room_boundaries`  

**Workflow**  
1. [reuse skill: trace-rooms | when: wall_network is available | provides: room_boundaries]  
2. Execute `resolve_door_positions` using derived `room_boundaries` to produce `door_positions`  
3. Validate `door_positions` is listed in `available_outputs` before proceeding to publication  

**Verification**  
Confirm `door_positions` appears in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires valid `wall_network` input; fails with disconnected walls  
- Depends on `trace_rooms` completing successfully for room boundary data  
- Single-use: Cannot reapply to same wall network after execution  
- Publication will fail without this step per trajectory R06 evidence  

**Output**  
`door_positions` - Scheduled door placements derived from room boundaries for final deliverable compliance
