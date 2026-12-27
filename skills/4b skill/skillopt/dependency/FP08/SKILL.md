

### Rule: resolve_door_positions requires walls_with_openings
If walls_with_openings is not present in available_outputs, resolve_door_positions cannot be executed. This prerequisite ensures door positions are calculated after wall openings are defined.

### Rule: publish requires door_positions and walls_with_openings
Publication is only allowed if both door_positions and walls_with_openings are present in available_outputs. These outputs are critical for completing the model with door openings.

### Rule: build_floor_slabs must be performed before publish
For tasks requiring floor_slabs as output, build_floor_slabs must be executed before publication. This ensures the required floor structure is generated.

If the required output is walls_with_openings, then resolve_door_positions and cut_openings must be executed. If wall_solids are not in the starting_stock, then extrude_walls must be executed.

### Rule: Required Output Availability for Publication

**Conditions:**
- The required output must be present in `available_outputs` at the time of `publish`.

**Effect:**
- If the required output is not in `available_outputs`, the `publish` action is rejected with `publication_rejected` status.

**Dependency:**
- `publish` tool requires the `required_output` to be in `available_outputs` as confirmed by the `observation` field.

### Rule: complete_model requires floor_slabs and walls_with_openings
If required_output is complete_model, then floor_slabs and walls_with_openings must be in available_outputs. Otherwise, publication is rejected.
