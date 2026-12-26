---
name: dependency-fp01-r18
description: |
  Skill: Wall Openings Workflow
---

### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required.  
**Applicability**: Valid when starting stock includes `assembled_plan`, `wall_axes`, `east_metric`, and `west_metric`. The `cut_openings` step depends on prior wall solid generation and door position resolution.  
**Observations**:  
- Trajectory R18 successfully completes all steps, with `walls_with_openings` generated after `resolve_door_positions` (step 6).  
- The `publish` tool is valid only after `walls_with_openings` is in inventory (step 7).  
**Unresolved Cases**:  
- If `door_positions` is missing, `cut_openings` cannot proceed.  
- Alternative paths (e.g., skipping `split_intersections`) may fail, but this sequence is confirmed effective here.  
**Caveat**: This rule applies to the instance where `assembled_plan` and metric calibrations (`east_metric`, `west_metric`) are present. Other configurations may require adjustments.  

**Cited Evidence**: Trajectory R18 (steps 1–7), where all steps completed without failure and `walls_with_openings` was accepted.
