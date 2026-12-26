---
name: dependency-fp06-r06
description: |
  Skill: Door Position Resolution Dependency
---

### Skill: Door Position Resolution Dependency  
**Purpose**  
Resolve door positions by delegating to the foundational wall preparation sequence, ensuring all prerequisite steps are executed in order.

**When to Use**  
When the target output is `door_positions` and the inventory includes `assembled_plan` and `metric_mosaic`.

**Inputs / Expected Context**  
- `assembled_plan`  
- `metric_mosaic`  
- `wall_axes` (from `extract_wall_axes`)  
- `split_axes` (from `split_intersections`)  

**Workflow**  
1. **Execute Wall Preparation Sequence**:  
   [reuse skill: wall-preparation-sequence | when: `assembled_plan` and `metric_mosaic` | provides: `walls_with_openings`, `door_positions`]  
   This sequence handles:  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`  

**Verification**  
Confirm the presence of `door_positions` in the inventory after execution.

**Constraints / Guardrails**  
- Must be executed in sequence with prerequisite inputs.  
- Cannot be repeated after completion due to single-use processing rules.  
- Requires `assembled_plan` and `metric_mosaic` as prerequisites.  

**Output**  
- `door_positions`
