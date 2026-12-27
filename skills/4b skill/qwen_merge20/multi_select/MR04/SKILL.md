

```markdown
# Skill: Select Required Devices for Booking

## Application Procedure
1. **Enable all fixed setup devices**: Always enable `a (Main lighting)` and `b (Door occupancy sign)`.
2. **Evaluate training session attributes**:
   - If `training` is true:
     - If `breakout_groups` is true, enable `f (Shared whiteboard link)`.
     - If `presentation` is true, enable `e (Lectern amplification)`.
3. **Evaluate remote attendees**:
   - If `remote_attendees` is true, enable `d (Video conferencing terminal)`.
4. **Evaluate presentation**:
   - If `presentation` is true, enable `c (Projector)`.
5. **Confirm readiness**:
   - After enabling all required devices, call `ready()` to confirm the room is ready.

## Conditional Rules
- **Fixed Setup Policy**:
  - `a (Main lighting)` and `b (Door occupancy sign)` are always required.
- **Training Session**:
  - `f (Shared whiteboard link)` is required if `training` is true and `breakout_groups` is true.
  - `e (Lectern amplification)` is required if `training` is true and `presentation` is true.
- **Remote Attendees**:
  - `d (Video conferencing terminal)` is required if `remote_attendees` is true.
- **Presentation**:
  - `c (Projector)` is required if `presentation` is true.
- **Large Meeting**:
  - `a (Main lighting)` is required if `large_meeting` is true (already covered by fixed setup).

## Unresolved Cases
- **Lectern Amplification (e)**: Required for training sessions, but evidence is conflicting. In some cases (e.g., R04), it was not enabled, leading to task failure, suggesting it may be context-dependent.
- **Shared Whiteboard Link (f)**: Required for training and breakout groups, but its necessity for training without a presentation is unresolved.
- **Video Conferencing Terminal (d)**: Required for remote attendees, but its use in large meetings without remote attendees is untested.

## Notes
- **Avoid unnecessary devices**: Do not enable `c (Projector)`, `x (Background music)`, or `y (Decorative lights)` unless explicitly required by the facts.
- **Policy Compliance**: The venue’s fixed setup policy mandates `a` and `b`, but other devices depend on the booking attributes.
- **Task Success**: The final on-list must contain exactly the required devices. Extra or missing devices result in failure.

## Example
For a training session with `training = true`, `breakout_groups = true`, `remote_attendees = false`, `presentation = true`, and `large_meeting = true`:
- Enable `a`, `b`, `f`, `e`, and `c`.
- Call `ready()` to confirm readiness.
```