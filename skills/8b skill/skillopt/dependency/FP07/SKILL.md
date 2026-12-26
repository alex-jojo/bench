

## Dependency Chains

| Target Output       | Required Inputs                          | Mandatory Operation       | Execution Order                     |
|---------------------|------------------------------------------|---------------------------|-------------------------------------|
| floor_slabs         | room_boundaries, wall_network, assembled_plan | build_floor_slabs         | After trace_rooms and stitch_sheets |
| walls_with_openings | wall_solids, door_positions              | cut_openings              | After resolve_door_positions        |
| wall_solids         | wall_network, wall_footprints            | extrude_walls             | Before resolve_door_positions       |
| door_positions      | wall_solids                              | resolve_door_positions    | After split_intersections           |

## Ordered Decisions
- If split_axes missing → split_intersections
- If wall_network missing → weld_endpoints
- If wall_footprints missing → build_wall_footprints
- If room_boundaries missing → trace_rooms
- If door_positions required → extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → trace_rooms → resolve_door_positions
- If walls_with_openings required → extrude_walls (requires wall_footprints) → cut_openings (requires resolve_door_positions)

## Publication Precondition
`publish` requires: `floor_slabs`, `door_positions`, `walls_with_openings` to be in `available_outputs`.

Publish when required_output exists in confirmed inventory
