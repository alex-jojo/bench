---
name: dependency-fp05-r08
description: |
  Ensures wall extrusion precedes door opening resolution via wall network construction
---

### Skill: Wall Extrusion Precedes Door Opening Resolution  
**Purpose**  
Guarantees `extrude_walls` is executed before `resolve_door_positions` by first constructing a complete wall network through shared operations.  

**When to Use**  
This skill is required when resolving door positions or cutting openings depends on fully formed wall solids and a resolved wall network.  

**Inputs / Expected Context**  
- `assembled_plan` (from stitched sheets)  
- `wall_axes` (from extracted wall axes)  
- `split_axes` (from split intersections)  

**Workflow**  
1. **Construct Wall Network**:  
   [reuse skill: construct-wall-network | when: wall network is missing | provides: wall_network]  
2. **Extrude Walls**: Execute `extrude_walls` to generate `wall_solids` from the assembled plan.  
3. **Resolve Door Positions**: Apply `resolve_door_positions` to determine opening placements using `wall_solids`.  

**Verification**  
Confirm the presence of `wall_network` and `wall_solids` in the inventory before attempting `resolve_door_positions`.  

**Constraints / Guardrails**  
- Requires `assembled_plan` as a prerequisite.  
- Cannot reuse completed steps (e.g., `split_intersections` or `weld_endpoints` cannot be rerun).  
- Fails if any intermediate output (`wall_axes`, `split_axes`) is missing.  

**Output**  
- `wall_solids`: Wall solids ready for door opening resolution.  
- `wall_network`: Resolved wall network for downstream operations.
