---
name: dependency-fp09-r16
description: |
  Sequential Processing for Complete Model Assembly with Wall Network Reuse
---

### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
- [reuse skill: wall-network-calibration-and-construction | when: wall axes and assembled plan are available | provides: wall_network]  
- `resolve_door_positions` must occur after `wall_network` (door_positions require wall network).  
- `trace_rooms` must occur before `build_floor_slabs` (room_boundaries inform floor slab placement).  
- `extrude_walls` requires `build_wall_footprints` (wall_solids depend on footprints).  
- `cut_openings` depends on `resolve_door_positions` (door_positions guide openings).  

**Observations Establish:**  
- The trajectory confirms that the sequence of operations in R16 successfully produces the `complete_model` by fulfilling all dependencies.  
- The process_score increments linearly with each required step, indicating no missing operations.  

**Untested Possibilities:**  
- Alternative ordering of non-dependent steps (e.g., `split_intersections` vs. `stitch_sheets`) might exist but are not explored here.  
- Other workflows could potentially use `calibrate_mosaic` or `calibrate_east_sheet`/`calibrate_west_sheet` if metric alignment is required.  

**Ruled Out in This Case:**  
- Repeating steps (e.g., re-calibrating sheets) or omitting critical steps (e.g., `extrude_walls`) would void the candidate, as seen in the irreversible failure semantics.  
- Skipping `trace_rooms` would leave `room_boundaries` absent, preventing `build_floor_slabs` from completing.  

**Unresolved Cases:**  
- The role of `split_intersections` or `stitch_sheets` in this trajectory is untested, as they were not used.  
- The necessity of `calibrate_mosaic` for metric alignment is not confirmed here, as the `assembled_plan` was already in starting_stock.  

**Applicability:**  
This skill applies to workflows requiring floor-plan models with doors, rooms, and walls, but assumes the starting_stock includes `assembled_plan`, `split_axes`, and `wall_axes`. Alternative paths may exist if these prerequisites differ.
