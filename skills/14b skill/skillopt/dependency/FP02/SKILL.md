

## Submission Requirements

To use `publish`:
- `Room floors` (floor_slabs): available_outputs must include floor_slabs
- `Door-position table` (door_positions): available_outputs must include door_positions
- `Complete floor-plan model` (complete_model): requires both floor_slabs and walls_with_openings
- `publish` is valid only when required_output (from work_order) is in available_outputs

## Processing Dependencies

**Core Chains**:
1. Wall Network → Room Boundaries → Floor Slabs:
   `build_wall_footprints` → `extrude_walls` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`

2. Wall Openings Chain:
   `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `build_wall_footprints` (loop closure)

**Key Dependencies**:
- `build_floor_slabs` requires `room_boundaries` (from `trace_rooms`) and `wall_network` (from `weld_endpoints`)
- `resolve_door_positions` requires `wall_solids` (from `extrude_walls`) and `wall_network` (from `weld_endpoints`)
- `cut_openings` requires `door_positions` (from `resolve_door_positions`) and `wall_solids` (from `extrude_walls`)
- `calibrate_mosaic` runs only if `metric_mosaic` is not in starting_stock

## Ordered Processing

1. `extract_wall_axes` → `split_intersections` → `weld_endpoints`
2. `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`
3. `weld_endpoints` → `trace_rooms` → `build_floor_slabs`
4. `publish` must be last and only when all required artifacts are confirmed

## State Transitions

- `publish` requires both `walls_with_openings` and `floor_slabs` for complete_model
- `resolve_door_positions` must precede `cut_openings`
- `trace_rooms` requires `wall_network` from `weld_endpoints` or starting_stock
