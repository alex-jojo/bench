

## Device Enable Rules
- Always enable device `a` (Main lighting)
- Always enable device `b` (Door occupancy sign)
- Always enable device `e` (Lectern amplification)
- Enable device `c` (Projector) if `presentation` is true
- Enable device `d` (Video conferencing terminal) if `remote_attendees` is true
- Enable device `f` (Shared whiteboard link) if `breakout_groups` is true

**Never enable**: `y` (Decorative lights), `x` (Background music)

## Dependency Constraints
- `d` requires `remote_attendees` = true
- `c` requires `presentation` = true
- `f` requires `breakout_groups` = true

## State Transitions
- `a` and `b` must be enabled before `ready()`
- `d` must be enabled before `ready()` if `remote_attendees` is true
- `ready()` fails if any required device is missing or any unnecessary device is enabled
