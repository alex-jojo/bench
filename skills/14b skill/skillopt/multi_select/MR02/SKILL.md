

**Device Requirements Rules**

- **a (Main lighting)** and **b (Door occupancy sign)** are always required for any booking.
- **c (Projector)** is required when `presentation` is true.
- **d (Video conferencing terminal)** is required when `remote_attendees` is true.
- **e (Lectern amplification)** is required when `training` is true **or** `large_meeting` is true.
- **f (Shared whiteboard link)** is required when both `breakout_groups` and `remote_attendees` are true.

**Exclusions**
- **x (Background music)** and **y (Decorative lights)** are never required.

**State Transitions**

- Enabling `a` or `b` is always valid and adds them to the on-list with a reward of 1 if first enabled.
- Enabling `c`, `d`, `e`, or `f` is valid only when their respective conditions are met; otherwise, they earn 0.
- Repeating devices or invalid calls consume turns but leave the on-list unchanged.

**Dependencies**

- The `ready()` action is only valid when the on-list contains exactly: a, b, plus c/d/e/f based on conditions. Any missing or extra devices result in task failure.
