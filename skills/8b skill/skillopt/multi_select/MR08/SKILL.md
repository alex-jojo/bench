

## Device Requirements

- **a (Main lighting)**: Always required.
- **b (Door occupancy sign)**: Always required.
- **c (Projector)**: Required if `breakout_groups` or `presentation` is true.
- **d (Video conferencing terminal)**: Required if `remote_attendees`, `training`, or `breakout_groups` is true.
- **e (Lectern amplification)**: Required if `training`, `presentation`, or `breakout_groups` is true.
- **f (Shared whiteboard link)**: Required if `training` or `breakout_groups` is true.
- **x (Background music)**: Required if `large_meeting` is true.
- **y (Decorative lights)**: Required if `large_meeting` is true.

## Exclusions

- **c (Projector)**: Excluded when `breakout_groups` or `presentation` is false.
- **d (Video conferencing terminal)**: Excluded when `remote_attendees`, `training`, or `breakout_groups` is false.
- **e (Lectern amplification)**: Excluded when `training`, `presentation`, or `breakout_groups` is false.
- **f (Shared whiteboard link)**: Excluded when `training` or `breakout_groups` is false.
- **x (Background music)**: Excluded when `large_meeting` is false.
- **y (Decorative lights)**: Excluded when `large_meeting` is false.
