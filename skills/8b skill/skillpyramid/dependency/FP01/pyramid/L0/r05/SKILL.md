---
name: dependency-fp01-r05
description: |
  Skill: Wall Openings Workflow
---

### Skill: Wall Openings Workflow  
**Supported Rule:** To produce `walls_with_openings`, the sequence `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` is required. This order ensures wall solids are generated before openings are scheduled (via door positions) and cut.  

**Applicability:** Valid for instances where `walls_with_openings` is the target output and starting_stock includes `assembled_plan`, `wall_axes`, `split_axes`, and `room_boundaries` (as in trajectory R05).  

**Unresolved Cases:**  
- **Alternative Path:** If `door_positions` are pre-existing or derived from other methods (e.g., `wall_network`), could `resolve_door_positions` be skipped? **Evidence Rules Out:** Trajectory R05 explicitly uses `resolve_door_positions` after `extrude_walls`, implying dependency on scheduled openings derived from door data.  
- **Order Flexibility:** Could `build_wall_footprints` be omitted if `wall_solids` are already available? **Evidence Rules Out:** Starting_stock in R05 includes `wall_network` but not `wall_solids`, requiring `extrude_walls` to generate them.  

**Caveat:** This sequence is provisional and derived from a single successful trajectory. Other workflows may exist under different conditions (e.g., pre-existing `wall_solids` or alternative opening definitions).
