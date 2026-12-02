---
name: dependency-fp06-r09
description: |
  Ensures wall extrusion precedes opening cuts by validating prerequisites
---

### Skill: Wall Extrusion Precedes Opening Cuts  
**Purpose**  
Guarantees `extrude_walls` is executed before `cut_openings` to produce `walls_with_openings`.  

**When to Use**  
When `walls_with_openings` is required and the inventory lacks it despite having `door_positions` and `wall_footprints`.  

**Inputs / Expected Context**  
- `door_positions` (from `resolve_door_positions`)  
- `wall_footprints` (from `build_wall_footprints`)  

**Workflow**  
1. [reuse skill: validate-door-prerequisites | when: need wall_solids and assembled_plan | provides: ensure dependencies]  
2. Execute `cut_openings` to generate `walls_with_openings`.  

**Verification**  
Confirm `walls_with_openings` is produced only after prerequisite validation and wall extrusion.  

**Constraints / Guardrails**  
- Fails if `door_positions` or `wall_footprints` are missing.  
- Requires `validate-door-prerequisites` to validate wall_solids and assembled_plan.  

**Output**  
`walls_with_openings` with guaranteed prerequisite validation.
