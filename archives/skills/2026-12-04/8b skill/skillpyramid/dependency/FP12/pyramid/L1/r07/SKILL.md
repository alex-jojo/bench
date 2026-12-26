---
name: dependency-fp12-r07
description: |
  Ensure door positions are resolved before publication by reusing resolve-door-positions
---

### Skill: Resolve Door Positions Pre-Publish  
**Purpose**  
Guarantee `door_positions` is available in the inventory before executing `publish` by reusing the `resolve-door-positions` skill.  

**When to Use**  
After wall geometry resolution (e.g., `weld_endpoints`, `extrude_walls`) and before `publish`. Requires validated wall network or solids.  

**Inputs / Expected Context**  
- `wall_network` or `wall_solids` (from prior processing)  
- No `door_positions` in inventory (trigger for execution)  

**Workflow**  
1. [reuse skill: resolve-door-positions | when: wall geometry is resolved | provides: door_positions]  
2. Confirm `door_positions` appears in `available_outputs` before proceeding to `publish`  

**Verification**  
Check `door_positions` is present in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires explicit wall geometry input (network or solids)  
- Cannot operate on 2D footprints or unconnected axes  
- Must precede `publish` in workflows requiring physical door data  

**Output**  
`door_positions` - Coordinates for scheduled door openings in model space, ensuring completeness for publication
