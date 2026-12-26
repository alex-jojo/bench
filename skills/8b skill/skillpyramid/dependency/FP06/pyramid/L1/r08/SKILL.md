---
name: dependency-fp06-r08
description: |
  Provisional Skill: Wall Openings Workflow with Reused Sequence
---

### Provisional Skill: Wall Openings Workflow with Reused Sequence  
**Purpose**  
Execute the wall openings workflow by reusing the foundational wall preparation sequence to generate wall networks and openings.  

**When to Use**  
When the target requires wall structures with openings and the inventory includes `assembled_plan` and `metric_mosaic`.  

**Inputs / Expected Context**  
- `assembled_plan`  
- `metric_mosaic`  
- `wall_axes` (from `extract_wall_axes`)  
- `split_axes` (from `split_intersections`)  

**Workflow**  
1. **Reuse Wall Preparation**: [reuse skill: wall-preparation-sequence | when: `assembled_plan` and `metric_mosaic` are available | provides: `walls_with_openings`, `wall_network`, `wall_footprints`, `wall_solids`, `door_positions`]  
   - This replaces the original sequence of `extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` with a validated, reusable skill.  

**Verification**  
Confirm the presence of `walls_with_openings` and `wall_network` in the inventory after execution.  

**Constraints / Guardrails**  
- Must be executed after `stitch_sheets` and `calibrate_mosaic` complete successfully.  
- Requires `assembled_plan` and `metric_mosaic` as prerequisites.  
- Cannot be repeated after completion due to single-use processing rules.  

**Output**  
- `walls_with_openings`  
- `wall_network`  
- `wall_footprints`  
- `wall_solids`  
- `door_positions`
