---
name: dependency-fp01-r15
description: |
  Skill: **Mandatory Floor Slab Construction for Room Deliverables**
---

### Skill: **Mandatory Floor Slab Construction for Room Deliverables**
- **Rule**: When the target requires `floor_slabs`, the `build_floor_slabs` tool must be executed **before** publication.  
- **Applicability**: Valid for work orders where `floor_slabs` is the required output and starting_stock lacks this artifact.  
- **Evidence**: Trajectory R15 failed publication despite completing steps like `extrude_walls` and `resolve_door_positions` because `floor_slabs` was absent. The missing `build_floor_slabs` step directly violated the requirement.  
- **Unresolved Case**: If `floor_slabs` could theoretically be derived from other tools (e.g., `wall_solids`), this rule might not apply. However, the tool list explicitly ties `floor_slabs` to `build_floor_slabs`, ruling out alternative pathways in this context.  
- **Caveat**: A single failure does not confirm an "always" rule; other workflows might succeed if `floor_slabs` is pre-existing or derivable.  

**Trajectory Reference**: R15 (FP01) explicitly demonstrates that omitting `build_floor_slabs` leads to publication rejection, confirming its necessity.
