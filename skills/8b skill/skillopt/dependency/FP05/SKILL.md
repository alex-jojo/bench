

## Required Output Verification
Before using the publish tool, ensure the required_output is in available_outputs by executing the processing tool that produces it. Check the tool's produces field against the task's required_output parameter.

## Wall Network Preparation
Process wall axes by sequentially executing: extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions. This creates the necessary wall network for door position calculation and subsequent construction.

## Wall Construction Sequence
Build wall footprints from the wall network after splitting intersections, then extrude walls to create solids. This establishes the foundation for openings and final deliverables.

## Room Boundaries & Deliverables
Trace rooms to identify boundaries after wall footprints are created. Build final deliverables (floor_slabs/walls_with_openings) only after all prerequisites are available.
