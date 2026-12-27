

```markdown
# Skill: Select Required Devices for Booking

## Application Procedure
1. **Enable Devices Based on Attributes**:
   - If `presentation = true`, enable **c (Projector)** and **e (Lectern amplification)**.
   - If `remote_attendees = true`, enable **d (Video conferencing terminal)**.
   - If `training = true`, enable **a (Main lighting)** and **c (Projector)**.
   - If `large_meeting = true`, enable **a (Main lighting)** and **b (Door occupancy sign)**.
   - If `breakout_groups = true`, enable **f (Shared whiteboard link)**.

2. **Confirm Room Readiness**:
   - After enabling all required devices, call `ready()` to confirm the room is ready.

## Conditional Rules
- **Required Devices**:
  - **a (Main lighting)**: Always required for training (true) and large_meeting (true).
  - **b (Door occupancy sign)**: Required for large_meeting (true) and fixed setup policy.
  - **c (Projector)**: Required for presentation (true) and training (true).
  - **d (Video conferencing terminal)**: Required for remote_attendees (true).
  - **e (Lectern amplification)**: Required for presentation (true).
  - **f (Shared whiteboard link)**: Required for breakout_groups (true).

- **Excluded Devices**:
  - **x (Background music)** and **y (Decorative lights)**: Not required by any attribute or policy.
  - **Devices not tied to attributes**: If a device is not explicitly required by the attributes, it is not enabled unless mandated by the fixed setup policy.

## Unresolved Cases
- **Door occupancy sign (b)**: While included in the fixed setup policy, its necessity for large meetings is not explicitly tied to the attributes. However, it is enabled based on the policy and the fact that `large_meeting = true`.
- **Lectern amplification (e)**: Enabled for presentation (true), but its necessity for breakout groups is untested and not explicitly required by the attributes.
- **Shared whiteboard link (f)**: Required for breakout_groups (true), but its necessity for large meetings is not explicitly tied to the attributes.

## Policy Notes
- **Fixed Setup Policy**: Devices like **a (Main lighting)** and **b (Door occupancy sign)** are always enabled, even if not explicitly tied to the attributes.
- **Conflict Resolution**: If two rules appear to conflict, check whether they apply under different conditions. For example, **a (Main lighting)** is required by both training and large_meeting, so it is enabled in both cases.
- **Unconfirmed Devices**: Devices like **e (Lectern amplification)** and **f (Shared whiteboard link)** may have alternative explanations but are enabled based on the attributes and policy.

## Final On-List
The successful final on-list must include exactly the required devices: **a, b, c, d, e, f**. Any extra or missing devices cause failure.
```