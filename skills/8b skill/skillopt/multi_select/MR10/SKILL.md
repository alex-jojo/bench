

## Device Requirements

| Device | Required When |
|--------|--------------|
| **a** (Main lighting) | `large_meeting == true` |
| **b** (Door occupancy sign) | `remote_attendees == true` or `large_meeting == true` |
| **c** (Projector) | `presentation == true` or `training == true` |
| **d** (Video conferencing terminal) | `remote_attendees == true` or `training == true` or `presentation == true` |
| **e** (Lectern amplification) | `training == true` |
| **f** (Shared whiteboard link) | `breakout_groups == true` and `remote_attendees == true` |
| **x** (Background music) | Never required |
| **y** (Decorative lights) | Never required |

## Ordered Enablement

1. Always enable **a** and **b** first.
2. If `presentation == true` → enable **c** and **e**.
3. If `remote_attendees == true` → enable **d**.
4. If `training == true` → enable **e** (if not already enabled).
5. If `breakout_groups == true` and `remote_attendees == true` → enable **f**.
6. Only enable **x** if `presentation == false` and `breakout_groups == false`.

## Exclusions

- **x** and **y** are never required under any conditions.
- Never enable **d** unless `remote_attendees == true`, `training == true`, or `presentation == true`.
- **e** is required for `training == true` regardless of `presentation`.
