---
name: dependency-fp12-r11
description: |
  Produces walls_with_openings by resolving door positions and cutting openings in wall solids.
---

### Skill: Wall Openings with Door Resolution

**Purpose**  
Generate walls_with_openings by first determining door positions from wall network data and then cutting openings in wall solids.

**When to Use**  
After wall network geometry is established and door schedules are available for processing.

**Inputs / Expected Context**  
- `wall_network` (from `weld_endpoints` or `split_intersections`)  
- `door_positions` (from `resolve-door-positions`)  
- `wall_solids` (from `extrude_walls`)  

**Workflow**  
1. [reuse skill: resolve-door-positions | when: wall_network is available | provides: door_positions]  
2. Execute `cut_openings` using `door_positions` and `wall_solids` to produce `walls_with_openings`.  

**Verification**  
Confirm `walls_with_openings` appears in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires valid wall network geometry and door position data; fails if inputs are incomplete.  
- Single-use tool; cannot be repeated without voiding the workflow.  

**Output**  
`walls_with_openings` with door openings scheduled based on resolved positions.
