---
name: dependency-fp06-r05
description: |
  Skill: Wall Openings Workflow with Reused Preparation Sequence
---

### Skill: Wall Openings Workflow with Reused Preparation Sequence  
**Supported Rules**:  
1. **Sequential Dependency**: To produce `walls_with_openings`, execute the foundational wall preparation sequence first:  
   - [reuse skill: wall-preparation-sequence | when: `assembled_plan` and `metric_mosaic` are available | provides: wall network, footprints, solids, and door positions]  
   - Then perform `cut_openings` using the resolved door positions.  
   - Publish the final output.  

2. **Inventory Validation**: The trajectory confirms that `walls_with_openings` is achievable only after `door_positions` and `wall_solids` are available.  

**Applicability**:  
This workflow applies to tasks requiring walls with scheduled openings, provided the starting inventory includes `assembled_plan`, `metric_mosaic`, and `source_sheets`.  

**Unresolved Cases**:  
- **Alternative Order**: Could `resolve_door_positions` be performed earlier? The evidence rules this out, as `cut_openings` depends on both `wall_solids` and `door_positions`.  
- **Redundancy**: Steps like `split_intersections` and `weld_endpoints` are critical for forming a valid wall network, but their necessity is confirmed by the trajectory’s success.  

**Citation**: Trajectory `R05` (FP06) demonstrates this workflow’s validity, with all steps contributing to the final accepted publication.
