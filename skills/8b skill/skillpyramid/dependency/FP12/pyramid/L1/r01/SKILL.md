---
name: dependency-fp12-r01
description: |
  Skill: Door Position Resolution Dependency
---

### Skill: Door Position Resolution Dependency  
**Purpose**  
Ensure door positions are resolved using a reusable atomic skill before wall modification workflows.

**When to Use**  
After wall axes are split and welded into a coherent network, and room boundaries are traced. Requires explicit reuse of `resolve-door-positions` to generate `door_positions`.

**Inputs / Expected Context**  
- `wall_network` (from `weld_endpoints` or `split_intersections`)  
- `room_boundaries` (from `trace_rooms`)  
- `split_axes` (from `split_intersections`)  
- [reuse skill: resolve-door-positions | when: wall network and room boundaries are resolved | provides: door_positions]

**Workflow**  
1. Validate wall network completeness via `weld_endpoints` and `split_intersections`.  
2. [reuse skill: resolve-door-positions | when: wall network and room boundaries are resolved | provides: door_positions]  
3. Use `cut_openings` and `walls_with_openings` with generated `door_positions`.  

**Verification**  
Confirm `door_positions` appears in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires valid wall network geometry; fails if inputs are incomplete.  
- Single-use tool; cannot be repeated without voiding the workflow.  
- Depends on external `resolve-door-positions` skill for door position calculation.  

**Output**  
`door_positions` for scheduled door openings.
