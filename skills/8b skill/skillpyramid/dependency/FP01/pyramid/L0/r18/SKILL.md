---
name: dependency-fp01-r18
description: |
  Provisional Skill: Wall Openings Workflow
---

### Provisional Skill: Wall Openings Workflow  
**Supported Rules:**  
1. **Dependency Chain for `walls_with_openings`:**  
   - `cut_openings` requires `door_positions` and `wall_solids`.  
   - `door_positions` is resolved via `resolve_door_positions`, which depends on `wall_solids` (produced by `extrude_walls`).  
   - `extrude_walls` requires `wall_footprints` (produced by `build_wall_footprints`), which depends on `wall_network` (produced by `weld_endpoints` and `split_intersections`).  
   - `split_intersections` and `weld_endpoints` are prerequisites for forming `wall_network`, enabling accurate wall extrusion.  

2. **Order Sensitivity:**  
   - `resolve_door_positions` must occur **after** `extrude_walls` to ensure `wall_solids` are available for door placement.  
   - `cut_openings` must be performed **after** `resolve_door_positions` to align openings with door coordinates.  

**Unresolved Cases:**  
- **Alternative Path:** Could `resolve_door_positions` use `wall_axes` (from starting stock) instead of `wall_solids`? The evidence rules this out in this instance, as `wall_solids` were explicitly used.  
- **Tool Redundancy:** Could `split_intersections` or `weld_endpoints` be omitted if `wall_network` is inferred from `wall_axes`? The trajectory shows these steps were critical for forming `wall_network`, so their omission would void the workflow.  

**Observations:**  
- Trajectory `R18` successfully achieved `walls_with_openings` by following the above chain, confirming the dependency rules.  
- No irreversible failures occurred, validating the sequence.  

**Applicability:**  
This skill applies to instances requiring wall openings where `wall_solids` and `door_positions` are prerequisites. It assumes starting stock includes `wall_axes` or similar data for network construction.
