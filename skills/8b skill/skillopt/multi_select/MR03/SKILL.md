

## Device Enable Rules

### Conditional Requirements:
- **Enable 'a' (Main lighting)** if `large_meeting` is true
- **Enable 'b' (Door occupancy sign)** if `remote_attendees` or `training` is true
- **Enable 'c' (Projector)** if `presentation` is true
- **Enable 'd' (Video conferencing terminal)** if `remote_attendees` or `training` is true
- **Enable 'e' (Lectern amplification)** if `training` or `breakout_groups` is true
- **Enable 'f' (Shared whiteboard link)** if `breakout_groups` is true
- **Enable 'y' (Decorative lights)** if `presentation` or `breakout_groups` is true

### Prohibited Actions:
- **Never enable 'x' (Background music)** under any conditions
