---
name: dependency-fp12-r13
description: |
  Wall Openings Workflow with Reused Door Positioning
---

### Provisional Skill: Wall Openings Workflow  
**Purpose**  
Generate walls with openings by sequencing wall creation, door positioning, and opening cuts.

**When to Use**  
When creating walls with scheduled openings, ensuring door positions are resolved before cutting.

**Inputs / Expected Context**  
- `wall_network` (from `weld_endpoints` or `split_intersections`)  
- `room_boundaries` (from `trace_rooms`)  
- `split_axes` (from `split_intersections`)  
- `wall_solids` (from `extrude_walls`)  

**Workflow**  
1. Construct wall footprints using `build_wall_footprints`.  
2. Extrude footprints into wall solids with `extrude_walls`.  
3. [reuse skill: resolve-door-positions | when: wall solids are ready | provides: door positions]  
4. Cut openings into walls using `cut_openings` with resolved door positions.  

**Verification**  
Confirm `door_positions` appears in `available_outputs` after `resolve-door-positions` execution.  
Validate `walls_with_openings` is produced by `cut_openings`.  

**Constraints / Guardrails**  
- Requires complete wall network geometry; fails if inputs are incomplete.  
- Single-use tool; cannot repeat without voiding the workflow.  

**Output**  
`walls_with_openings` with scheduled door openings.
