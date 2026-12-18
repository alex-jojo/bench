

## Device Requirements

### Always Required
- **Main lighting (a)**: Always enabled
- **Door occupancy sign (b)**: Always enabled

### Conditional Requirements
- **Video conferencing terminal (d)**: Enabled if `remote_attendees` is true or `training` is true
- **Projector (c)**: Enabled if `presentation` is true
- **Shared whiteboard link (f)**: Enabled if `breakout_groups` is true
- **Lectern amplification (e)**: Enabled if `large_meeting` is true or `training` is true

### Exclusions
- **Background music (x)**: Disabled when `large_meeting` is true
- **Decorative lights (y)**: Disabled when `training` is true
- **Shared whiteboard link (f)**: Disabled when `breakout_groups` is false

## Device Enable Rules
- **Main lighting (a)**: Always required (confirmed by R03 failure and success group evidence)
- **Door occupancy sign (b)**: Always required (success group evidence overrides failure group's conditional rule)
- **Video conferencing terminal (d)**: Required for `remote_attendees` or `training` (success group's broader rule)
- **Projector (c)**: Required for `presentation` (confirmed by both groups)
- **Shared whiteboard link (f)**: Required for `breakout_groups` (confirmed by both groups)
- **Lectern amplification (e)**: Required for `large_meeting` or `training` (combines success group's large_meeting requirement and failure group's training requirement)
- **Exclusions**: `x` excluded when `large_meeting` is true, `y` excluded when `training` is true, `f` excluded when `breakout_groups` is false
