---
name: sequential-floor-plan-workflow
description: |
  A high-level workflow for generating a complete floor plan model through sequential processing steps.
---

# Sequential Floor Plan Workflow

## Purpose
Provide a structured, ordered sequence of processing steps to generate a complete floor plan model, ensuring all geometric and structural dependencies are resolved before final output.

## When to Use
When a work order requires generating a complete floor plan model from fragmented drawings, ensuring all intermediate outputs (e.g., wall networks, room boundaries, door positions) are validated before final submission.

## Inputs / Expected Context
- Fragmented drawing components (east/west sheets, assembled_plan)
- Initial wall axes and intersections
- Starting stock inventory (source_sheets, wall_network, wall_axes)

## Workflow
1. **Calibrate Fragments**: Align east and west sheets using calibrate_east_sheet and calibrate_west_sheet.
2. **Stitch Fragments**: Combine fragments into a unified assembled_plan via stitch_sheets.
3. **Extract Wall Axes**: Identify wall axes across the plan using extract_wall_axes.
4. **Split Intersections**: Refine axes at crossings using split_intersections.
5. **Weld Endpoints**: Connect coincident endpoints to form a coherent wall network via weld_endpoints.
6. **Trace Rooms**: Identify enclosed rooms and their boundaries using trace_rooms.
7. **Resolve Door Positions**: Locate scheduled openings in model coordinates via resolve_door_positions.
8. **Cut Openings**: Modify wall solids to include scheduled openings via cut_openings.
9. **Build Floor Slabs**: Generate final floor slabs for all enclosed rooms via build_floor_slabs.

## Verification
- All intermediate outputs (wall_network, room_boundaries, door_positions, walls_with_openings) must be confirmed in the inventory.
- Final output (floor_slabs) must be explicitly generated and validated via publication.

## Constraints / Guardrails
- Steps must follow the specified order; skipping or reordering critical steps (e.g., weld_endpoints before trace_rooms) voids the candidate.
- Single-use processing: Repeating completed steps (e.g., extrude_walls after wall_solids is already in inventory) voids the candidate.
- Required outputs (e.g., door_positions, walls_with_openings) must be explicitly generated; inferred outputs are invalid.

## Output
A complete floor plan model with validated floor slabs for all enclosed rooms, confirmed through successful publication.
