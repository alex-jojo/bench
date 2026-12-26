---
name: dependency-fp06-r03
description: |
  Skill: Building Floor Slabs is a Required Step for Complete Model Assembly with Door Position Validation
---

### Skill: Building Floor Slabs is a Required Step for Complete Model Assembly with Door Position Validation  
**Supported Rules**:  
- **Necessity of Floor Slabs**: The trajectory's failed publication indicates that `floor_slabs` were absent from the inventory when `publish` was called. This establishes that `floor_slabs` are a required artifact for the `complete_model` deliverable.  
- **Sequence Dependency**: The `build_floor_slabs` tool must be executed **before** `publish` to ensure the final model includes both walls with openings and floor slabs.  

**Applicability**:  
- **Valid in This Instance**: The absence of `floor_slabs` in the trajectory's final inventory directly rules out the possibility that walls with openings alone suffice for the deliverable.  
- **Unresolved Cases**: The skill does not confirm whether `floor_slabs` are always required (e.g., in other instances with different deliverables).  

**Observations**:  
- **Trajectory R03** failed due to missing `floor_slabs` (step 8).  
- All wall-related steps (e.g., `extrude_walls`, `cut_openings`) were completed, but `build_floor_slabs` was omitted.  

**Alternative Explanations**:  
- The `complete_model` might require additional artifacts (e.g., `build_floor_slabs` and `metric_mosaic`), but the evidence here confirms `floor_slabs` are critical.  
- The order of operations could vary, but the failure explicitly rules out omitting `floor_slabs`.  

**Citation**:  
- Trajectory `R03` (step 8) shows `publish` was called without `floor_slabs`, leading to rejection.

## Workflow
1. [reuse skill: validate-door-prerequisites | when: door positions needed | provides: door_positions]
2. Execute `build_floor_slabs` to generate `floor_slabs`.
3. Ensure `floor_slabs` are present before calling `publish`.
