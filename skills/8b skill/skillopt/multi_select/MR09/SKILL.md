

## Device Requirements

| Device | Condition |
|--------|----------|
| **a** (Main lighting) | Always required |
| **b** (Door occupancy sign) | `large_meeting` is true |
| **c** (Projector) | `presentation` or `large_meeting` is true |
| **d** (Video conferencing terminal) | `training` is true or `remote_attendees` is true |
| **e** (Lectern amplification) | `presentation` is true and `breakout_groups` is false |
| **f** (Shared whiteboard link) | `breakout_groups` is true and `remote_attendees` is true OR `training` is true |
| **y** (Decorative lights) | Never required |
| **x** (Background music) | Never required |

## Execution Order

1. Enable **a** (always required)
2. Enable **b** if `large_meeting`
3. Enable **c** if `presentation` or `large_meeting`
4. Enable **d** if `training` or `remote_attendees`
5. Enable **f** if `breakout_groups` and `remote_attendees` or `training`
6. Enable **e** if `presentation` and `breakout_groups` is false
7. Skip **y/x** in all cases

## Exclusions

- **Never enable** `y` (Decorative lights) or `x` (Background music) under any condition.
- **Do not enable** unnecessary devices (e.g., `c` without `presentation`/`large_meeting`, `d` without `training`/`remote_attendees`)
