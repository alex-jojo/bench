

## Device Enable Rules
- **Always enable** `a` (Main lighting) and `b` (Door occupancy sign)
- **Enable** `d` (Video conferencing terminal) if `remote_attendees` is true
- **Enable** `c` (Projector) if `presentation` is true
- **Enable** `e` (Lectern amplification) if `training` is true
- **Enable** `f` (Shared whiteboard link) if `breakout_groups` is true
- **Never enable** `y` (Decorative lights)

**Policy**: Devices are enabled only when their corresponding attribute conditions are met. Extra devices (e.g., decorative lights) are never required.
