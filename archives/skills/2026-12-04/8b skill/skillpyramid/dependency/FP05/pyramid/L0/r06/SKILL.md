---
name: dependency-fp05-r06
description: |
  Provisional Skill: Sequential Processing for Wall Openings
---

### Provisional Skill: Sequential Processing for Wall Openings  
**Supported Rule**: To produce `walls_with_openings`, the following steps must be executed in order:  
1. **Resolve door positions** (`resolve_door_positions`) to determine opening locations.  
2. **Extrude walls** (`extrude_walls`) to create full-height wall solids.  
3. **Build wall footprints** (`build_wall_footprints`) to establish foundational wall structures.  
4. **Cut openings** (`cut_openings`) using resolved door positions and extruded walls.  

**Observations Establish**:  
- The trajectory confirms that `walls_with_openings` is generated only after `door_positions`, `wall_solids`, and `wall_footprints` are available (steps 6–7).  
- The sequence is irreversible: prior steps (e.g., `extract_wall_axes`, `split_intersections`, `weld_endpoints`) prepare the wall network but do not directly enable `cut_openings`.  

**Untested Possibility**:  
- Could `cut_openings` be performed without `resolve_door_positions`? The evidence rules this out in this case, as `door_positions` is a prerequisite. However, alternative workflows (e.g., manual opening placement) are not excluded by this single example.  

**Applicability**: Valid when starting stock includes `assembled_plan`, `east_metric`, `source_sheets`, and `west_metric` (as in this instance).  
**Unresolved Case**: If door positions are missing, `cut_openings` cannot proceed, but the trajectory does not test this scenario.  

**Citation**: Trajectory `R06` (FP05) demonstrates the confirmed sequence, with `walls_with_openings` achieved via step 7.
