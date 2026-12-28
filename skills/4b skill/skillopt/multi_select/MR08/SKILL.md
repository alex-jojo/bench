

### Required Devices

- Always enable `a` (Main lighting) and `b` (Door occupancy sign)
- If `breakout_groups` is true, enable `c` (Projector) and `f` (Shared whiteboard link)
- If `remote_attendees` is true, enable `d` (Video conferencing terminal)
- If `presentation` is true, enable `c` (Projector) and `e` (Lectern amplification)
- If `training` is true, enable `f` (Shared whiteboard link)
- If `large_meeting` is true, enable `d` (Video conferencing terminal) and `e` (Lectern amplification)

### Device Dependencies

- `a` (Main lighting): always on
- `b` (Door occupancy sign): always on
- `c` (Projector): on if `breakout_groups` or `presentation` is true
- `d` (Video conferencing terminal): on if `remote_attendees` or `large_meeting` is true, or if `breakout_groups` or `presentation` is true, or if `large_meeting` and `remote_attendees` are both true
- `e` (Lectern amplification): on if `presentation` or `large_meeting` is true
- `f` (Shared whiteboard link): on if `training` or `breakout_groups` is true

### Required Devices Formula

required_devices = [a, b] + (c if breakout_groups else []) + (d if remote_attendees else []) + (e if presentation else []) + (f if training else []) + (d if large_meeting else [])
