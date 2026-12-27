

### Publication Rule
If the required_output is not in available_outputs, then the publish action is rejected.

**Conditions**: 
- `required_output` must be present in `available_outputs`
- `publish` action is only allowed when this condition is met

**Effect**: 
- Publication is rejected if the required output is missing

### Action Validation Rules

**resolve_door_positions**
- Only allowed if `wall_solids` is in available_outputs
- Otherwise voids the candidate

**publish**
- Only allowed if:
  - `walls_with_openings` is present for `complete_model`
  - `floor_slabs` is present for `floor_slabs`

### Mandatory Steps
split_intersections → weld_endpoints → build_wall_footprints → trace_rooms

Step order must follow tool dependencies: extrude_walls must precede trace_rooms, which must precede resolve_door_positions.
