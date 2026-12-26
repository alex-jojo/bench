---
name: dependency-fp06-r07
description: |
  Provisional Skill: **Floor Slab Construction Dependency**
---

### Provisional Skill: **Floor Slab Construction Dependency**

**Purpose**  
Execute the foundational wall preparation sequence and generate floor slabs for enclosed rooms.

**When to Use**  
When the target requires floor slabs and the inventory includes `assembled_plan` and `metric_mosaic`.

**Inputs / Expected Context**  
- `assembled_plan`  
- `metric_mosaic`  
- `wall_axes` (from `extract_wall_axes`)  

**Workflow**  
1. **Wall Preparation**: [reuse skill: wall-preparation-sequence | when: `assembled_plan` and `metric_mosaic` are available | provides: `walls_with_openings`, `wall_network`, `wall_footprints`]  
2. **Build Floor Slabs**: Execute `build_floor_slabs` to generate `floor_slabs` after establishing wall networks and footprints.  

**Verification**  
Confirm the presence of `floor_slabs` in the inventory after execution.

**Constraints / Guardrails**  
- Must execute the wall-preparation-sequence first.  
- Requires `assembled_plan` and `metric_mosaic` as prerequisites.  
- Cannot repeat wall preparation steps after the sequence is completed.  

**Output**  
- `floor_slabs`
