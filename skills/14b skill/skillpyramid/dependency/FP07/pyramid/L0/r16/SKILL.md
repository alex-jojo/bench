---
name: dependency-fp07-r16
description: |
  Provisional Skill: **Construct Floor Slabs and Cut Wall Openings for Complete Model**
---

### Provisional Skill: **Construct Floor Slabs and Cut Wall Openings for Complete Model**

**Supported Rules:**  
- **Floor slabs** must be built after identifying **room boundaries** (via `trace_rooms`) to ensure alignment with enclosed spaces.  
- **Scheduled door openings** require resolving their positions (`resolve_door_positions`) before cutting them into wall solids (`cut_openings`).  
- **Wall solids** (already present in starting_stock) are modified directly for openings, bypassing the need to re-extrude walls.  

**Applicability:**  
This sequence applies when the starting inventory includes `wall_solids`, `room_boundaries`, and `door_positions` (derived from `resolve_door_positions`). The steps ensure all required components (`floor_slabs`, `walls_with_openings`) are present for submission.  

**Unresolved Cases:**  
- Untested: Whether `extrude_walls` could be used instead of relying on pre-existing `wall_solids`.  
- Evidence rules out: Reusing `wall_footprints` or `wall_network` for openings, as `cut_openings` acts directly on `wall_solids`.  

**Cited Trajectory:** R16 (steps 1–5). Observations confirm that `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish` achieves the target with minimal calls.
