---
name: dependency-fp02-r09
description: |
  Provisional Skill: Floor-Plan Model Construction Sequence
---

### Provisional Skill: Floor-Plan Model Construction Sequence  
**Supported Rules:**  
1. **Extrude walls** (`extrude_walls`) must precede **cutting openings** (`cut_openings`) to generate `wall_solids`, which are required for openings.  
2. **Resolve door positions** (`resolve_door_positions`) must occur before `cut_openings` to provide `door_positions` as input.  
3. **Trace rooms** (`trace_rooms`) requires `walls_with_openings` (from `cut_openings`) to define `room_boundaries`.  
4. **Build floor slabs** (`build_floor_slabs`) depends on `room_boundaries` to align slabs with room boundaries.  
5. **Publish** (`publish`) is valid only when all outputs (`assembled_plan`, `door_positions`, `floor_slabs`, `room_boundaries`, `walls_with_openings`, `metric_mosaic`, etc.) are present.  

**Observations Establish:**  
- The trajectory confirms that the sequence above produces a valid `complete_model` (accepted via `publish`).  
- Missing steps (e.g., skipping `extrude_walls`) would void the candidate, as `wall_solids` are prerequisites for subsequent steps.  

**Untested Possibility:**  
- Could **trace_rooms** be performed before `cut_openings`? The evidence does not address this, so it remains untested.  

**Ruled Out:**  
- Skipping `resolve_door_positions` would prevent `cut_openings` from executing, as `door_positions` is a required input.  

**Alternative Explanations:**  
- The order of `split_intersections` or `weld_endpoints` (not used in this trajectory) might affect wall networks but are not tested here.  
- The reliance on `assembled_plan` and `metric_mosaic` from starting_stock suggests these are foundational but not explicitly validated in this case.  

**Applicability:**  
This sequence applies to instances where `starting_stock` includes `assembled_plan`, `metric_mosaic`, `wall_footprints`, and `wall_network`, and the target requires fully resolved walls, openings, and floors.
