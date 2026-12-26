

**Final Device Enablement Rules**

- **Always enable**: `a` (Main lighting), `b` (Door occupancy sign), `e` (Lectern amplification)
- **Enable if**: 
  - `c` (Projector) when `presentation` is true
  - `d` (Video conferencing terminal) when `remote_attendees` is true
- **Never enable**: `f` (Shared whiteboard link), `x` (Background music), `y` (Decorative lights)

Attributes `training`, `large_meeting`, and `breakout_groups` only influence requirements through their relationship to `presentation` and `remote_attendees`.
