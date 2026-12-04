

## Core Workflow Principles

1. **Submission Discipline**: Only use the `publish` tool when all required deliverables are explicitly listed in `available_outputs`.

2. **Plan Preparation Sequence**: Always complete plan structure operations (stitch_sheets, calibrate_*sheets, extract_wall_axes, split_intersections, weld_endpoints) before proceeding to geometric construction.

3. **Room Boundary Dependency**: `trace_rooms` must be completed before `build_floor_slabs` to ensure accurate room-specific floor slab generation.

4. **Wall Construction Order**: Follow `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` for wall model construction to maintain geometric coherence.

## Critical Output Generation Rule
Always execute the processing tool that directly produces the required_output specified in the work order **before** using the publish tool. For example:
- If required_output is `door_positions`, run `resolve_door_positions` first.
- If required_output is `floor_slabs`, run `build_floor_slabs` first.
- If required_output is `walls_with_openings`, run `cut_openings` first.
This ensures the deliverable is in the confirmed inventory when submitting.

## Structural Foundation Priority
Always process foundational elements (split_intersections, weld_endpoints, build_wall_footprints) before detailed operations to ensure geometric integrity.

## Output Verification Protocol
Before using `publish`, confirm inventory contains all required deliverable components (e.g., `walls_with_openings`, `floor_slabs`, `room_boundaries`) as specified in the work order target.
