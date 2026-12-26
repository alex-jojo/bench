

**Device Enablement Rules**

- **a (Main lighting)**: Always required.
- **b (Door occupancy sign)**: Required if `large_meeting` is true.
- **c (Projector)**: Required if `presentation` is true.
- **d (Video conferencing terminal)**: Required if `remote_attendees` is true.
- **e (Lectern amplification)**: Required if `training` is true.
- **f (Shared whiteboard link)**: Required if `breakout_groups` is true.
- **x/y (Background music/Decorative lights)**: Never required.

**State Transition Rules**

- `enable_device(device)` succeeds only if the device is in the required set for current attributes.
- `ready()` succeeds only if the on-list matches exactly the required devices (based on above rules).

**Reward Rules**

- First valid enable of a required device: +1.
- Any other enable (including repeated/invalid) or `ready()` call: 0.
- Final on-list must match exactly the required set (no extras/omissions) for task success.

**Attribute Mapping Examples**

- If `remote_attendees` is true, enable **d**.
- If `breakout_groups` is true, enable **f**.
- If `training` is true, enable **e**.
- If `large_meeting` is true, enable **b**.
- If `presentation` is true, enable **c**.
- Always enable **a**.
