---
name: dependency-fp06-r06
description: |
  Skill: Resolve Door Positions Requires Wall Solids and Assembled Plan
---

### Skill: Resolve Door Positions Requires Wall Solids and Assembled Plan  
**Supported Rule**: To generate `door_positions`, the tool `resolve_door_positions` must be applied after both `extrude_walls` (producing `wall_solids`) and `stitch_sheets` (producing `assembled_plan`) have completed.  
**Applicability**: This rule applies when the target output is `door_positions` and the inventory lacks either `wall_solids` or `assembled_plan`.  
**Unresolved Case**: If prerequisites are missing, `resolve_door_positions` cannot execute, and dependency validation must occur first.  

**Workflow**  
1. [reuse skill: validate-door-prerequisites | when: missing prerequisites | provides: validated dependencies]  
2. Execute `resolve_door_positions` to generate `door_positions`.  

**Verification**  
Confirm `door_positions` is produced only after both `wall_solids` and `assembled_plan` are confirmed by the dependency skill.  

**Constraints / Guardrails**  
- Fails if prerequisites are missing.  
- Cannot execute without the dependency validation step.  

**Output**  
`door_positions` with guaranteed dependencies met.
