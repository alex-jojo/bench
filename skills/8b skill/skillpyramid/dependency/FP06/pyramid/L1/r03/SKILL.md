---
name: dependency-fp06-r03
description: |
  Provisional Skill: Floor Slabs as Required Component for Complete Model
---

### Provisional Skill: Floor Slabs as Required Component for Complete Model

**Purpose**  
Ensure `build_floor_slabs` is executed before `publish` when room floors are required, after completing foundational wall preparation steps.

**When to Use**  
When the target deliverable explicitly includes "room floors" and the inventory contains `walls_with_openings` from prior wall preparation.

**Inputs / Expected Context**  
- `walls_with_openings` (from wall preparation sequence)  
- `assembled_plan`  
- `metric_mosaic`  

**Workflow**  
1. [reuse skill: wall-preparation-sequence | when: wall preparation is needed | provides: wall_network, wall_footprints, door_positions]  
2. Execute `build_floor_slabs` to generate floor slabs.  
3. Call `publish` to finalize the complete_model artifact.  

**Verification**  
Confirm `floor_slabs` and `walls_with_openings` are present in the inventory before `publish`.  

**Constraints / Guardrails**  
- Must follow wall preparation sequence before floor slabs.  
- Requires `assembled_plan` and `metric_mosaic` as prerequisites.  
- Cannot repeat wall preparation steps after completion.  

**Output**  
- `floor_slabs`  
- `walls_with_openings`  
- `complete_model` (via `publish`)
