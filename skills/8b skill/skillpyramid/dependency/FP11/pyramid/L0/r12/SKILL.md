---
name: dependency-fp11-r12
description: |
  Skill: Door Position Resolution Dependency
---

### Skill: Door Position Resolution Dependency  
**Supported Rule**: To produce `door_positions`, the sequence `extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → resolve_door_positions` is required. This chain ensures wall network coherence and room boundaries before locating door positions.  
**Applicability**: Valid in cases where `assembled_plan`, `east_metric`, and `west_metric` are present in starting_stock.  
**Unresolved Cases**: Alternative paths (e.g., bypassing `trace_rooms`) may exist but are untested. This trajectory rules out skipping `trace_rooms` or `weld_endpoints` for door position resolution.  
**Citation**: Trajectory R12 (FP11) demonstrates success via this sequence, with `resolve_door_positions` as the final step before publication.  

**Observations**:  
- `resolve_door_positions` (Step 5) succeeded only after prior wall/room processing.  
- Missing any prior step (e.g., omitting `trace_rooms`) would void the candidate, as seen in the irreversible failure rule.  
- `door_positions` was the sole required output for publication, confirming its critical role.  

**Note**: This sequence is instance-specific; other workflows may vary based on starting_stock or task requirements.
