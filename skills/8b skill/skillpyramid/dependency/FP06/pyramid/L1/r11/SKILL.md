---
name: resolve-door-positions-dependency
description: |
  Resolves door positions using validated wall_solids and assembled_plan through a reuse reference to validate-door-prerequisites.
---

### Skill: Resolve Door Positions Dependency  
**Purpose**  
Resolves door positions by first validating prerequisite artifacts (`wall_solids` and `assembled_plan`) via a reusable validation skill before executing dependent operations.  

**When to Use**  
When `resolve_door_positions` or `cut_openings` requires confirmed availability of `wall_solids` and `assembled_plan` in the inventory.  

**Inputs / Expected Context**  
- `wall_solids` (produced by `extrude_walls`)  
- `assembled_plan` (produced by `stitch_sheets`)  
- Implicit dependency on `validate-door-prerequisites` for prerequisite validation.  

**Workflow**  
1. [reuse skill: validate-door-prerequisites | when: validate prerequisites | provides: confirms wall_solids and assembled_plan]  
2. Execute `resolve_door_positions` on validated `wall_solids` to generate `door_positions`.  
3. Pass `door_positions` to `cut_openings` for wall openings.  

**Verification**  
Confirm `door_positions` is produced after successful validation of `wall_solids` and `assembled_plan`.  

**Constraints / Guardrails**  
- Fails if `validate-door-prerequisites` is missing or prerequisites are unmet.  
- Cannot execute without explicit validation of `wall_solids` and `assembled_plan`.  

**Output**  
`door_positions` for subsequent wall openings (`walls_with_openings`).
