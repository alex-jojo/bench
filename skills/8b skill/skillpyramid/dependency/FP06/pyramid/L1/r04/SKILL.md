---
name: dependency-fp06-r04
description: |
  Generate walls with scheduled openings using the standardized wall preparation sequence.
---

### Wall Preparation for Openings

**Purpose**  
Produce walls_with_openings by leveraging the standardized wall preparation workflow.

**When to Use**  
When the target output is `walls_with_openings` and the inventory includes `assembled_plan`, `metric_mosaic`, and `door_positions`.

**Inputs / Expected Context**  
- `assembled_plan`  
- `metric_mosaic`  
- `door_positions` (from `resolve_door_positions`)  

**Workflow**  
[reuse skill: wall-preparation-sequence | when: walls_with_openings required | provides: full wall preparation pipeline]  

**Verification**  
Confirm the presence of `walls_with_openings` in the inventory after execution.

**Constraints / Guardrails**  
- Must be executed in sequence with the referenced skill.  
- Cannot be repeated after completion due to single-use processing rules.  
- Requires `assembled_plan` and `metric_mosaic` as prerequisites.  

**Output**  
- `walls_with_openings`
