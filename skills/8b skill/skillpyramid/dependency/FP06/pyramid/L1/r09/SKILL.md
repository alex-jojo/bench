---
name: dependency-fp06-r09
description: |
  Provisional Skill: Wall Extrusion and Opening Cuts for Complete Model
---

### Provisional Skill: Wall Extrusion and Opening Cuts for Complete Model  
**Purpose**  
Generate walls_with_openings by reusing the foundational wall preparation sequence.  

**When to Use**  
When the target requires wall structures with openings and the inventory includes `assembled_plan`, `metric_mosaic`, `wall_axes`, and `split_axes`.  

**Inputs / Expected Context**  
- `assembled_plan`  
- `metric_mosaic`  
- `wall_axes` (from `extract_wall_axes`)  
- `split_axes` (from `split_intersections`)  

**Workflow**  
1. [reuse skill: wall-preparation-sequence | when: wall_axes and split_axes are available | provides: walls_with_openings, wall_network, wall_solids, door_positions]  
2. Confirm `walls_with_openings` is available for downstream operations.  

**Verification**  
Confirm the presence of `walls_with_openings` in the inventory after execution.  

**Constraints / Guardrails**  
- Must be executed after `assembled_plan` and `metric_mosaic` are confirmed.  
- Cannot be repeated after completion due to single-use processing rules.  

**Output**  
- `walls_with_openings`
