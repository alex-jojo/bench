---
name: dependency-fp06-r08
description: |
  Skill: Wall Openings Workflow with Door Position Dependency
---

### Skill: Wall Openings Workflow with Door Position Dependency  
**Purpose**  
Ensure prerequisite dependencies for wall openings workflow, including resolving door positions and validating wall structures.

**When to Use**  
When `walls_with_openings` is required and the inventory lacks `wall_solids` or `assembled_plan`.  

**Inputs / Expected Context**  
- `wall_solids` (produced by `extrude_walls`)  
- `assembled_plan` (produced by `stitch_sheets`)  

**Workflow**  
1. [reuse skill: validate-door-prerequisites | when: wall_solids and assembled_plan needed | provides: door_positions]  
2. Execute `cut_openings` to generate `walls_with_openings`.  
3. Validate `walls_with_openings` against `door_positions` from step 1.  

**Verification**  
Check that `walls_with_openings` is produced only after all prerequisites (including `door_positions`) are confirmed.  

**Constraints / Guardrails**  
- Fails if `wall_solids` or `assembled_plan` is missing.  
- Cannot proceed without prerequisite tools.  

**Output**  
`walls_with_openings` with guaranteed dependencies met.
