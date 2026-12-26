

### Device Enablement Rules

- **Always Required Devices**
  - `a` (Main lighting) is always required.
  - `b` (Door occupancy sign) is always required.

- **Conditional Device Requirements**
  - `c` (Projector): Required if `presentation` is true.
  - `d` (Video conferencing terminal): Required if `remote_attendees`, `presentation`, or `training` is true.
  - `e` (Lectern amplification): Required if `training` is true OR (`presentation` is true AND `large_meeting` is true).
  - `f` (Shared whiteboard link): Required if `breakout_groups` is true.
  - Devices `x` (Background music) and `y` (Decorative lights) are never required.
