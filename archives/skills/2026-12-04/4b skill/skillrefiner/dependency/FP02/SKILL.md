name: workflow-dependency

description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced Rules
- Follow the exact sequence: [build_wall_footprints, extrude_walls, resolve_door_positions, cut_openings, trace_rooms, build_floor_slabs] when floor_slabs, door_positions, and walls_with_openings are required
- Enforce [extrude_walls → resolve_door_positions → cut_openings] sequence for walls_with_openings deliverable
- Require [extract_wall_axes, split_intersections, weld_endpoints, trace_rooms] to be completed before build_floor_slabs
- Explicitly call build_floor_slabs when floor_slabs is in required_outputs
- Mandate cut_openings execution when walls_with_openings is required
- Require resolve_door_positions when door_positions is needed

## Guardrails
- Do not skip cut_openings or resolve_door_positions for required outputs
- Prioritize tool execution based on workflow dependencies, not output presence
- Use starting_stock items when applicable but avoid redundant calibration steps