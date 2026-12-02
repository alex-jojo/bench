---
name: resolve-door-positions-dependency
description: |
  Delegates prerequisite validation to validate-door-prerequisites before resolving door positions.
---

### Skill: Resolve Door Positions Dependency  
**Purpose**  
Delegate prerequisite validation to `validate-door-prerequisites` before executing `resolve_door_positions` to generate `door_positions`.  

**When to Use**  
When `resolve_door_positions` is required and the inventory lacks either `wall_solids` or `assembled_plan`.  

**Inputs / Expected Context**  
- `wall_solids` (produced by `extrude_walls`)  
- `assembled_plan` (produced by `stitch_sheets`)  

**Workflow**  
1. [reuse skill: validate-door-prerequisites | when: prerequisites are needed | provides: validates prerequisites for door positions]  
2. Execute `resolve_door_positions` to generate `door_positions`.  

**Verification**  
Check that `door_positions` is produced only after prerequisite validation is confirmed.  

**Constraints / Guardrails**  
- Fails if `wall_solids` or `assembled_plan` is missing.  
- Cannot be used independently without prerequisite tools.  

**Output**  
`door_positions` with guaranteed dependencies met.
