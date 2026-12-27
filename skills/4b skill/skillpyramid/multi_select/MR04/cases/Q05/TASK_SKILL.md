# Setup Meeting Room for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device setup for remote meetings, ensuring required devices are enabled and room readiness is confirmed.

## Possible Strategies
1. Identify devices required for remote attendance using attribute-based policies.
2. Enable each required device sequentially.
3. Confirm room readiness with `ready()`.

## Retrieved Lessons
- **Fixed Setup Policy**: Always enable `b (Door occupancy sign)`.
- **Attribute-Specific Rules**: 
  - `remote_attendees → d (Video conferencing terminal)`.
  - `training → e (Lectern amplification)`.
  - `presentation → c (Projector)`.
  - `large_meeting → a (Main lighting)`.
  - `breakout_groups → f (Shared whiteboard link)`.
- **Exclusion Rules**: Devices like `x (Background music)` and `y (Decorative lights)` are not required unless explicitly stated.

## Execution Checklist
1. **Check Attributes**: 
   - `remote_attendees` is true → enable `d (Video conferencing terminal)`.
   - `training` and `presentation` are false → exclude `e` and `c`.
   - `large_meeting` is false → exclude `a`.
   - `breakout_groups` is false → exclude `f`.
2. **Enable Required Devices**:
   - `b (Door occupancy sign)` (fixed policy).
   - `d (Video conferencing terminal)` (remote_attendees).
3. **Confirm Readiness**:
   - Call `ready()` after enabling all required devices.

## Cautions
- Assume policies are fixed; do not infer device needs beyond stated attributes.
- If `ready()` is called with extra or missing devices, the task fails.
- Always verify that the final on-list matches the required devices exactly.