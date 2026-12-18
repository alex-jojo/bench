

## Device Enable Rules
- Always enable `a` (Main lighting)
- Always enable `b` (Door occupancy sign)
- Always enable `e` (Lectern amplification)
- Enable `c` (Projector) if `presentation` is true or `breakout_groups` is true
- Enable `d` (Video conferencing terminal) if `remote_attendees` is true
- Enable `f` (Shared whiteboard link) if `training` is true or `breakout_groups` is true
- Enable `x` (Background music) if `breakout_groups` is true
- Enable `y` (Decorative lights) if `presentation` is true

## Device Constraints
- `a`, `b`, and `e` are always required
- `c` requires `presentation` = true or `breakout_groups` = true
- `d` requires `remote_attendees` = true
- `f` requires `training` = true or `breakout_groups` = true
- `x` requires `breakout_groups` = true
- `y` requires `presentation` = true

## Validation Logic
- Final on-list must match required devices exactly. Missing or extra devices cause failure. Required devices are determined by the five attributes without additional equipment

## Reward Mechanics
- First valid enable_device call for a required device earns 1 reward. First valid call for an unnecessary device earns 0. Repeated enables or invalid calls earn 0. The final ready() call confirms the complete and correct device set
