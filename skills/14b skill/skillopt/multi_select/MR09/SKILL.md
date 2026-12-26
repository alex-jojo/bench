

**Device Inclusion Rules**
- `enable_device('a')` is always required.
- `enable_device('b')` is required if `large_meeting` is true OR `training` is true OR `breakout_groups` is true.
- `enable_device('c')` is required if `presentation` is true.
- `enable_device('d')` is required if `remote_attendees` is true OR `training` is true.
- `enable_device('e')` is required if `training` is true AND `breakout_groups` is false.
- `enable_device('f')` is required if `breakout_groups` is true OR `training` is true.
- `enable_device('x')` and `enable_device('y')` are never required.

**State Transition Constraints**
- Only devices explicitly tied to the five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) may be enabled.
- Enabling devices not linked to these attributes (e.g., y, x) results in 0 reward and potential failure.
- The final on-list must include all devices required by the triggered attributes and exclude all others.
