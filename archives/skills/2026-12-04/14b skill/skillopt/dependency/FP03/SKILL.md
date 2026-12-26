

## Critical Output Verification
Before using the `publish` tool, **inspect available_outputs** to confirm the required deliverable is present. If missing, execute the processing step that directly produces it (e.g., `resolve_door_positions` → `door_positions`, `build_floor_slabs` → `floor_slabs`, `cut_openings` → `walls_with_openings`).

## Critical Processing Dependencies
Always verify required output dependencies before acting. For example:
- To deliver `floor_slabs`, ensure `room_boundaries` is available and call `build_floor_slabs`.
- To deliver `walls_with_openings`, execute `extrude_walls` → `cut_openings` in sequence.

## Structural Preparation
Always process wall axes by splitting intersections and welding endpoints to form a wall network before extruding walls or building footprints. This ensures structural coherence for subsequent operations.

## Processing Order Rules
Always process wall network operations (weld_endpoints, extrude_walls) before room boundary identification (trace_rooms) to ensure structural integrity before spatial analysis.
