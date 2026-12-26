---
name: dependency-fp01-r09
description: |
  Provisional Skill: Sequential Processing for Complete Model Assembly
---

### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
1. **Dependent Order of Operations:**  
   - Wall footprints (`build_wall_footprints`) must precede wall extrusion (`extrude_walls`) to generate `wall_solids`.  
   - Door positions (`resolve_door_positions`) are required before cutting openings (`cut_openings`) to produce `walls_with_openings`.  
   - Room boundaries (`trace_rooms`) must be resolved before constructing floor slabs (`build_floor_slabs`).  
   - All intermediate outputs (e.g., `wall_network`, `split_axes`, `assembled_plan`) from the starting stock are reusable and must be retained to avoid voiding the candidate.  

2. **Publication Trigger:**  
   - The `publish` tool is valid **only** when all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`, etc.) are present in the inventory.  

**Applicability:**  
This sequence applies to work orders requiring a complete model with walls, floors, and door openings, given starting stock including `assembled_plan`, `split_axes`, `wall_network`, and calibrated fragments (`east_metric`, `west_metric`).  

**Unresolved Cases:**  
- **Alternative Paths:** If `trace_rooms` were omitted, `room_boundaries` would be missing, invalidating `build_floor_slabs`. However, the evidence confirms `room_boundaries` was produced, ruling out this possibility.  
- **Missing Dependencies:** If `resolve_door_positions` were skipped, `cut_openings` would fail (observed as a voided candidate in invalid trajectories). This case rules out skipping door position resolution.  

**Cited Observations:**  
- Trajectory R09’s `process_score` increments by 1/7 per step, confirming each operation was required and missing earlier steps would reduce the score.  
- The terminal `publish` action succeeded only after all outputs were available, validating the dependency chain.  

**Limitation:**  
This skill applies to instances with the same starting stock and target deliverable. Variations in initial inventory (e.g., missing `assembled_plan`) may require different sequences.
