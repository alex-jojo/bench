---
name: dependency-fp08-r13
description: |
  Provisional Skill: Sequential Wall and Floor Construction with Door Integration
---

### Provisional Skill: Sequential Wall and Floor Construction with Door Integration

**Supported Rules:**  
1. **Wall Network Foundation:** `weld_endpoints` must precede wall construction to form a continuous network (`wall_network`).  
2. **Wall Extrusion Dependency:** `extrude_walls` requires `wall_footprints` (built via `build_wall_footprints`) and `wall_network` to generate `wall_solids`.  
3. **Room Boundaries:** `trace_rooms` depends on existing walls (`wall_solids`) to define `room_boundaries`.  
4. **Floor Integration:** `build_floor_slabs` is executed after walls and rooms are defined to avoid conflicts.  
5. **Door Workflow:** `resolve_door_positions` and `cut_openings` must occur after `wall_solids` are created to ensure openings align with structural walls.  

**Observations Establish:**  
- The trajectory confirms that `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` is a valid sequence.  
- `publish` succeeds only when all outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) are present.  

**Untested Possibilities:**  
- **Alternative Order:** Building floors (`build_floor_slabs`) before walls might conflict with wall extrusion, but the evidence here rules this out as walls are prerequisite for floors.  
- **Skipping Door Steps:** Omitting `resolve_door_positions` would prevent `cut_openings`, but the trajectory shows both are required for the final model.  

**Unresolved Cases:**  
- The role of `split_intersections` or `calibrate_*` tools is not tested here, as they were not used in the successful trajectory.  
- Whether `metric_mosaic` or `assembled_plan` influence wall/floor alignment remains unverified.  

**Applicability:**  
This skill applies to work orders requiring integrated wall/floor models with door openings, provided starting stock includes `assembled_plan`, `split_axes`, and `wall_axes`.  

**Citation:** Trajectory R13 (FP08) validates the sequence, with `process_score` reaching 1.0 upon publication.
