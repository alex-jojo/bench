

## Required Output Verification
Before using the 'publish' tool, confirm all required outputs for the deliverable are in the confirmed inventory. For floor plans, this includes: wall_solids, walls_with_openings, floor_slabs, door_positions, and assembled_plan.

## Structural Preparation
Always execute split_intersections, weld_endpoints, build_wall_footprints, and trace_rooms in sequence to establish foundational plan elements before generating deliverables.

## Resolve Door Positions First
Always perform `resolve_door_positions` before `cut_openings` to ensure accurate door placement in wall structures.

## Direct Publication
Publish the required output immediately after its generation, ensuring all dependencies are satisfied in the inventory before final submission.
