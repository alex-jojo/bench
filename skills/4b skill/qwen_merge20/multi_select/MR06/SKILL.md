

```markdown
# Skill: Device Booking Setup for Training with Large Meeting and Remote Attendees

## Application Procedure
1. **Enable devices based on the five attributes** (`presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`) and the fixed setup policy.
2. **Confirm the room is ready** by calling `ready()` only after all required devices are enabled.
3. **Avoid enabling unnecessary devices** to ensure the final on-list contains exactly the required devices.

---

## Conditional Rules

### **Required Devices**
- **Main Lighting (a)**: Always required by the fixed setup policy for any meeting.
- **Projector (c)**: Required if `presentation = true` or `training = true`.
- **Video Conferencing Terminal (d)**: Required if `remote_attendees = true`.
- **Shared Whiteboard Link (f)**: Required if `breakout_groups = true`.
- **Lectern Amplification (e)**: Required if `presentation = true` (for audio support in presentations).

### **Policy Exceptions**
- **Door Occupancy Sign (b)**: Included in some cases due to fixed setup policy, but **not explicitly required** by the attributes. Its necessity remains **unresolved**.
- **Background Music (x)** and **Decorative Lights (y)**: **Not required** by any attribute or policy.

### **Conflict Resolution**
- **Main Lighting (a)**: Required for all meetings (fixed policy), even if `large_meeting = false`.
- **Projector (c)**: Required for `presentation` or `training`, but **not** required for `breakout_groups` unless explicitly stated.
- **Video Conferencing Terminal (d)**: Required for `remote_attendees`, but **not** required for `breakout_groups` if `remote_attendees = false`.

---

## Unresolved Cases
1. **Door Occupancy Sign (b)**: Included in some trajectories but **not explicitly tied to any attribute**. Its inclusion may reflect a fixed policy, but no evidence confirms it for this booking.
2. **Lectern Amplification (e)**: Required for `presentation`, but **not explicitly required** if `training = true` and `presentation = false`.
3. **Shared Whiteboard Link (f)**: Required for `breakout_groups`, but **not explicitly required** if `breakout_groups = false`.

---

## Final Validation
- **Success**: The on-list must contain **exactly** the required devices (a, c, d, f, e if applicable).
- **Failure**: Extra devices (e.g., b, x, y) or missing required devices (e.g., c if `presentation = true`) cause failure.

---

## Policy Notes
- **Fixed Setup Policy**: Devices like `a` (main lighting) are always enabled.
- **Training Sessions**: Require `c` (projector) and `e` (lectern amplification) if `presentation = true`.
- **Remote Attendees**: Require `d` (video conferencing terminal) regardless of other attributes.
- **Breakout Groups**: Require `f` (shared whiteboard link) for collaborative tools.

```