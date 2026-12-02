---
name: dependency-fp01-r15
description: |
  Skill: Build Floor Slabs When Wall Solids Are Available
---

### Skill: Build Floor Slabs When Wall Solids Are Available  
**Supported Rule**: The `build_floor_slabs` tool must be executed after `wall_solids` are generated to produce the required `floor_slabs` output.  
**Applicability**: Valid when `wall_solids` exist in the inventory and `floor_slabs` are not yet present.  
**Observations**:  
- Trajectory R15 failed to include `build_floor_slabs`, despite having `wall_solids` (step 4). The final submission lacked `floor_slabs`, which was the required output.  
- The `publish` tool was called prematurely, as `floor_slabs` were not generated.  
**Unresolved Case**: Whether `floor_slabs` could be derived from other outputs (e.g., `wall_network` or `assembled_plan`) is untested. The evidence rules out alternative pathways in this instance.  
**Citation**: Trajectory R15 (steps 1–6), where `wall_solids` were present but `build_floor_slabs` was omitted.
