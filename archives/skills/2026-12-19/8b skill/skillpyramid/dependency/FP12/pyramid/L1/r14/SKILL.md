---
name: dependency-fp12-r14
description: |
  Skill: Resolving Door Positions Requires Explicit Calibration
---

### Skill: Resolving Door Positions Requires Explicit Calibration  
**Purpose**  
Ensure door positions are resolved using wall network data to enable accurate opening scheduling before wall modification steps.

**When to Use**  
After wall solids are extruded and wall network geometry is established, but before cutting openings in walls.

**Inputs / Expected Context**  
- `wall_solids` (from `extrude_walls`)  
- `wall_network` (from `weld_endpoints` or `split_intersections`)  
- `room_boundaries` (from `trace_rooms`)  

**Workflow**  
1. Execute `extrude_walls` to produce `wall_solids`.  
2. [reuse skill: resolve-door-positions | when: wall_network is available | provides: door_positions]  
3. Use `door_positions` as input for `cut_openings` to schedule openings.  
4. Proceed to `walls_with_openings` after openings are cut.  

**Verification**  
Confirm `door_positions` appears in `available_outputs` after `resolve-door-positions` execution.  

**Constraints / Guardrails**  
- Requires valid wall network geometry; fails if inputs are incomplete.  
- Single-use tool; cannot be repeated without voiding the workflow.  

**Output**  
`door_positions` for scheduled door openings, enabling subsequent wall modification steps.
