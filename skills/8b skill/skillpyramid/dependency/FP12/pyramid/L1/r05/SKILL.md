---
name: dependency-fp12-r05
description: |
  Skill: Wall Openings Workflow with Door Position Reuse
---

### Skill: Wall Openings Workflow  
**Purpose**  
Produce `walls_with_openings` by extruding walls, resolving door positions via a reusable skill, and cutting openings.  

**When to Use**  
Valid when `wall_solids` is available and `walls_with_openings` is the target output.  

**Inputs / Expected Context**  
- `wall_solids` (from `extrude_walls`)  
- `wall_network` (from `weld_endpoints` or `split_intersections`)  
- `room_boundaries` (from `trace_rooms`)  

**Workflow**  
1. Execute `extrude_walls` to generate `wall_solids`.  
2. [reuse skill: resolve-door-positions | when: wall_network and room_boundaries | provides: door_positions]  
3. Use `cut_openings` with `door_positions` to create `walls_with_openings`.  

**Verification**  
Confirm `walls_with_openings` appears in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires valid wall network geometry; fails if inputs are incomplete.  
- Single-use tool; cannot be repeated without voiding the workflow.  

**Output**  
`walls_with_openings` with scheduled door openings.
