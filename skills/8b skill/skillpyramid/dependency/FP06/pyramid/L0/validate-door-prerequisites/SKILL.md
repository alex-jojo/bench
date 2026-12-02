---
name: validate-door-prerequisites
description: |
  Ensures wall_solids and assembled_plan are available before resolving door positions.
---

### Skill: Validate Door Prerequisites  
**Purpose**  
Confirm `wall_solids` (from `extrude_walls`) and `assembled_plan` (from `stitch_sheets`) are present before executing dependent operations like `resolve_door_positions` or `cut_openings`.

**When to Use**  
When `resolve_door_positions`, `cut_openings`, or other tools require `wall_solids` and `assembled_plan` to be available in the inventory.

**Inputs / Expected Context**  
- `wall_solids` (produced by `extrude_walls`)  
- `assembled_plan` (produced by `stitch_sheets`)  

**Workflow**  
1. [reuse skill: validate-door-prerequisites | when: prerequisites confirmed | provides: validated state]  
2. Return confirmation that `wall_solids` and `assembled_plan` are available for downstream operations.

**Verification**  
Check that `wall_solids` and `assembled_plan` are present in the inventory before proceeding to `resolve_door_positions` or `cut_openings`.

**Constraints / Guardrails**  
- Fails if `wall_solids` or `assembled_plan` is missing.  
- Cannot be used independently without prerequisite tools.  

**Output**  
Confirmed availability of `wall_solids` and `assembled_plan`, enabling downstream operations like `resolve_door_positions` or `cut_openings`.
