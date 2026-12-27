

```markdown
# Skill: Select Required Devices for Booking

## Application Procedure
1. **Always enable** `a (Main lighting)` and `b (Door occupancy sign)` based on the venue's fixed setup policy.
2. **Check attributes** and enable devices as follows:
   - **If `training` is true**, enable `c (Projector)` and `e (Lectern amplification)`.
   - **If `remote_attendees` is true**, enable `d (Video conferencing terminal)`.
   - **If `presentation` is true**, enable `c (Projector)`, `e (Lectern amplification)`, and `f (Shared whiteboard link)`.
   - **If `breakout_groups` is true**, enable `f (Shared whiteboard link)`.
   - **If `large_meeting` is true**, enable `a (Main lighting)` (already covered by fixed policy).
3. **After enabling all required devices**, call `ready()` to confirm the room is ready.

## Conditional Rules
- **Always Required (Fixed Policy):**
  - `a (Main lighting)` for general illumination.
  - `b (Door occupancy sign)` for room status signaling (untested but included per policy).

- **Attribute-Dependent Requirements:**
  - **Training**: `c (Projector)` and `e (Lectern amplification)` for presentation support.
  - **Remote Attendees**: `d (Video conferencing terminal)` for remote participation.
  - **Presentation**: `c (Projector)`, `e (Lectern amplification)`, and `f (Shared whiteboard link)` for visual/audio collaboration.
  - **Breakout Groups**: `f (Shared whiteboard link)` for collaborative tools.
  - **Large Meeting**: `a (Main lighting)` for visibility (already covered by fixed policy).

## Unresolved Cases
1. **Door Occupancy Sign (b)**: Enabled per fixed policy, but its necessity is untested and not explicitly tied to any attribute.
2. **Shared Whiteboard Link (f)**: Required for breakout groups (`breakout_groups = true`), but may also be needed for training sessions (`training = true`) without a presentation.
3. **Lectern Amplification (e)**: Enabled in some cases (e.g., training, large meetings), but its necessity is unconfirmed in the absence of a presentation.
4. **Video Conferencing Terminal (d)**: Required for remote attendees (`remote_attendees = true`), but may be unnecessary in in-person-only bookings.
5. **Main Lighting (a)**: Always required per fixed policy, but its necessity for non-large meetings is untested.

## Notes
- **Excluded Devices**: `c (Projector)`, `d (Video conferencing terminal)`, `f (Shared whiteboard link)`, `x (Background music)`, and `y (Decorative lights)` are excluded if not explicitly required by attributes or fixed policy.
- **Failure Conditions**: Enabling extra devices (e.g., `b`, `y`) in a failed episode indicates they are not required, even if they are part of the fixed setup.

## Example
For a booking with `training = true`, `remote_attendees = true`, `presentation = true`, `breakout_groups = true`, and `large_meeting = true`:
- **Required Devices**: `a`, `b`, `c`, `d`, `e`, `f`.
- **Final Check**: Call `ready()` after enabling all six devices.
```