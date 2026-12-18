---
name: dependency-fp06-r05
description: |
  Provisional Skill: Wall Openings Workflow
---

### Provisional Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required. This chain transforms the initial `assembled_plan` and `metric_mosaic` into the final deliverable.  

**Observations**:  
- Trajectory R05 confirms this sequence works, as each step’s output (e.g., `wall_axes`, `split_axes`, `wall_network`, `wall_solids`, `door_positions`) is added to the inventory before `cut_openings` generates `walls_with_openings`.  
- The `publish` tool succeeds only after `walls_with_openings` is available, validating the dependency chain.  

**Untested Possibilities**:  
- Alternative orderings (e.g., skipping `split_intersections` or `weld_endpoints`) might still produce valid walls, but the evidence does not rule them out.  
- The necessity of `resolve_door_positions` before `cut_openings` is implied by the trajectory but not explicitly proven; other workflows might bypass it if door positions are pre-defined.  

**Applicability**: This rule applies when the starting stock includes `assembled_plan`, `metric_mosaic`, and `source_sheets`, and the target is `walls_with_openings`.  

**Caveats**: A single successful trajectory does not confirm this sequence is the only valid path. Other workflows might achieve the same result with fewer steps or different tools.
