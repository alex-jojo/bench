

**Processing Order Rules**:
| Required Sequence | Dependency | Support |
|------------------|------------|--------|
| `extrude_walls` → `cut_openings` | `walls_with_openings` production | 16 |
| `resolve_door_positions` → `cut_openings` | `door_positions` input | 12 |
| `wall_network` → `resolve_door_positions` | `wall_network` prerequisite | 8 |
| `stitch_sheets` → `calibrate_mosaic` | metric validation | 6 |

**Core Submission Rule**: `publish` is only valid when `required_output` is explicitly in `available_outputs` (supported by 14 failures/successes). For `complete_model`, both `floor_slabs` and `walls_with_openings` must be present. For `walls_with_openings`, only `walls_with_openings` is required.

**Conditional Execution Rules**:
- `resolve_door_positions` only required when deliverable includes door openings (e.g., `complete_model`) AND requires `assembled_plan`, `split_axes`, `wall_network`, and `room_boundaries`
- `build_floor_slabs` requires `room_boundaries` and `wall_solids` (from `extrude_walls`)
- `stitch_sheets` required if `assembled_plan` is missing, needing `east_metric` and `west_metric` as inputs

**Inventory Validation Rules**:
1. Missing required inputs (e.g., `wall_solids` for `cut_openings`) permanently voids the candidate.
2. `build_wall_footprints` produces `wall_footprints`, not `walls_with_openings`.
3. `resolve_door_positions` is unnecessary for floor_slabs-only targets.
