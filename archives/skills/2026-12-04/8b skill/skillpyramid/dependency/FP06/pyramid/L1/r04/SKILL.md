---
name: dependency-fp06-r04
description: |
  Ensures wall_solids and assembled_plan are validated before cutting openings.
---

### Skill: Cutting Openings Requires Validating Door Prerequisites

**Purpose**  
Confirm `wall_solids` (from `extrude_walls`) and `assembled_plan` (from `stitch_sheets`) are present before executing `cut_openings` to generate `walls_with_openings`.

**When to Use**  
When `cut_openings` is required and the inventory lacks `wall_solids` or `assembled_plan`.

**Inputs / Expected Context**  
- `wall_network` (from `weld_endpoints`)  
- `assembled_plan` (from `stitch_sheets`)  

**Workflow**  
1. [reuse skill: validate-door-prerequisites | when: need wall_solids and assembled_plan | provides: prerequisite confirmation]  
2. Execute `cut_openings` to generate `walls_with_openings`.

**Verification**  
Check that `walls_with_openings` is produced only after the dependency skill confirms prerequisites.

**Constraints / Guardrails**  
- Fails if `wall_solids` or `assembled_plan` is missing.  
- Cannot be used independently without prerequisite tools.  

**Output**  
`walls_with_openings` with guaranteed dependencies met.
