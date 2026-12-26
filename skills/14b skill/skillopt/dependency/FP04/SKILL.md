

**Core Dependencies**
| Prerequisite | Produces | Required For |
|---|---|---|
| wall_footprints | wall_solids | extrude_walls → cut_openings |
| wall_network | room_boundaries | trace_rooms → build_floor_slabs |
| wall_solids + door_positions | walls_with_openings | publish |
| room_boundaries | floor_slabs | publish (if required_output=floor_slabs) |
| wall_network + room_boundaries | door_positions | resolve_door_positions → cut_openings |

**Dependency Requirements**
- `cut_openings` requires: `wall_solids` (from `extrude_walls`) AND `door_positions`
- `resolve_door_positions` requires: `wall_solids` (from `extrude_walls`) AND `room_boundaries`
- `publish` requires: All deliverables in work order (e.g., `floor_slabs` AND `walls_with_openings` for `complete_model`)
- `calibrate_mosaic` is mandatory if `metric_mosaic` is not in starting_stock

**Execution Order Constraints**
1. `extrude_walls` → `cut_openings`/`resolve_door_positions`
2. `build_floor_slabs` → `publish` (if `floor_slabs` is required)
3. `wall_solids` must be available before any operation dependent on wall geometry
4. For walls_with_openings: `build_wall_footprints` (if needed) → `extrude_walls` → `trace_rooms` → `resolve_door_positions` → `cut_openings`
5. For floor_slabs: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`

**State Transitions**
| Operation | Input | Output | Skippable? |
|---|---|---|---|
| extrude_walls | wall_footprints | wall_solids | ✅ (if in starting_stock) |
| resolve_door_positions | wall_solids + room_boundaries | door_positions | ❌ |
| cut_openings | wall_solids + door_positions | walls_with_openings | ❌ |
| trace_rooms | wall_network | room_boundaries | ✅ (if floor_slabs needed) |
| build_floor_slabs | room_boundaries | floor_slabs | ✅ (if in starting_stock) |
