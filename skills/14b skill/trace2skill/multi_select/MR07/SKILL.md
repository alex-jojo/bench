# Complete skill directory

## File SKILL.md

---
name: mr07-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

### Device Requirements by Attribute

Use these rules to determine required devices:
- **a (Main lighting)**: Required if `large_meeting=true` OR (`training=true` AND `breakout_groups=true`)
- **b (Door occupancy sign)**: Required if `large_meeting=true` OR `training=true`
- **c (Projector)**: Required if `presentation=true` OR (`training=true` AND `presentation=true`)
- **d (Video conferencing terminal)**: Required if `remote_attendees=true` OR (`training=true` AND (`presentation=true` OR `remote_attendees=true`))
- **e (Lectern amplification)**: Required if `presentation=true` OR (`training=true` AND (`breakout_groups=true` OR `presentation=true`))
- **f (Shared whiteboard link)**: Required if `breakout_groups=true` OR (`training=true` AND (`presentation=true` OR `remote_attendees=true`))

**Never enable**: x (Background music) or y (Decorative lights) unless explicitly requested in the booking.

## Procedure

[Detailed device policy](references/applicability-evidence.md) for edge cases and attribute combinations.

## Procedure
1. Parse the booking's attributes (presentation, remote_attendees, training, large_meeting, breakout_groups)
2. Cross-reference with the Device Requirements table above:
   a. **Training sessions (`training=true`)**: Always enable 'a' (Main lighting) and 'b' (Door occupancy sign). Enable 'c' (Projector) and 'e' (Lectern amplification) if `presentation=true`. Enable 'f' (Shared whiteboard link) if `breakout_groups=true`.
   b. **Large meetings (`large_meeting=true`)**: Enable 'a', 'b', and 'e' if not already enabled.
   c. **Remote attendees (`remote_attendees=true`)**: Enable 'd' (Video conferencing terminal).
   d. **Breakout groups (`breakout_groups=true`)**: Enable 'f' (Shared whiteboard link).
3. Use reward signals: `enable_device()` returns 1 if required, 0 if extraneous. Disable any device with 0 reward.
4. Confirm the on-list matches the calculated requirements exactly before calling `ready()`.
5. Never enable 'x' (Background music) or 'y' (Decorative lights) unless explicitly requested.


## File references/applicability-evidence.md

# Applicability Evidence

**Policy Notes:**
- Projector (c) is required for `presentation=true`, not `large_meeting=true`.
- Door occupancy sign (b) is required for `training=true` unconditionally.
- Lectern amplification (e) is required for `presentation=true` or `training=true` with breakout groups.
- Shared whiteboard (f) is strictly for `breakout_groups=true` or training with remote/presentation.

**Reward Validation:**
- Always verify device necessity via reward signals (1 = required, 0 = extraneous).

