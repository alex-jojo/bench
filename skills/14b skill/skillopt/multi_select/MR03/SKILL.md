

## Device Enablement Rules

- **a (Main lighting)** is always required
- **b (Door occupancy sign)** is always required
- **c (Projector)** is required if `presentation` is true
- **d (Video conferencing terminal)** is required if `remote_attendees` is true or `training` is true
- **e (Lectern amplification)** is required if `training` is true or `breakout_groups` is true
- **f (Shared whiteboard link)** is required if `breakout_groups` is true
- **x (Background music)** and **y (Decorative lights)** are never required

**Selection Rules**
- `ready()` is valid only when on-list contains exactly: {'a', 'b', 'c' if presentation, 'd' if remote_attendees or training, 'e' if training or breakout_groups, 'f' if breakout_groups}.
- Repeating devices or invalid enables consume turns without reward.

**State Transition Rules**
- Enabling a device adds it permanently to the on-list. Repeats leave it unchanged.
- `ready()` transitions status to 'ready' only if on-list matches required set.

**Reward Rules**
- First valid enable_device for required device earns +1.
- Subsequent enables or unnecessary devices earn 0.
- Final `ready()` always earns 0.
