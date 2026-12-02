---
name: dependency-fp11-r16
description: |
  Provisional Skill: Wall Openings Workflow
---

### Provisional Skill: Wall Openings Workflow  
**Supported Rule**: To deliver *walls_with_openings*, the sequence **build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings** must precede publication.  
**Applicability**: Valid when starting stock includes *assembled_plan*, *wall_axes*, *split_axes*, and *source_sheets* (as in FP11-R16). Requires *door_positions* to guide *cut_openings*.  
**Unresolved Cases**:  
- **Alternative Order**: Could *resolve_door_positions* be deferred if door placements are inferred from *wall_network*? (Evidence does not test this.)  
- **Missing Input**: If *wall_solids* is absent, *cut_openings* fails (as seen in FP11-R16, where *wall_solids* was present).  
**Observations**:  
- Trajectory R16 successfully achieved *walls_with_openings* by chaining these steps, confirming the workflow’s validity under the recorded conditions.  
- The *publish* tool requires all artifacts (including *walls_with_openings*) to be in inventory, as enforced in FP11-R16.  

**Note**: This sequence is provisional; variations (e.g., using *wall_network* instead of *wall_solids*) remain untested.
