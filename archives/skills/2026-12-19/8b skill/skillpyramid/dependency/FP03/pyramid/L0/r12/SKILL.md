---
name: dependency-fp03-r12
description: |
  Provisional Skill: Building Floor Slabs Requires Room Boundaries
---

### Provisional Skill: Building Floor Slabs Requires Room Boundaries  
**Supported Rule**: To produce `floor_slabs`, the intermediate output `room_boundaries` must first be generated via `trace_rooms`. This requires prior steps:  
1. **Split axes** (`split_intersections`) to prepare wall axes.  
2. **Weld endpoints** (`weld_endpoints`) to form a coherent wall network.  
3. **Trace rooms** (`trace_rooms`) to identify enclosed spaces.  

**Observations**:  
- In trajectory `R12`, `room_boundaries` was generated after `split_intersections`, `weld_endpoints`, and `trace_rooms`, enabling `build_floor_slabs` to complete successfully.  
- The sequence is irreversible: omitting `trace_rooms` (or prior steps) would leave `room_boundaries` missing, blocking `floor_slabs` production.  

**Unresolved Cases**:  
- Alternative workflows might exist if `room_boundaries` is derived differently (e.g., from `wall_solids` or `wall_footprints`), but this trajectory rules out such paths.  
- The necessity of `split_intersections` and `weld_endpoints` depends on the initial `wall_axes` availability, which may vary across instances.  

**Applicability**: Valid only when `assembled_plan`, `wall_axes`, and `source_sheets` are present in starting_stock, as in this case.
