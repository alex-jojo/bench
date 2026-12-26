---
name: dependency-fp03-r17
description: |
  Provisional Skill for Wall Model Delivery (Instance FP03-R17)
---

### Provisional Skill for Wall Model Delivery (Instance FP03-R17)

**Supported Rule:**  
To deliver `walls_with_openings`, **resolve_door_positions** (producing `door_positions`) and **cut_openings** (producing `walls_with_openings`) must be executed after **extrude_walls** (producing `wall_solids`). This sequence is required because `cut_openings` depends on both `wall_solids` (from extrusion) and `door_positions` (from resolving scheduled openings).

**Applicability:**  
- Observed in this trajectory: `extrude_walls` was completed (output `wall_solids` confirmed), but `resolve_door_positions` and `cut_openings` were skipped.  
- Publication failed because `walls_with_openings` was missing from the inventory, despite `publish` being called.  

**Unresolved Cases:**  
- Alternative paths (e.g., reordering `resolve_door_positions` before `extrude_walls`) are untested.  
- No evidence confirms whether `cut_openings` could bypass `resolve_door_positions` if door positions were precomputed.  

**Cited Trajectory:**  
- R17: Steps 1–7 completed up to `extrude_walls`, but `resolve_door_positions` and `cut_openings` were not executed.  
- Observation: `publish` failed due to missing `walls_with_openings`, confirming the dependency on `cut_openings`.  

**Actionable Insight:**  
Future tasks requiring `walls_with_openings` must include `resolve_door_positions` → `cut_openings` after `extrude_walls`. Skipping these steps, as in R17, voids the candidate for publication.

## Workflow
1. Execute `extrude_walls` using confirmed wall geometry to generate `wall_solids`.
2. [reuse skill: trace-rooms-for-room-boundaries | when: room boundaries needed for floor slabs | provides: room_boundaries]
3. Execute `resolve_door_positions` to generate `door_positions`.
4. Execute `cut_openings` using `wall_solids` and `door_positions` to produce `walls_with_openings`.
