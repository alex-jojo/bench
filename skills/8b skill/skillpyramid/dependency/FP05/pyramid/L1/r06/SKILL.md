---
name: dependency-fp05-r06
description: |
  Skill: Sequential Wall Preparation for Openings
---

### Skill: Sequential Wall Preparation for Openings  
**Supported Rules**:  
1. **Dependent Processing Order**: To produce `walls_with_openings`, the following steps must be executed in sequence:  
   - [reuse skill: construct-wall-network | when: wall_network needed | provides: wall_network]  
   - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
   - Each step relies on the prior output as input (e.g., `build_wall_footprints` requires `wall_network`, `cut_openings` requires `door_positions` and `wall_solids`).  

2. **Publication Dependency**: `publish` can only succeed if `walls_with_openings` is in the inventory, confirmed by the terminal `process_score` of 1.0 and `task_success`: true.  

**Applicability**:  
- Valid for work orders requiring `walls_with_openings` as the deliverable, provided starting_stock includes `assembled_plan`, `east_metric`, `west_metric`, and `source_sheets`.  

**Unresolved Cases**:  
- **Alternative Paths**: Could `build_wall_footprints` or `extrude_walls` be skipped in other contexts? The evidence here rules this out, as `wall_solids` is a prerequisite for `cut_openings`.  
- **Parallel Processing**: Could steps like `split_intersections` and `weld_endpoints` be reordered? The trajectory’s success depends on their sequential execution, but the rules do not explicitly prohibit parallelism.  

**Cited Evidence**:  
- Trajectory `R06` confirms all steps are required, with `process_score` incrementally increasing (0.125 → 1.0) and `task_success`: true.  
- Missing any step (e.g., omitting `resolve_door_positions`) would void the candidate, as seen in the irreversible failure of repeated actions.
