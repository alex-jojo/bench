

### Unified Device Enablement Rules

- **Always Required:**
  - `a` (Main lighting)
  - `b` (Door occupancy sign)
  - `c` (Projector)
  - `e` (Lectern amplification)

- **Conditional Requirements:**
  - `d` (Video conferencing terminal) is required when `remote_attendees` is true.
  - `f` (Shared whiteboard link) is required when `breakout_groups` is true.

- **Excluded:**
  - `x` (Background music)
  - `y` (Decorative lights)

- **Validation Rules:**
  - Final on-list must match exactly these rules
  - Rewards only for first valid enable_device call per required device
