---
name: dependency-fp06-r18
description: |
  Skill: Wall Openings Workflow
---

### Skill: Wall Openings Workflow  
**Purpose**  
Produce `walls_with_openings` by reusing the foundational wall preparation sequence.  

**When to Use**  
When the target requires wall structures with openings and the inventory includes `assembled_plan` and `metric_mosaic`.  

**Inputs / Expected Context**  
- `assembled_plan`  
- `metric_mosaic`  
- `wall_axes` (from `extract_wall_axes`)  
- `split_axes` (from `split_intersections`)  

**Workflow**  
1. [reuse skill: wall-preparation-sequence | when: wall preparation required | provides: wall_network, wall_footprints, wall_solids, door_positions]  
2. Confirm `walls_with_openings` is generated through the sequence's final `cut_openings` step.  

**Verification**  
Confirm the presence of `walls_with_openings` and `wall_network` in the inventory after execution.  

**Constraints / Guardrails**  
- Must be executed in the specified order.  
- Requires `assembled_plan` and `metric_mosaic` as prerequisites.  
- Cannot be repeated after completion due to single-use processing rules.  

**Output**  
- `walls_with_openings`  
- `wall_network`  
- `wall_footprints`  
- `wall_solids`  
- `door_positions`
