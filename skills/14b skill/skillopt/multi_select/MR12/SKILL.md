

**Core Device Requirements**

- **Always Required**:
  - `a` (Main lighting) must be enabled in every scenario.

- **Conditional Requirements**:
  - `d` (Video conferencing terminal) when `remote_attendees` is true.
  - `c` (Projector) when `presentation` is true.
  - `e` (Lectern amplification) when both `training` and `presentation` are true.
  - `b` (Door occupancy sign) when `large_meeting` is true.
  - `f` (Shared whiteboard link) when `breakout_groups` is true.

- **Never Required**:
  - `x` (Background music)
  - `y` (Decorative lights)

**Validation Rules**

- The final `ready()` call must be made after all required devices are enabled. Extra or missing devices cause failure.
- Enabling a device for the first time when required grants +1 reward. Repeating or enabling unnecessary devices gives 0 reward.
- Required devices not enabled (e.g., `a`, `d`, `c`, `e`, `b`, or `f` when conditions apply) result in failure.
- Including `x`, `y`, or any device not in the above lists also causes failure.
