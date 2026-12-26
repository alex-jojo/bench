---
name: dependency-fp05-r20
description: |
  Skill: Wall Openings Workflow with Wall Network Reuse
---

### Skill: Wall Openings Workflow with Wall Network Reuse  
**Rule**: To produce `walls_with_openings`, first execute `[reuse skill: construct-wall-network | when: wall_network is needed | provides: wall_network]`, then `build_wall_footprints`, followed by `extrude_walls` to generate `wall_solids`, and finally `cut_openings` using `door_positions` from the starting stock. Finalize with `publish` once all required outputs are confirmed.  

**Applicability**: Valid for trajectories where `starting_stock` includes `door_positions`, `assembled_plan`, and `wall_network` (as seen in trajectory R20). The sequence assumes `door_positions` directly informs opening locations, and `wall_solids` are prerequisite to `cut_openings`.  

**Unresolved Cases**:  
- **Alternative dependency**: Could `split_intersections` or `extract_wall_axes` influence opening placement? The evidence does not rule this out, as `split_axes` was in the starting stock but unused in R20.  
- **Tool redundancy**: `build_wall_footprints` and `weld_endpoints` both create wall-related outputs, but R20’s success does not confirm if `wall_network` could substitute for `wall_footprints` in other contexts.  

**Caveat**: This workflow is provisional and derived from a single successful trajectory. It does not guarantee success in all scenarios, as untested dependencies (e.g., `split_axes` integration) may exist.
