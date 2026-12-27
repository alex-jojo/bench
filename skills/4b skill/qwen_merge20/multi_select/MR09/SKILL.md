

```markdown
# Skill: Device Selection for Booking

## Application Procedure
1. **Evaluate the booking attributes** (presentation, remote_attendees, training, large_meeting, breakout_groups).
2. **Apply the fixed setup policy** to determine which devices are always required.
3. **Check for attribute-based requirements** using the following rules:
   - **Main lighting (a)**: Required for large meetings (large_meeting = true) or always required (per policy).
   - **Projector (c)**: Required for training (training = true) or presentation (presentation = true).
   - **Video conferencing terminal (d)**: Required for remote attendees (remote_attendees = true).
   - **Lectern amplification (e)**: Required for training (training = true) or presentation (presentation = true).
   - **Shared whiteboard link (f)**: Required for breakout groups (breakout_groups = true).
   - **Door occupancy sign (b)**: Required for large meetings (large_meeting = true) or per fixed setup policy (unresolved).
   - **Background music (x)** and **Decorative lights (y)**: Not required under any conditions.
4. **Enable devices** based on the above rules, ensuring no unnecessary devices are enabled.
5. **Confirm readiness** by calling `ready()` only after the on-list contains exactly the required devices.

## Conditional Rules
- **Main lighting (a)**: Always required for large meetings (large_meeting = true) or per fixed setup policy (unresolved).
- **Projector (c)**: Required if training (true) or presentation (true).
- **Video conferencing terminal (d)**: Required if remote_attendees (true).
- **Lectern amplification (e)**: Required if training (true) or presentation (true).
- **Shared whiteboard link (f)**: Required if breakout_groups (true).
- **Door occupancy sign (b)**: Required for large meetings (large_meeting = true) or per fixed setup policy (unresolved).
- **Background music (x)** and **Decorative lights (y)**: Not required under any conditions.

## Unresolved Cases
- **Door occupancy sign (b)**: Required for large meetings (large_meeting = true), but the policy does not explicitly mandate it. Its inclusion in some trajectories may be due to fixed setup policy rather than attributes.
- **Video conferencing terminal (d)**: Required for remote_attendees (true), but some trajectories include it even when remote_attendees = false, leading to task failure. The policy states devices are only required if explicitly needed by attributes.
- **Shared whiteboard link (f)**: Required for breakout_groups (true), but some trajectories exclude it even when breakout_groups = true, leading to task failure. The policy does not explicitly link breakout groups to whiteboard links.
- **Lectern amplification (e)**: Required for training (true) or presentation (true), but some trajectories exclude it even when training = true, leading to task failure. The policy does not explicitly link training to amplification.

## Notes
- **Fixed setup policy**: Devices like door occupancy sign (b) may be always on, but the policy requires devices to be enabled only if explicitly needed by attributes.
- **Trajectory failures**: Enabling unnecessary devices (e.g., background music, decorative lights) leads to task failure, confirming they are not required.
- **Attribute-based requirements**: Devices are required based on the given attributes, not on name matches. For example, a projector (c) is required for training (true) or presentation (true), regardless of other factors.
```