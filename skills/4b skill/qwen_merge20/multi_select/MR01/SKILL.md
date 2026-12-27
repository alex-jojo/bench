

```markdown
# Skill: Select Required Devices for Booking

## Application Procedure
1. **Enable devices** based on the attributes and fixed setup policy.
2. **Confirm the room is ready** by calling `ready()` after all required devices are enabled.
3. **Ensure the on-list contains exactly the required devices**. Missing or extra devices cause failure.

## Conditional Rules
- **Projector (c)**: Enable if `presentation` is true or `training` is true.
- **Video conferencing terminal (d)**: Enable if `remote_attendees` is true.
- **Shared whiteboard link (f)**: Enable if `breakout_groups` is true.
- **Lectern amplification (e)**: Enable if `presentation` is true.
- **Main lighting (a)**: Enable if `large_meeting` is true.
- **Door occupancy sign (b)**: Enable as per the venue's fixed setup policy (not explicitly tied to attributes).

## Supported Cases
- **Training session with remote attendees and breakout groups**: Enable `c, d, f, e, a, b`.
- **Large meeting with presentation and breakout groups**: Enable `a, b, c, d, e, f`.
- **Training session with presentation but no breakout groups**: Enable `c, e, a, b`.
- **Large meeting with presentation but no breakout groups**: Enable `a, b, c, e`.

## Unresolved Cases
- **Main lighting (a)**: Enabled in cases with `large_meeting`, but its necessity is not explicitly tied to attributes. It may be required by the fixed policy.
- **Door occupancy sign (b)**: Enabled in multiple cases but not explicitly tied to attributes. Its inclusion is based on the fixed setup policy, not the attributes.

## Policy Notes
- The venue uses a fixed setup policy for certain devices (e.g., `a` and `b`), which may override attribute-based requirements.
- Devices not explicitly tied to attributes (e.g., `a` and `b`) are included per the fixed policy but may not be strictly required by the attributes.

## Final Check
- **Call `ready()`** only after all required devices are enabled and the on-list contains exactly the required devices.
- **Failure** occurs if the on-list includes missing or extra devices.
```