

## Device Requirements

- **Main lighting (a)**: Always required.
- **Door occupancy sign (b)**: Always required.
- **Video conferencing terminal (d)**: Required if `remote_attendees` is true.
- **Projector (c)**: Required if `presentation` or `training` is true.
- **Lectern amplification (e)**: Required if `presentation` or `training` is true.
- **Shared whiteboard link (f)**: Required if `breakout_groups` is true and `remote_attendees` is true, or `training` is true.
- **Background music (x)**: Required if `training` is true.
- **Decorative lights (y)**: Required if `breakout_groups` is true and `large_meeting` is false.

## Excluded Devices
- **Never enable** `e` (Lectern amplification) if `presentation` or `training` is false.
- **Never enable** `f` (Shared whiteboard link) if `breakout_groups` is false and `remote_attendees` is false and `training` is false.
- **Never enable** `x` (Background music) if `training` is false.
- **Never enable** `y` (Decorative lights) if `breakout_groups` is false or `large_meeting` is true.
