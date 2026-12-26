---
name: dependency-fp10-r13
description: |
  Provisional Skill: Door Position Resolution Dependency
---

### Provisional Skill: Door Position Resolution Dependency  
**Rule**: To deliver the required output `door_positions`, the processing step `resolve_door_positions` must be executed **before** publication.  
**Applicability**: This rule applies when the target deliverable explicitly requires `door_positions` (e.g., a "Door-position table" task) and the inventory lacks this output.  
**Observations**:  
- In trajectory **R13**, the `publish` step failed because `door_positions` was absent from the inventory.  
- No step in the trajectory invoked `resolve_door_positions`, which is the sole tool producing this output.  
- The available outputs included `wall_solids`, `room_boundaries`, and others, but none related to door positions.  

**Unresolved Cases**:  
- **Untested Possibility**: Could a non-listed tool or intermediate step generate `door_positions`? The evidence rules this out, as the tools list explicitly defines outputs.  
- **Alternative Explanation**: If `door_positions` were implicitly derived from existing outputs (e.g., `wall_openings`), the trajectory would have included `cut_openings` or `resolve_door_positions`. Since it did not, the failure is attributable to missing processing.  

**Conclusion**: The trajectory demonstrates that omitting `resolve_door_positions` prevents task success. Future tasks requiring `door_positions` must include this step.
