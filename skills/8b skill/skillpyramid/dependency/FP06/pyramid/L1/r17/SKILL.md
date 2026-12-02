---
name: dependency-fp06-r17
description: |
  Ensures floor_slabs are generated before publish, with prerequisite validation for wall_solids and assembled_plan.
---

### Skill: Floor Slabs Dependency  
**Purpose**  
Guarantees `floor_slabs` are generated before `publish` by verifying their presence or executing `build_floor_slabs`.  

**When to Use**  
When `publish` is required and the inventory lacks `floor_slabs`.  

**Inputs / Expected Context**  
- `floor_slabs` (produced by `build_floor_slabs`)  
- `wall_solids` (produced by `extrude_walls`)  
- `assembled_plan` (produced by `stitch_sheets`)  

**Workflow**  
1. [reuse skill: validate-door-prerequisites | when: wall_solids or assembled_plan missing | provides: validated prerequisites]  
2. If `floor_slabs` missing, execute `build_floor_slabs`.  
3. Proceed to `publish` after all prerequisites are met.  

**Verification**  
Check that `floor_slabs` is present and prerequisites are validated before `publish`.  

**Constraints / Guardrails**  
- Fails if `floor_slabs` cannot be generated.  
- Requires `validate-door-prerequisites` to confirm wall_solids and assembled_plan.  
- Cannot proceed without prerequisite tools.  

**Output**  
`floor_slabs` with guaranteed dependencies met for model completeness.
