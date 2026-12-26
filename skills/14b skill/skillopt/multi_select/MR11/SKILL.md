

**Final Device Inclusion Rules**

- **Always required**:
  - `a` (Main lighting)
  - `b` (Door occupancy sign)

- **Conditional requirements**:
  - `c` (Projector) if `presentation` is true
  - `d` (Video conferencing terminal) if `remote_attendees` is true
  - `f` (Shared whiteboard link) if `training` is true

- **Never required**:
  - `e` (Lectern amplification)
  - `x` (Background music)
  - `y` (Decorative lights)

- **Breakout_groups** does not require any device from the catalog.

**Failure Conditions**:
- Missing `a` or `b` in any scenario causes failure.
- Enabling `e`, `x`, or `y` causes failure.
- Enabling `f` when `training` is false causes failure.
- Enabling `d` when `remote_attendees` is false causes failure.
- Enabling `c` when `presentation` is false causes failure.
