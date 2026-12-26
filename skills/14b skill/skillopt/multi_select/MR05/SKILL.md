

**Device Requirements by Attribute**

- **a (Main lighting)**: Required if `large_meeting` is true.
- **b (Door occupancy sign)**: Never required.
- **c (Projector)**: Required if `presentation` is true or `training` is true.
- **d (Video conferencing terminal)**: Required if `remote_attendees` is true.
- **e (Lectern amplification)**: Required if `training` is true.
- **f (Shared whiteboard link)**: Required if `breakout_groups` is true.
- **x (Background music), y (Decorative lights)**: Never required.

**Action Constraints**

- Only enable devices explicitly required by the attributes in the request.
- Do not enable devices not listed in the required set (e.g., 'b', 'x', 'y') even if they seem contextually relevant.
- Confirm readiness only when the on-list contains exactly the required devices, no more, no less.
