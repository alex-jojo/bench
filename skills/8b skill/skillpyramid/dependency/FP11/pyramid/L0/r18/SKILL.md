---
name: dependency-fp11-r18
description: |
  Provisional Skill: Sequential Processing for Complete Floor-Plan Model
---

### Provisional Skill: Sequential Processing for Complete Floor-Plan Model  
**Supported Rules:**  
1. **Build Floor Slabs and Wall Footprints First:** `build_floor_slabs` and `build_wall_footprints` must precede wall extrusion to establish foundational geometry.  
2. **Extrude Walls to Create Solids:** `extrude_walls` requires `wall_footprints` (from step 2) to generate `wall_solids` (step 3).  
3. **Resolve Door Positions Before Cutting Openings:** `resolve_door_positions` (step 4) provides coordinates for `cut_openings` (step 5), ensuring accurate openings.  
4. **Publish Only After All Components Are Ready:** `publish` (step 6) depends on `walls_with_openings` (step 5) and other prerequisites in `starting_stock`.  

**Applicability:** Valid for instances with `assembled_plan`, `room_boundaries`, `wall_network`, and `split_axes` in starting_stock.  

**Unresolved Cases:**  
- **Alternative Order:** Could `split_intersections` or `extract_wall_axes` be reordered? The evidence does not rule out dependencies here.  
- **Missing Steps:** If `wall_solids` are missing, `cut_openings` would fail, but this trajectory assumes prior completion.  

**Citation:** Trajectory `R18` (FP11) demonstrates this sequence successfully, with `process_score` reaching 1.0 upon publication.
