

## Always Required Devices
- `a` (Main lighting) is always required.
- `b` (Door occupancy sign) is always required.

## Conditional Devices
- `d` (Video conferencing terminal) is required when `remote_attendees` is true.
- `c` (Projector) is required when `presentation` is true or `breakout_groups` is true.
- `f` (Shared whiteboard link) is required when `breakout_groups` is true and `presentation` is false.
- `e` (Lectern amplification) is required when `large_meeting` is true or `presentation` is true and `remote_attendees` is false.

## Exclusions
- `x` (Background music) and `y` (Decorative lights) are never required under any conditions.

Ordered decisions:
- If `remote_attendees` is true, enable `a`, `b`, `d` (precedence 1)
- If `presentation` is true, enable `c` (precedence 2)
- If `large_meeting` is true, enable `e` (precedence 3)
- If `breakout_groups` is true and `presentation` is false, enable `f` (precedence 4)
