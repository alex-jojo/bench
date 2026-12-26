---
name: dependency-fp12-r19
description: |
  Wall openings workflow requiring extrusion, door positioning, and cutting operations
---

### Provisional Skill: Wall Openings Require Sequential Extrusion, Door Positioning, and Cutting  

**Purpose**  
Generate walls with scheduled door openings through sequential extrusion, door position resolution, and cutting operations.

**When to Use**  
When creating walls with door openings, requiring `wall_solids` from `extrude_walls` and other foundational outputs like `assembled_plan` or `room_boundaries`.

**Inputs / Expected Context**  
- `wall_solids` (from `extrude_walls`)  
- `assembled_plan` or `room_boundaries` for compatibility  
- Valid wall network geometry and room boundaries for door positioning  

**Workflow**  
1. Execute `extrude_walls` to produce `wall_solids` as prerequisite for door positioning.  
2. Resolve door positions using [reuse skill: resolve-door-positions | when: wall_solids are available | provides: door_positions].  
3. Apply `cut_openings` to `wall_solids` with resolved door positions, producing `walls_with_openings`.  

**Verification**  
Confirm `walls_with_openings` appears in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires valid `wall_solids` from prior extrusion; cannot proceed without.  
- Single-use tool; repeating voids workflow.  
- Does not apply to pre-defined openings in `starting_stock`.  

**Output**  
`walls_with_openings` with scheduled door openings, ready for downstream processing.
