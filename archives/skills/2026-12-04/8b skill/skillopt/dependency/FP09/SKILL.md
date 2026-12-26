

## Preprocessing Pattern
Always stitch sheets first, then sequentially apply extract_wall_axes → split_intersections → weld_endpoints to create a wall network before task-specific processing.

## Wall Network Foundation
Weld endpoints first to create a wall network, which establishes connectivity required for room boundary detection and door position resolution.

## Room & Structure Workflow
Trace rooms after forming the wall network, then build floor slabs as a mandatory step before handling specialized wall operations like door openings.

## Door Handling Protocol
Resolve door positions after the wall network is established, then cut openings in wall solids to align with scheduled openings.
