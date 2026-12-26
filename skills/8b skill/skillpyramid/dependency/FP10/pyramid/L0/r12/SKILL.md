---
name: dependency-fp10-r12
description: |
  Skill: Wall Openings Workflow
---

### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `trace_rooms → build_wall_footprints → extrude_walls → cut_openings` is required. This chain ensures wall solids are generated from footprints and room boundaries before openings are cut.  
**Applicability**: Valid when starting_stock includes `assembled_plan`, `door_positions`, `split_axes`, `wall_axes`, and `wall_network` (as in this case). The `cut_openings` tool depends on `wall_solids` (produced by `extrude_walls`), which in turn requires `wall_footprints` (from `build_wall_footprints`).  
**Unresolved Case**: The role of `door_positions` and `assembled_plan` in this workflow is unspecified; they may influence `cut_openings` but are not directly tested here.  
**Evidence**: Trajectory R12 confirms this sequence works (process_score 1.0, task_success: true). Alternative paths (e.g., skipping `extrude_walls`) are ruled out by the dependency on `wall_solids`.  
**Caveat**: This rule applies to this instance; other workflows may vary.
