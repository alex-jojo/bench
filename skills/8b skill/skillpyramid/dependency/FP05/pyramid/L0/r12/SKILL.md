---
name: dependency-fp05-r12
description: |
  Provisional Skill: Constructing Floor Slabs via Room Boundaries and Wall Footprints
---

### Provisional Skill: Constructing Floor Slabs via Room Boundaries and Wall Footprints  
**Supported Rule**: To deliver `floor_slabs`, the sequence `trace_rooms → build_wall_footprints → build_floor_slabs` is valid, requiring prior completion of `split_intersections` and `weld_endpoints` to form `wall_network`.  
**Applicability**: This sequence applies when `assembled_plan`, `wall_axes`, and calibrated fragments (`east_metric`, `west_metric`) are available in the starting stock.  
**Unresolved Cases**: Alternative orderings (e.g., building walls before tracing rooms) may still be viable but are not tested here. The evidence does not rule out other dependencies, such as direct use of `wall_solids` instead of `wall_footprints`.  
**Citation**: Trajectory `R12` (steps 4–6) confirms `trace_rooms` and `build_wall_footprints` as prerequisites for `build_floor_slabs`, with `wall_network` (from steps 2–3) enabling wall structure integrity.
